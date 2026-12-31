from hints import *
import re
def generate():
 d=Debug()
 game=d.call('game.status')['game']
 assert (game['id'],game['version'])==('ULJS00046','1.02')
 rows={}
 glossary={}
 issues=[]
 def group(a,end,targets,category,enc='cp932'):
  data=d.read(a,end-a)
  parts=list(re.finditer(rb'[^\0]+',data))
  assert len(parts)==len(targets),(hex(a),len(parts),len(targets))
  for m,t in zip(parts,targets):
   raw=m[0]
   j=raw.decode(enc)
   assert not j.isascii() and m.start()%4==0
   size=(len(raw)+4)//4*4
   src=data[m.start():m.start()+size]
   assert src==raw.ljust(size,b'\0'),(hex(a),j,size)
   if j.endswith('\t'):t+='\t'
   assert re.findall('%[0-9]*d',j)==re.findall('%[0-9]*d',t)
   addr=hex(a+m.start())
   if len(t.encode(enc))>=size:issues.append((addr,size-1,t))
   if category in ('team','finisher','stage','unlock name'):
    item=glossary.setdefault(j.strip(),dict(en=t.strip(),addresses=[]))
    item['addresses'].append(addr)
    assert item['en']==t.strip(),(t,item)
   rows[addr]=dict(length=size-1,sha1=hashlib.sha1(src[:-1]).hexdigest(),en=t,category=category,encoding=enc)
 group(0x89a0e34,0x89a1600,["New Generations","Legends","Over Generations","Team AHO","Generation Ex","No Respect","Machineguns","20 Million Powers","Blood Oath","Master & Pupil","Old Fashioned","Tegatanas","True 20 Million Powers","Blue Impulse","M&K Machineguns","Dangerous Busters","Team Oyakodon","Cup Ramens","Great Texans","Stray d.M.p","Dynasties","Red Rains","New Nightmares","Chojin Ninjas","Natural Born Killers","Family Feud","Devil Knights","Oriental Method","Claw Hands","Pulverizers","Voltage Squad","Brutality Corp.","Supernovas","Beef Hurricanes","Big Surprise","Beauty Blondes","Gladiators","Raging Spirits","The Hercules","Innocent Boys","Chojin Mat Magicians","Generations of Might","Rain Skies","The Futures","Passion Duo","Animal Ones","Handsome Towers","China-Germany Duo","Dangerous Troopers","Lightnings","Team Japan","Ganryu Island","Muscle Brothers","Justice Chojin","New Machineguns","Muscle Greats","Black Precious","Devil & Vassal","Most Dangerous Duo","Stray Devils","Devil Academy","Big Bombers","Unsung Heroes","4-D Duo","Hell Missionaries","Marvelous Generals","Max 20 Million Powers","Old Hands","Hell's Preachers","Union Jacks","B-Evolutions","Guillotine Hurricanes","Devil Emperors","Hell's Mirage","General Expansion","Killer Games","Blitz Squad","Hellfire KKD","Brotherhood","Blood Tie-Up","Oyakodon 25 Years On","Adrenalines","Hell Expansions","Super Trinities","The Commandos","Combat Ninjas","Team Soldier","The Gladiators","Bad Tie-Up","Blood Association","Bad Association","Blood Agreement","Bad Agreement"],'team')
 group(0x89a1600,0x89a1c14,["Muscle Millennium","Texas Cloverleaf","Ice Rock Driver","Savanna Heat","Big Ben Edge","Red Rain of Berlin","Blast to Stallion Drop","Ultimate Scar Buster","Bell Split","Shooting Arrow","Muscle Spark","Spinning Toe Hold","Kowloon","Chojin Cross Drop","Robin Special","Hell Tour","Twin Screwdriver","Spiderweb Bind","Shooting Rifle","Improved Ashura Buster","Maple Deathlock + Canadian Backbreaker","Touchdown of Glory","Black Hole Suction","Space Rush","Palm Twist","Apache War Cry","Magnetic Quarrel Bomber to Double Leg Suplex","Megaton King Drop","Triple Beefcake","Nine Hell Seals","Cursed Roller","Quarrel Bomber to Double Leg Suplex","Hurricane Mixer's Death Course","Iron Claw","Killer Keylock","The Turbulence","Torture Slash","Muscle Millennium","Ataru's Muscle Spark","Four-Point Screw","Kendama Headbutt","Cross Bomber","Double German","Rainbow Bridge Suplex","Buster Variation Part 6","Long Horn Train","M&K Connection","Muscle Collaboration","Texas El Dorado","Thames Torrent","Berlin Red Deluge","Hell Combination","Magnet Storm Crash","Shooting Lucky Strike","Muscle Docking","Tower of Babel","North American Corporation","4-D Fusion","Most Dangerous Rush","In Sync","Devil Heart","Duet Enzuigiri","Skull Castanets","Mask the End","Hell Screw"],'finisher')
 stages=['Denen Coliseum','Shinobu','Grand Canyon','Five Rings','Japan Alps','Tournament Mountain','Colosseum']
 group(0x89a4c64,0x89a4c70,['Tag!'],'battle')
 group(0x89a4cfc,0x89a4d08,['%3d wins'],'battle')
 group(0x89a4d28,0x89a4d9c,stages,'stage')
 group(0x89a5418,0x89a5450,['Kinnikuman Muscle Generations'],'save','utf8')
 group(0x89a5450,0x89a5490,['Fighters: %d\nKinkeshi completion: %03d％'],'save')
 group(0x89ab4a8,0x89ab4b4,['No data'],'collection')
 group(0x89ab530,0x89ab76c,['Ilyukhin','Goldman','Jade','Check Mate','Scarface','Hanzo','Bone Cold','Ramenman','The Ninja','Prince Kamehame','Barracuda','Battle Suguru','Brawl','Possessed Buffaloman','Mantaro (New Outfit)','Chloe','Mayumi','Chair','Sunshine','Neptune King','Screw Kid','Kendaman','Canadianman','Specialman','Black Hole','Pentagon','Neptuneman','Big the Budo','Kinnikuman Great II','AkumaShogun','Ricardo (Lord of Darkness)','Kinkotsuman','Kinnikuman Soldier'],'unlock name')
 group(0x89ac9e0,0x89aca0c,['View Collection','Free Chojin'],'collection')
 settings=['Start','Stage','Time','Rounds','Ring','Ropes','CPU Level']
 group(0x89ae1fc,0x89ae254,settings,'settings')
 group(0x89ae254,0x89ae2d4,['Random']+stages,'stage')
 group(0x89ae2d4,0x89ae360,['30 min','60 min','No cap','1 round','3 rounds','Dummy','Normal','Concrete','Ice','Barbed','Shock','Easy','Normal','Hard'],'settings')
 group(0x89af6c8,0x89af794,['Can I really take Great\'s place?','Gah! Neptuneman under Budo\'s mask?!','Take a good look! This is the second Great!','Let the semifinalists draw for matchups!'],'tournament')
 group(0x89b02b4,0x89b02d8,['Fight another player wirelessly.'],'network')
 group(0x89b6e1c,0x89b6e54,['Name','Locked','Unlocked','Blocked','Ready'],'unlock')
 group(0x89b6f58,0x89b6fec,['Status','Requires','Free','Locked','None','GOT IT!','Press Triangle! Hee hee hee!','Press Triangle...'],'unlock')
 group(0x89b71e0,0x89b71ec,['GOT IT!'],'unlock')
 group(0x89b7358,0x89b736c,[' unlocked!'],'unlock')
 group(0x89b83f4,0x89b8504,['Singles','Tag Team','Tournament','Elimination','Survival','Singles Tournament','Tag Tournament','Tournament Dummy','4','6','8','Entry Dummy','1P vs CPU','CPU vs CPU','Control Dummy'],'battle')
 group(0x89b8828,0x89b8880,settings,'settings')
 group(0x89bc6c8,0x89bc7b0,['Muscle Brothers','4-D Duo','Most Dangerous Duo','20 Million Powers','Master & Pupil','Hell Missionaries','New Machineguns','Big Bombers','Killer Games','Stray Devils','Machineguns'],'team')
 group(0x89bc7b0,0x89bc7b8,['Chair'],'unlock name')
 group(0x89bede0,0x89bee28,['Start','Settings','Command Menu Dummy','Skip','Watch'],'battle')
 for a,count in [(0x89acf74,2),(0x89acfa4,1),(0x89ad148,1),(0x89ad6a0,5),(0x89ad99c,5)]:
  group(a,a+48,[f'This battle requires {count} Kinkeshi.'],'network')
 for a in [0x89ad178,0x89ad5a0,0x89ad9ec]:
  group(a,a+36,['Waiting for your opponent...'],'network')
 print(len(rows),issues)
 if '--write' in sys.argv:
  assert not issues
  path.with_name('battle.en.json').write_text(json.dumps(rows,indent=2)+'\n')
  (ROOT/'work/glossary/battle.json').write_text(json.dumps(glossary,ensure_ascii=False,indent=2),encoding='utf8')
if __name__=='__main__':generate()
