from debug import *
import struct
d=Debug()
def hp():
 return [struct.unpack('<8I',d.read(a,32)) for a in (0x8a57f1c,0x8a58aac)]
if __name__=='__main__':print(hp())
