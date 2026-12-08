# the white flash: an attack must never set it off, and nothing may turn the tile solid white
exec(open('hudtest.py').read().split("walk=lambda")[0])
import shutil
_render=render
def render(*a):
    for i in range(4):
        try: return _render(*a)
        except SystemExit:
            if i==3: raise
            time.sleep(3)
from PIL import Image
B={'T':1000.0,'hour':13,'mode':'free','cat':'rug'}
IDLE=dict(on=False,leaveAt=-100,at=-100,endAt=-100,hp=3,maxHp=3,gil=0,kills=0,fainted=False,hurtAt=-100,bHp=0,bMax=0,opened=-100,next=0,bHitAt=-100,bDeadAt=-100)
ADV={'T':1000.0,'hour':13,'lv':24,'mode':'adventure'}
SRC=''
def white(D,cast,age):
    # the crystal's time is written into the source, so it can't arrive late
    s=SRC
    for a in ('T >= castAt','T - castAt'):
        assert a in s; s=s.replace(a,a.replace('castAt',f'({cast})'))
    open('widget.owl','w').write(s)
    a,b=render('flash',D|{'shot':dict(at=1000-age,tx=300,ty=300,crit=False,el='')} if age else D)
    im=Image.open(a).convert('RGB'); im=im.crop((10,10,im.width-10,int(im.height*.7))).resize((120,90))
    px=list(im.getdata()); return sum(min(p)>=245 for p in px)/len(px), sum(map(min,px))/len(px)
fails=0
def ok(t,c,x):
    global fails
    print('PASS' if c else 'FAIL',t,x,flush=True); fails+=not c
def setup(c):
    send('adv',IDLE)
    if c=='mage': mage_sage()
    elif c=='archer': archer(AR_ALL+['warden'],BOSSES,9000,80,6,{},{'bolt':20},[0,0,0],job='warden',ammo='bolt')
    else: persist(cls='druid',job='druid',robe='default',owned=['black','default','sage','archer','warden','druid'],dtro=[],xp=6000,mp=50)
    persist(seenNews='8.0')
def wh(f):
    global SRC
    SRC=open(f).read(); shutil.copy(f,'widget.owl'); render('warm',B); size(6,6); time.sleep(2)
wh('widget-official.owl'); setup('mage'); time.sleep(2)
s,m=white(B,5000,.3); ok('7.0 goes solid white on an attack (the bug)',s>.9,(round(s,3),round(m)))
wh('widget-8.0.owl'); GOOD=SRC; assert GOOD.count('      if crystalCast {')==1
BAD=GOOD.replace('      if crystalCast {','      if casting {')
for c in ('mage','archer','druid'):
    setup(c); time.sleep(2)
    scenes={'home':B}
    if c!='druid': scenes['boss']=ADV|{'adv':adv('tower',44,60)}
    for n,D in scenes.items():
        SRC=BAD; s,m=white(D,5000,.3); ok(f'{c} {n}: 8.0 with the bug put back goes white',s>.9,(round(s,3),round(m)))
        SRC=GOOD; s0,m0=white(D,-100,0)
        for cast in (1001,5000,900):
            for age in (.05,.3,.6):
                s,m=white(D,cast,age); ok(f'{c} {n}: attack +{age}s, crystal time {cast}: no white',s<s0+.1 and m<m0+40,(round(s,3),round(m),round(m0)))
    h0=white(B,-100,0)[1]; s,m=white(B,999.95,0); ok(f'{c}: a real crystal tap still flashes, softly',s<.5 and m>h0+20,(round(s,3),round(m),round(h0)))
print('FLASHDONE fails',fails)
