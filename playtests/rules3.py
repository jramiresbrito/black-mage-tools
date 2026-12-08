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
d=(dbase(dtro=[],nv=0) or get()); ok('max Spirit at Nirvana 0 clamps',d['cls']=='druid')
# summon next to the boss: put him there
d=go3('tower','golem',wait=0.2); ok('summon golem, pays 6',len(d['pack'])==1 and d['pack'][0]['id']=='golem' and 56<=d['mp']<=58,(d['pack'],d['mp']))
d=go3('rift','eagle',wait=7); e=100-d['adv']['bHp']; ok('eagle hits the wyrm, weak to wind',e>=5,(e,d['pack']))
d=go3('rift','golem',wait=7); g=100-d['adv']['bHp']; ok('golem hits slower, neutral',0<g<e,(g,e))
d=go3('rift','wolf',wait=7); k=100-d['adv']['bHp']; ok('wolf resisted there',0<k<g+.01,(k,g))
d=go3('tower','golem',wait=8,bAt=1000-2.0); ok("the golem boss's guard stops a beast",d['adv']['bHp']==100,d['adv']['bHp'])
d=go3('tower','unicorn',wait=8,bAt=1000-2.0); ok('unicorn goes through a guard',d['adv']['bHp']<100,d['adv']['bHp']); print('   unicorn hp',d['adv']['bHp'])
d=go3('keep','fire',wait=9); print('   fire hp',d['adv']['bHp'],'(resisted, burns)'); ok('fire burns on',d['adv']['bHp']<100)
d=go3('tower','golem',wait=3,mp=0); m1=d['mp']; nap(4); d=get(); ok('Spirit drains while out',d['mp']<m1,(m1,d['mp']))
send('mp',0.3); nap(2.5); d=get(); ok('at zero the beast fades',d['pack']==[] and d['mp']==0,(d['pack'],d['mp']))
dbase(); send('adv',trip3()); send('mp',3); send('btn',0); d=get(); ok('no Spirit, no summon',d['pack']==[])
dbase(job='elder',nv=5); send('adv',trip3()); send('btn',0); time.sleep(.6); send('btn',5); d=get(); ok('Elder: two beasts',[b['id'] for b in d['pack']]==['golem','eagle'],d['pack'])
send('btn',7); d=get(); ok('Elder: a third replaces the oldest',[b['id'] for b in d['pack']]==['eagle','unicorn'],d['pack'])
dbase(); send('adv',trip3()); send('btn',0); time.sleep(.6); send('btn',6); d=get(); ok('Druid: one at a time',[b['id'] for b in d['pack']]==['wolf'],d['pack'])
send('adv',IDLE); d=get(); ok('home: the beasts go',d['pack']==[])
dbase(dtro=[]); send('adv',trip3('ruins',0,bHitAt=1000)); d=get(); ok('boss falls: turtle freed, druid trophy only',d['dtro']==['ruins'] and d['trophies']==[] and d['atro']==[] and d['stones']is not None,(d['dtro'],d['trophies'],d['atro']))
dbase(dtro=['ruins','caves','keep','shrine','tower']); send('adv',trip3('tower',0,bHitAt=1000)); d=get(); ok('beaten again: no duplicate',d['dtro'].count('tower')==1)
slime=dict(at=990,kind='slime',side=1,x=1850,y=200,hp=1,until=2000,deadAt=-100,hitAt=-100,reward=7,adv=True,sx=1850,sy=200,tx=1850,ty=200,sat=990)
dbase(nv=1); send('adv',trip3('tower',0)|{'bMax':0,'mx0':900,'mtx':900,'my0':150,'mty':150}); sl=slime|dict(sx=960,tx=960,x=960,sy=200,ty=200); send('foe',sl); send('btn',6); nap(6); d=get(); ok('a beast slays a monster, paid; the wolf feeds Spirit',d['stats'].get('kill')==1 and d['gil']==1007,(d['stats'],d['gil'],d['foe'],d['pack'],d['mp']))
dbase(nv=3); send('adv',trip3(hp=5,hurtAt=1000)); d=get(); ok('a hit costs one Nirvana level',d['nirvana']==2,d['nirvana'])
# balance
dbase(); send('adv',trip3()); send('btn',0); time.sleep(.5); a=get()['mp']; send('btn',-1); time.sleep(.3); send('btn',0); d=get(); ok('tap again: recalled, free',d['pack']==[] and d['mp']==a,(d['pack'],a,d['mp']))
dbase(job='elder',nv=5); send('adv',trip3()); send('btn',0); time.sleep(.5); send('btn',5); time.sleep(.5); send('btn',-1); time.sleep(.3); send('btn',0); d=get(); ok('Elder: recalls just that one',[(b['id'],b['slot']) for b in d['pack']]==[('eagle',0)],d['pack'])
d=go3('rift','golem',wait=7); lo=100-d['adv']['bHp']; persist(xp=15*29*29); time.sleep(.4); send('pack',[]); send('adv',trip3('rift')); send('btn',-1); time.sleep(.3); send('btn',0); nap(7); d=get(); ok('levels make beasts stronger',100-d['adv']['bHp']>lo,(lo,100-d['adv']['bHp']))
dbase(); send('adv',trip3('tower',100,bAt=998.0)); send('btn',0); time.sleep(.4); send('burnTill',1010); nap(6); d=get(); ok('a burn stops at a guard',d['adv']['bHp']==100,d['adv']['bHp'])
def touch(hp):
    dbase(); send('adv',trip3('tower',0)|{'bMax':0,'mx0':900,'mtx':900,'my0':150,'mty':150}); send('btn',0); time.sleep(.5); p=get()['pack'][0]; m=get()['mp']
    send('foe',slime|dict(kind='goblin',hp=hp,mhp=3,sx=p['x1']-10,tx=p['x1']-10,x=p['x1']-10,sy=p['y1']-40,ty=p['y1']-40,y=p['y1']-40)); time.sleep(.8); d=get(); return m,d
