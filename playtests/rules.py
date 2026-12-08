import json,sys
exec(open('hudtest.py').read().split("walk=lambda")[0])
O='rules.out'
w=open(sys.argv[1]).read()
keys=['adv','foe','phoenix','gil','xp','wins','stats','atro','trophies','wood','arrows','earr','stones','grove','owned','job','cutTrees','fletch','worldTouch','cls']
w=w.replace('  let D = {}\n','  let D = {T: 1000, hour: 13}\n').replace('  state D = {}\n','  let D = {T: 1000, hour: 13}\n')
assert w.count('  let nowS = now ?? 0\n')==1
w=w.replace('  let nowS = now ?? 0\n','  state fakeNow = 0\n  let nowS = fakeNow > 0 ? fakeNow : now ?? 0\n')
w=w.replace('  // a finished brew bottles an Ether, up to three\n','  state probe = 0\n  on probe { run("printf %s ${sh(toJson({probe: probe, '+', '.join(f'{k}: {k}' for k in keys)+'}))} > '+O+'.t && mv '+O+'.t '+O+'") }\n  // a finished brew bottles an Ether, up to three\n',1)
open(F,'w').write(w); time.sleep(3); size(6,6); time.sleep(2)
r=subprocess.run(['owl-check',F],capture_output=True,text=True).stdout; print(r.split('\n')[0]); assert 'compiles' in r, r
n=int(time.time())
def get():
    global n
    time.sleep(1.0); n+=1; send('probe',n)
    for _ in range(40):
        time.sleep(.25)
        try:
            d=json.load(open(O))
            if d['probe']==n: return d
        except Exception: pass
    raise SystemExit('no probe answer')
fails=0
def ok(t,c,x=''):
    global fails
    print(('PASS ' if c else 'FAIL ')+t,x if not c else '',flush=True); fails+=not c
NOWS=int(time.time())
def base(c):
    send('adv',dict(on=False,leaveAt=-100,at=-100,endAt=-100,hp=3,maxHp=3,gil=0,kills=0,fainted=False,hurtAt=-100,bHp=0,bMax=0,opened=-100,next=0,bHitAt=-100,bDeadAt=-100))
    persist(cls=c,job='sage' if c=='mage' else 'archer',owned=MAGE_OWNED+AR_ALL+['shield'],atro=[],trophies=[],xp=6000,gil=1000,wins=5,phoenix=1,stats={},
      wood=3,arrows=30,earr={'ice':17},stones={'fire':1,'ice':1},grove=[NOWS-9000,NOWS-9000,NOWS],mp=50)
def trip(**k): return adv('tower',20,60,**(dict(mx0=1800,mtx=1800,opened=-100,next=99999,bDeadAt=-100,bHitAt=-100,bReward=0)|k))
base('mage'); d=get(); ok('probe works',d['cls']=='mage')
send('adv',trip(hp=0)); d=get(); ok('knockout: Phoenix Down revives',d['phoenix']==0 and d['adv']['hp']==2 and not d['adv']['fainted'],d['adv'])
g=d['gil']; send('adv',trip(hp=0)); d=get(); ok('knockout: faints, loses trip gil',d['adv']['fainted'] and d['gil']==g-140,(d['gil'],d['adv']))
d2=get(); ok('knockout: only once',d2['gil']==d['gil'])
for c in ('mage','archer'):
    base(c); get()
    f=dict(at=990,kind='gold',side=1,x=50,y=100,hp=0,until=2000,deadAt=1000,hitAt=-100,reward=40,adv=True,slain=True)
    send('adv',trip()); send('foe',f); d=get()
    ok(c+' kill on a trip: paid once',d['gil']==1040 and d['xp']==6010 and d['wins']==6 and d['stats'].get('kill')==1 and d['stats'].get('golds')==1 and d['adv']['gil']==180 and d['foe']['slain'] is False,d)
    ok(c+' gold trophy in own list',('gold' in d['atro'])==(c=='archer') and ('gold' in d['trophies'])==(c=='mage'))
    send('foe',f|{'kind':'slime','reward':5,'adv':False}); d=get(); ok(c+' second kill, at home: paid, not in trip',d['gil']==1045 and d['xp']==6013 and d['adv']['gil']==180,d)
    base(c); send('adv',trip(bHp=0,bHitAt=1000.6)); d=get(); d2=get()
    ok(c+' boss falls: paid once, death timed by the blow',d['adv']['bPaid'] and d['adv']['bDeadAt']==1000.6 and d['gil']>1000 and d2['gil']==d['gil'] and d['stats'].get('boss')==1 and d['wins']==6,d['adv'])
base('archer'); get(); send('fakeNow',int(time.time())); time.sleep(.4); send('cutTrees',[0,1]); d=get(); ok('cut two trees',d['wood']==7 and d['stats'].get('wood')==2 and d['cutTrees']==[] and abs(d['grove'][0]-time.time())<120,d)
send('fletch','plain'); d=get(); ok('fletch plain',d['arrows']==35 and d['wood']==6 and d['fletch']=='',d)
send('fletch','plain'); d=get(); ok('fletch plain again',d['arrows']==40 and d['wood']==5)
send('arrows',78); send('fletch','plain'); d=get(); ok('fletch refused near the cap',d['arrows']==78 and d['wood']==5)
send('fletch','fire'); d=get(); ok('fletch fire',d['earr'].get('fire')==5 and d['stones']['fire']==0 and d['wood']==4,d)
send('fletch','fire'); d=get(); ok('no stone: refused',d['earr']['fire']==5 and d['wood']==4)
send('fletch','ice'); d=get(); ok('17 of 20: refused',d['earr']['ice']==17 and d['stones']['ice']==1)
send('wood',0); send('arrows',10); send('fletch','plain'); d=get(); ok('no wood: refused',d['arrows']==10)
send('grove',[]); d=get(); ok('an empty grove is planted',len(d['grove'])==3)
send('worldTouch',True); d=get(); ok('World Tree: not ready, nothing',d['job']=='archer' and d['worldTouch'] is False)
send('atro',BOSSES); send('stats',{'adaily':10}); get(); send('worldTouch',True); d=get(); ok('World Tree: Warden',d['job']=='warden' and 'warden' in d['owned'] and 'warden' in d['atro'],(d['job'],d['atro']))
print('fails',fails)
