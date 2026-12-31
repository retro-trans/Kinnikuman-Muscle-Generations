from hints import *
import re
folder=path.parent
def prepare():
 d=Debug()
 assert d.call('game.status')['game']['id']=='ULJS00046'
 records={}
 def region(a,end,targets):
  block=d.read(a,end-a)
  pairs=list(re.finditer(rb'[^\x00]+',block))
  for m,t in zip(pairs,targets,strict=True):
   off=m.start()
   assert off%4==0
   size=(len(m[0])+4)//4*4
   src=block[off:off+size]
   assert src==m[0].ljust(size,bytes(1)) and len(src)==size,hex(a+off)
   assert len(t.encode('cp932'))<size,(hex(a+off),size,t)
   records[hex(a+off)]=dict(length=size-1,sha1=hashlib.sha1(src[:-1]).hexdigest(),en=t)
 region(0x89acbec,0x89acd04,['Save','Autosave','Load','Delete Data','Controls','Profiles','Credits','On','Off']+[f'Type {i}' for i in range(1,9)]+['Strike','Grab','Guard','Jump','Skill','Special','Step','Tag','Move'])
 region(0x89c0854,0x89c08c8,['Wireless','Mode','Victory','Battle','Dream Tag','Tournament','Kinkeshi','Collection','Options'])
 profiles=json.loads((folder/'profiles.en.json').read_text())
 names=[r[0] for r in profiles[1:]]
 for j,t in {30:'Kamehame',31:'AkumaShogun',32:'Great I',33:'Great II',38:'Battle Suguru',39:'Quarrel',40:'Possessed Buffalo',42:'Mayumi',43:'Chair',45:'Ricardo (Justice)',46:'New Mantaro',48:'Ricardo (Evil)',49:'Soldier'}.items():names[j-1]=t
 region(0x89c0968,0x89c0c70,names)
 region(0x89be5f0,0x89be644,['Are you sure?',' Yes                 No ',' Close ',' Cancel '])
 region(0x89be644,0x89bec08,[
 'Leaving this mode.',
 'If you bet Kinkeshi and quit the match,',
 'your bet will be void.',
 'Bet Kinkeshi on this match?',
 'Cancel your Kinkeshi bet?',
 'Bet this Kinkeshi?',
 'Not enough Kinkeshi.',
 'Canceling the Kinkeshi match.',
 'Disconnected.',
 'Your opponent canceled',
 'the Kinkeshi match.',
 'Connection error.',
 'Your opponent lacks enough Kinkeshi.',
 'Kinkeshi match canceled.',
 'Kinkeshi match canceled.',
 'Starting the tournament.',
 'Starting with this team.',
 'Starting with this fighter.',
 'Starting with this lineup.',
 'You got the Part 30 Medal (ID-418)!',
 'You can now choose 2P colors.',
 'You collected every Kinkeshi!',
 'Press □ when choosing a fighter',
 'Kinnikuman Soldier is now playable!',
 'to fight in 2P colors.',
 'Joining lobby...',
 'Disconnecting...',
 ' (sending challenge...)',
 ' challenged you.',
 'Canceling match...',
 'Challenge canceled.',
 'Start the match?',
 'Match canceled.',
 'No response.',
 'Exchanging match data...',
 'Setting up match...',
 'Waiting for opponent...',
 'The WLAN switch is off.',
 'To play wirelessly,',
 'turn on the WLAN switch.',
 'The WLAN switch was turned off.'])
 print(len(records),list(records.items())[:2])
 return records
if __name__=='__main__':
 items=prepare()
 if '--write' in sys.argv:
  (folder/'menus.en.json').write_text(json.dumps(items,indent=2)+'\n')



