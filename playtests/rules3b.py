# the druid's rules, live
src=open('rules.py').read(); pre,post=src.split("open(F,'w').write(w); time.sleep(3)",1)
pre=pre.replace("sys.argv[1]","'widget-8.0.owl'").replace("'worldTouch','cls']","'worldTouch','cls','pack','nirvana','medAt','medInc','incense','mp','dtro','spirit','mana','duo','duoWon','go','elderCall','lives','purse','daily','robe','gil','ethers','herbs','phoenix','hp2']").replace("'hp2'","'room'")
import sys; exec(pre)
def blk(a,b):
    i=w.index(a); return w[i:w.index(b,i)]
tap=blk("        let bi = floor((x - bbX + 13) / bbStep)","      } else if isDruid && mode == \"adventure\" && foeTap").replace("floor((x - bbX + 13) / bbStep)","btn")
swap=w[w.index("                    if !outThere {\n                      // he puts this life"):]; swap=swap[:swap.index("\n                    }\n")]+"\n                    }"; swap=swap.replace("                      close()\n","")
w=w.replace('  state probe = 0\n','  state probe = 0\n  state btn = -1\n  state go2 = ""\n  on btn {\n if btn >= 0 {\n'+tap+'\n}\n}\n on go2 {\n if go2 != "" {\n let c = classList.find(q => q.id == go2)\n'+swap+'\n}\n}\n',1)
CLK="  every 1s {\n    if isDruid && mode == \"adventure\" && !adv.fainted && bossLive && bossKind"
assert w.count(CLK)==1
w=w.replace(CLK,CLK.replace("every 1s","on tick"),1).replace("  state probe = 0\n","  state probe = 0\n  state tick = 0\n",1)
i=w.index("                  lives = set(lives, cls, {xp: xp, job: job, robe: robe})\n                  mana = mp"); reb=w[i:w.index("                  close()",i)]
i=w.index("          if adv.hp >= adv.maxHp {\n            say = {at: T, text: str.heart"); mend=w[i:w.index("        } else if mode",i)]
w=w.replace("  state probe = 0\n","  state probe = 0\n  state go4 = \"\"\n  on go4 {\n if go4 == \"reborn\" {\n"+reb+"\n} else if go4 == \"mend\" {\n"+mend+"\n}\n}\n",1)
helpers=post.split("base('mage'); d=get(); ok('probe works'")[0]
exec("open(F,'w').write(w); time.sleep(3)"+helpers)
import math
_tk=[0]
def nap(n):
    # the druid's clock, driven here: the launcher's stops when its tile isn't on screen
    if n<1: time.sleep(n); return
    for _ in range(math.ceil(n)):
        _tk[0]+=1; send('tick',_tk[0]); time.sleep(.25)
B8=['ruins','caves','keep','shrine','tower','rift','throne']; ORD=['golem','turtle','hippo','fire','lion','eagle','wolf','unicorn']
EL=dict(zip(ORD,['rock','grass','water','fire','bolt','wind','dark','holy']))
IDLE=dict(on=False,leaveAt=-100,at=-100,endAt=-100,hp=3,maxHp=3,gil=0,kills=0,fainted=False,hurtAt=-100,bHp=0,bMax=0,opened=-100,next=0,bHitAt=-100,bDeadAt=-100)
NOFOE=dict(at=-100,kind='slime',side=1,x=0,y=0,hp=0,until=-100,deadAt=-100,hitAt=-100,reward=0,adv=True)
def dbase(dtro=B8,job='druid',nv=0,own=(),mp=200):
    send('btn',-1); send('burnTill',-100); send('focus','boss'); send('go2',''); send('adv',IDLE); send('foe',NOFOE); send('go',dict(at=-100,fx=0,fy=0,tx=0,ty=0,hold=0)); send('pack',[])
    persist(cls='druid',job=job,robe='default',owned=['black','default','sage','archer','warden','druid']+list(own),dtro=dtro,xp=6000,nirvana=nv,medAt=0,medInc=False,incense=0,mp=mp,gil=1000,wins=0,stats={},phoenix=0,trophies=[],atro=[],lives={},duo={'d':'','sage':False,'warden':False},duoWon=False,spirit=30,mana=20)
    time.sleep(.5)
