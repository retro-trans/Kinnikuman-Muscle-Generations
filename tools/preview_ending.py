"""Preview the ending in the opening player in an isolated test session."""
from play import *
if __name__=='__main__':
 if '--preview' not in sys.argv:raise SystemExit('Requires --preview')
 os.environ.pop('KMG_PORTABLE',None)
 sys.argv.append('--write')
 boot()
 d=Debug()
 a=0x89ac316
 assert d.read(a,12)==b'niku_op.pmf\0'
 assert d.read(0x89afb6e,12)==b'niku_ed.pmf\0'
 d.write(a+5,b'ed')
 assert d.read(a,12)==b'niku_ed.pmf\0'
 print('RAM only. Stop private PPSSPP after playback.')