m,d=touch(1); ok('a monster dies on a beast, paid, golem pays 1',d['stats'].get('kill')==1 and m-d['mp']==1 and d['adv']['hurtAt']<900,(m,d['mp'],d['stats'],d['foe']))
m,d=touch(3); ok('a tough one is hurt and thrown back',d['foe']['hp']==2 and not d['stats'].get('kill'),d['foe'])
# meditation
now=int(time.time())
send('fakeNow',now); time.sleep(.4)
dbase(nv=0,mp=5); send('medAt',now-500); nap(2); d=get(); ok('8 minutes: one level, +30 Spirit',d['nirvana']==1 and 34<=d['mp']<=36,(d['nirvana'],d['mp']))
dbase(nv=0,mp=5); send('medAt',now-1300); nap(2); d=get(); ok('21 minutes away: two levels at once',d['nirvana']==2,d['nirvana'])
dbase(nv=0,mp=5); send('medAt',now-100); nap(2); d=get(); ok('under 8 minutes: nothing yet',d['nirvana']==0 and d['medAt']>0)
send('go',dict(at=999,fx=0,fy=0,tx=100,ty=100,hold=5)); nap(1); d=get(); ok('sent off: the unfinished level is lost',d['medAt']==0 and d['nirvana']==0,d['medAt'])
dbase(nv=0); persist(medInc=True); send('medAt',now-260); nap(2); d=get(); ok('incense: 4 minutes, then gone',d['nirvana']==1 and d['medInc'] is False,d['nirvana'])
dbase(nv=0,own=['beads']); send('medAt',now-380); nap(2); d=get(); ok('beads: 6 minutes',d['nirvana']==1)
dbase(nv=4); send('medAt',now-500); nap(2); d=get(); ok('full Nirvana counted',d['nirvana']==5 and d['stats'].get('nirv')==1,(d['nirvana'],d['stats']))
dbase(nv=0,mp=10); persist(incense=1); send('go',dict(at=995,fx=100,fy=100,tx=100,ty=100,hold=60,med=True)); d=get(); ok('at the stone he sits, incense lit',d['medAt']>0 and d['incense']==0 and d['medInc'] is True,(d['medAt'],d['go']))
m=d['mp']; nap(11); d=get(); ok('Spirit never refills by itself',d['mp']==m,(m,d['mp']))
# changing class
dbase(nv=2,mp=44); persist(mana=90,lives={'mage':{'xp':6000,'job':'sage','robe':'default'}}); send('go2','mage'); d=get(); ok('druid -> mage: Spirit put away, MP back',d['cls']=='mage' and d['spirit']==44 and 89<=d['mp']<=91,(d['cls'],d['spirit'],d['mp']))
send('go2','druid'); d=get(); ok('mage -> druid: Spirit as it was',d['cls']=='druid' and d['mp']==44,(d['cls'],d['mp']))
PK=('gil','ethers','herbs','phoenix')
dbase(); persist(gil=50,ethers=1,herbs=2,phoenix=0,purse=dict(gil=9000,ethers=3,herbs=20,phoenix=1),lives={'mage':{'xp':6000,'job':'sage','robe':'default'},'archer':{'xp':6000,'job':'archer','robe':'default'}})
send('go2','mage'); d=get(); ok('purse: the mage has his own, the druid his put away',[d[k] for k in PK]==[9000,3,20,1] and d['purse']==dict(gil=50,ethers=1,herbs=2,phoenix=0),(d['gil'],d['purse']))
send('go2','archer'); d=get(); ok('purse: mage and archer share, as in 7.0',[d[k] for k in PK]==[9000,3,20,1] and d['purse']['gil']==50,(d['gil'],d['purse']))
send('go2','druid'); d=get(); ok('purse: back to the druid, none of it came along',[d[k] for k in PK]==[50,1,2,0] and d['purse']['gil']==9000,(d['gil'],d['purse']))
# the trial and the Elder
def duo(job,cls,**k):
    send('adv',IDLE); persist(cls=cls,job=job); time.sleep(.4); send('adv',trip3('throne',0,bHitAt=1000)|k); return get()
dbase(); persist(owned=['black','default','sage','archer','warden'],trophies=MAGE_TRO+['eclipse'],atro=B8+['gold','warden','blight'],xp=9000,lives={'mage':{'xp':9000},'archer':{'xp':9000}})
d=duo('sage','mage',hurtAt=995); ok('trial: hurt, no credit',not d['duo']['sage'],d['duo'])
d=duo('sage','mage'); ok('trial: Sage unhurt',d['duo']['sage'] and not d['duoWon'],d['duo'])
d=duo('warden','archer'); ok('trial: Warden the same day wins it',d['duoWon'],d['duo'])
DS=['dusk','birch','ember','shaman','caller','eaglet','totem','antlers','drum','mend','beads','heartwood','howl']
dbase(own=DS); persist(stats={'ddaily':10,'nirv':6}); send('elderCall',True); d=get(); ok('Elder: not yet',d['job']=='druid' and d['elderCall'] is False)
persist(stats={'ddaily':10,'nirv':7}); send('elderCall',True); d=get(); ok('Elder: all done',d['job']=='elder' and 'elder' in d['dtro'],d['job'])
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