def trip3(dg='tower',bhp=100,**k): return adv(dg,bhp,200,bat=990)|dict(opened=-100,next=99999,bDeadAt=-100,bHitAt=-100,bReward=0,loot=0,found=False,trip=1)|k
def go3(dg,beast,wait=4,bhp=100,foe=None,mp=None,nv=0,job='druid',own=(),**k):
    dbase(nv=nv,job=job,own=own); send('adv',trip3(dg,bhp,**k)); 
    if foe: send('foe',foe)
    send('btn',ORD.index(beast)); nap(wait); return get()
PK=('gil','ethers','herbs','phoenix')
# rebirth, from a rich and grown Warden
send('go4',''); dbase(); td=time.strftime('%Y-%m-%d')
persist(cls='archer',job='warden',robe='autumn',owned=['black','default','sage','archer','warden'],xp=9600,gil=7777,ethers=3,herbs=11,phoenix=1,mp=70,mana=5,nirvana=3,purse=dict(gil=0,ethers=1,herbs=2,phoenix=0),lives={'mage':{'xp':9600,'job':'sage','robe':'default'}},trophies=MAGE_TRO+['eclipse'],atro=B8+['gold','warden','blight'],stats={'kill':50,'train':30,'study':6},daily={'d':td,'base':{'kill':10,'train':4,'study':3},'c':['pet']}); time.sleep(.5)
send('go4','reborn'); time.sleep(.5); d=get()
ok('reborn: a druid from nothing',d['cls']=='druid' and d['job']=='druid' and d['xp']==0 and [d[k] for k in PK]==[0,1,2,0] and d['mp']==24 and d['nirvana']==0 and 'druid' in d['owned'],(d['cls'],d['xp'],d['gil'],d['mp']))
ok('reborn: the Warden and his purse are kept',d['lives'].get('archer')=={'xp':9600,'job':'warden','robe':'autumn'} and d['lives'].get('mage',{}).get('xp')==9600 and d['purse']==dict(gil=7777,ethers=3,herbs=11,phoenix=1) and d['mana']==70,(d['lives'],d['purse'],d['mana']))
ok('reborn: both shelves kept',len(d['trophies'])==10 and len(d['atro'])==10,(d['trophies'],d['atro']))
ok("the day's quests start over, daily limits don't",d['daily']['base'].get('kill')==50 and d['daily']['base'].get('train')==4 and d['daily']['base'].get('study')==3 and d['daily']['c']==['pet'],d['daily'])
send('go2','archer'); d=get(); ok('and back: the Warden as he was',d['job']=='warden' and d['robe']=='autumn' and d['xp']==9600 and [d[k] for k in PK]==[7777,3,11,1] and 69<=d['mp']<=72,(d['job'],d['gil'],d['mp']))
# howl and mend
dbase(own=['howl'],nv=0); send('adv',trip3('rift')); send('btn',0); time.sleep(.5); m=get()['mp']; send('btn',8); d=get(); ok('Howl: 15 Spirit, armed',d['adv'].get('howl') is True and m-d['mp']==15,(m,d['mp']))
nap(8); d=get(); h3=100-d['adv']['bHp']; d2=go3('rift','golem',wait=8,own=['howl']); h1=100-d2['adv']['bHp']; ok('Howl: one blow at triple, then spent',d['adv']['howl'] is False and h3>h1+1,(h3,h1))
dbase(own=['mend']); send('adv',trip3(hp=2,maxHp=5)); time.sleep(.4); m=get()['mp']; send('go4','mend'); d=get(); ok('Mend: a heart for 8 Spirit',d['adv']['hp']==3 and min(m,64)-d['mp']==8,(d['adv']['hp'],m,d['mp']))
print('fails',fails)
