import subprocess,time,json,os,shutil
W=os.path.expanduser('~/.config/omalauncher/widgets'); F=W+'/black-mage-dev.owl'; P=W+'/.preview/black-mage-dev.owl'; O='rules.out'
src=open('w82e.owl').read()
def load(D,force=False):
    s=src; a='  state D = {}\n'; assert s.count(a)==1
    s=s.replace(a,'  let D = '+D+'\n')
    if force: s=s.replace('if T >= brewAskAt && T - brewAskAt < 6 {','if true {')
    b='  // a finished brew bottles an Ether, up to three\n'; assert s.count(b)==1
    ks=['ethers','ethers2','ethers3','herbs','mp','cls']
    s=s.replace(b,'  let brewsDone = get(stats, "brew", 0)\n  state probe = 0\n  on probe { run("printf %s ${sh(toJson({probe: probe, '+', '.join(f'{k}: {k}' for k in ks)+', best: vialBest, maxMp: maxMp, br: brewsDone}))} > '+O+'.t && mv '+O+'.t '+O+'") }\n'+b)
    open('.t.owl','w').write(s); os.replace('.t.owl',F); time.sleep(8)
    r=subprocess.run(['timeout','60','owl-check',F],capture_output=True,text=True).stdout; print(r[:400],flush=True)
def send(k,v): subprocess.run(['owl-send',F,'set',k,json.dumps(v)],check=True,capture_output=True)
n=int(time.time())
def get():
    global n
    time.sleep(.8); n+=1; send('probe',n)
    for _ in range(30):
        time.sleep(.2)
        try:
            d=json.load(open(O))
            if d['probe']==n: return d
        except Exception: pass
    raise SystemExit('no probe answer')
def ok(t,c,x): print('PASS' if c else 'FAIL',t,'' if c else x,flush=True)
def redraw(to):
    h=subprocess.run(['sha256sum',F],capture_output=True,text=True).stdout.split()[0]
    open(W+'/.check/black-mage-dev.owl.want','w').write(h+'\n'); time.sleep(5); shutil.copy(P+'.png',to)
load('{room: "cellar", hour: 13}',True)
for k,v in dict(cls='mage',job='sage',owned=['black','default','sage'],xp=6000,ethers=1,ethers2=0,ethers3=0,herbs=9,stats={},mp=10,seenNews='8.2').items(): send(k,v)
d=get()
for k,c,e in ((0,1,(2,0,0)),(1,2,(2,1,0)),(2,3,(2,1,1))):
    h=d['herbs']; send('brewPick',k); d=get(); ok(f'brew {k}: {c} herbs',d['herbs']==h-c and (d['ethers'],d['ethers2'],d['ethers3'])==e and d['br']==k+1,d)
send('herbs',2); send('brewPick',2); d=get(); ok('a Great Ether needs 3 herbs',d['herbs']==2 and d['ethers3']==1,d)
send('ethers2',3); send('herbs',9); send('brewPick',1); d=get(); ok('no more than three of a size',d['ethers2']==3 and d['herbs']==9,d)
for k,g in ((0,12),(1,24),(2,36)):
    send('mp',10); b=get(); send('drink',k); d=get(); ok(f'drink {k}: +{g}',d['mp']==10+g,(b,d))
d=get(); ok('one of each gone',(d['ethers'],d['ethers2'],d['ethers3'])==(1,2,0),d)
send('mp',d['maxMp']); send('drink',0); d=get(); ok('full: none wasted',d['ethers']==1,d)
send('mp',d['maxMp']-30); send('ethers3',1); d=get(); ok('in a fight, 30 MP short: the Hi-Ether',d['best']==1,d)
send('mp',d['maxMp']-5); d=get(); ok('5 short: the smallest',d['best']==0,d)
send('mp',5); d=get(); ok('nearly empty: the Great Ether',d['best']==2,d)
send('cls','druid'); d=get(); ok('the Druid grabs only the plain one',d['best']==0,d)
send('drink',2); d=get(); ok('and can\'t drink the others',d['ethers3']==1,d); send('cls','mage')
send('ethers',3); send('ethers2',2); send('ethers3',1); send('herbs',2); time.sleep(1); redraw('shots/e1.png')
load('{hour: 13, lv: 24, T: 1000, mode: "adventure", adv: {on: true, leaveAt: 900, at: 902, endAt: 999999, fx: 0, fy: 0, wd: 1, hp: 7, maxHp: 9, gil: 10, kills: 1, opened: -100, loot: 0, found: false, fainted: false, hurtAt: -100, next: 99999, trip: 1, dg: "keep", key: false, bHp: 0, bMax: 0, bAt: -100, bNext: 0, bDeadAt: -100, bHitAt: -100, bReward: 0, mat: -100, sAt: -100, sRes: true, mx0: 200, my0: 80, mtx: 200, mty: 80}}')
send('phoenix',1); time.sleep(1); redraw('shots/e2.png')
print('DONE')
