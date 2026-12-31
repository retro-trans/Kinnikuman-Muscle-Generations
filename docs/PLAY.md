# Kinnikuman Muscle Generations English test build 0.1.36

Use a clean Japanese PSP disc image of ULJS-00046 v1.02. This local test kit contains a patch and English text. Supply your own ISO and emulator. No game image is included.

## Windows with live captions

1. Extract the entire folder to a writable location. Install PPSSPP for Windows in C:\Program Files\PPSSPP. The launcher uses its own copy and a separate memory stick under work/emulator. It starts muted.
2. Use Python 3.11 or newer with Tk. Install dependencies from the extracted folder with `python -m pip install -r requirements.txt`. The tested versions are listed in that file.
3. Double-click **Play English.cmd** after placing your clean ISO in work/output. Alternatively, drag the clean ISO onto that launcher. A previously patched KMG-0.1.36.iso in work/output also works. The clean ISO is only needed to create the English ISO. Keep your original backup.
4. Leave the launcher running and PPSSPP windowed at normal speed. The launcher installs the English menu text for this session and shows English captions over voiced battle lines. The PSP audio stays Japanese. The optional overlay includes corner calls, names, moves and short reactions from the voice banks alongside commentary and dialogue. Reused recordings share captions. Nonverbal grunts remain uncaptioned. Close PPSSPP to exit. If interrupted, run `python tools/debug.py stop` from the extracted folder to close the kit's private emulator.

If you only want to patch the image, run `python tools/prepare.py "D:\Games\your original.iso"`. The output is work/output/KMG-0.1.36.iso. This step uses standard Python only.

## Other PPSSPP installations without live captions

Apply the xdelta to the clean image using xdelta3, or use the ISO created above. Back up any existing ULJS00046.ini in PSP/Cheats on your PPSSPP memory stick. Copy the supplied file from work/output/PPSSPP/PSP/Cheats there. Enable cheats and boot from the beginning. The ISO alone leaves runtime text in Japanese. Use only one runtime method. Do not add the INI to the private caption launcher.

## Checks and limitations

SHA-256 values

- Original ISO  b5cfc0e4458739d48f8e05b7d2cceab601e4e3dc91a822666eecfcdf6568cc15
- Patch  392d0264ffd6a034d70795969394ee2c799bc2172fdc6df1f94cb92e5040eb1e
- English ISO  70a096de6602f9c7d68edc8bcaaa342f11009c47104b7575ac00c5d795e5b980

Tested locally in PPSSPP. This translation is in progress. Some artwork, shouts and route-specific messages still need review. The opening theme song is not subtitled. The optional captions use a local debugger connection and may overlap during combat. Two local PPSSPP instances reached a wireless match with the INI. A late challenge acceptance left one peer waiting. Live captions in multiplayer and physical PSP operation remain unverified. No publication is implied.
