"""Local PPSSPP debugger for ULJS-00046."""
import base64
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
import uuid

from websockets.sync.client import connect

ROOT = Path(__file__).resolve().parents[1]
EMU = ROOT / "work/emulator/ppsspp"
EXE = EMU / "PPSSPPWindows64.exe"
PORT = int(os.getenv("KMG_DEBUG_PORT", "54346"))
PID = EMU / "pid"


def start(image):
    if PID.exists():
        raise RuntimeError("Stop the previous session first")
    if not EXE.exists():
        installed = Path("C:/Program Files/PPSSPP")
        shutil.copytree(installed / "assets", EMU / "assets", dirs_exist_ok=True)
        shutil.copy2(installed / EXE.name, EXE)
    config = EMU / "memstick/PSP/SYSTEM/ppsspp.ini"
    config.parent.mkdir(parents=True, exist_ok=True)
    config.write_text(f"""[General]
EnableCheats = {os.getenv("KMG_PORTABLE") == "1"}
RemoteDebuggerOnStartup = True
RemoteDebuggerLocal = True
RemoteISOPort = {PORT}
[Sound]
Enable = False
GameVolume = 0
UIVolume = 0
GlobalVolume = 0
[Graphics]
GraphicsBackend = 1
InternalResolution = 1
SoftwareRendering = False
SaveNewTextures = {os.getenv("KMG_DUMP") == "1"}
""")
    (EMU / "installed.txt").unlink(missing_ok=True)
    info = subprocess.STARTUPINFO()
    info.dwFlags |= subprocess.STARTF_USESHOWWINDOW
    process = subprocess.Popen([EXE, Path(image).resolve()], cwd=EMU, 
                               creationflags=subprocess.CREATE_NO_WINDOW)
    PID.write_text(str(process.pid))
    print(process.pid)


def stop():
    import psutil
    if PID.exists():
        try:
            proc = psutil.Process(int(PID.read_text()))
            if Path(proc.exe()) != EXE:
                raise RuntimeError("Unexpected process path")
            proc.terminate()
            proc.wait(10)
        except psutil.NoSuchProcess:
            pass
        PID.unlink()


class Debug:
    def __init__(self):
        self.ws = connect(f"ws://127.0.0.1:{PORT}/debugger",
                          subprotocols=["ppsspp-debugger"], ping_interval=None, max_size=64 << 20)

    def call(self, event, **args):
        ticket = uuid.uuid4().hex
        self.ws.send(json.dumps(dict(event=event, ticket=ticket, **args)))
        while True:
            result = json.loads(self.ws.recv(timeout=8))
            if result.get("ticket") == ticket:
                if result["event"] == "error":
                    raise RuntimeError(result)
                return result

    def read(self, address, size):
        return b"".join(base64.b64decode(self.call("memory.read", address=address+i,
                        size=min(65536, size-i))["base64"]) for i in range(0, size, 65536))

    def write(self, address, data):
        for i in range(0, len(data), 65536):
            self.call("memory.write", address=address+i,
                      base64=base64.b64encode(data[i:i+65536]).decode())

    def press(self, button):
        self.call("input.buttons.press", button=button, duration=8)

    def shot(self, label):
        import win32gui
        import win32process
        import win32ui
        from ctypes import windll
        from PIL import Image
        windows = []
        def find(hwnd, _):
            if (win32process.GetWindowThreadProcessId(hwnd)[1] == int(PID.read_text())
                    and win32gui.IsWindowVisible(hwnd)):
                windows.append(hwnd)
        win32gui.EnumWindows(find, None)
        hwnd, = windows
        _, _, width, height = win32gui.GetClientRect(hwnd)
        dc = win32gui.GetDC(hwnd)
        source = win32ui.CreateDCFromHandle(dc)
        target = source.CreateCompatibleDC()
        bitmap = win32ui.CreateBitmap()
        bitmap.CreateCompatibleBitmap(source, width, height)
        target.SelectObject(bitmap)
        try:
            if not windll.user32.PrintWindow(hwnd, target.GetSafeHdc(), 3):
                raise RuntimeError("PrintWindow failed")
            image = Image.frombytes("RGB", (width, height), bitmap.GetBitmapBits(True),
                                    "raw", "BGRX", 0, 1)
        finally:
            target.DeleteDC()
            win32gui.DeleteObject(bitmap.GetHandle())
            win32gui.ReleaseDC(hwnd, dc)
        path = ROOT / "work/ui" / f"{time.time_ns()}_{label}.png"
        image.save(path)
        print(path)


if __name__ == "__main__":
    cmd, *args = sys.argv[1:]
    if cmd == "start":
        start(*args)
    elif cmd == "stop":
        stop()
    else:
        client = Debug()
        if cmd == "shot":
            client.shot(*args)
        elif cmd == "press":
            client.press(*args)
        elif cmd == "reset":
            for bp in client.call("cpu.breakpoint.list")["breakpoints"]:
                client.call("cpu.breakpoint.remove", address=bp["address"])
            client.call("cpu.resume")
        else:
            print(json.dumps(client.call(cmd, **json.loads(args[0] if args else "{}"))))




