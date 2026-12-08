# records a version of the game, the clock pinned, for before/after GIFs. usage: rec905.py <widget.owl> <before|after> <scene>...
# into gif905/<scene>-<which>/NNN.png. The bottom of the tile, which shows the calendar, is cut off.
import json,os,subprocess,sys,time
from PIL import Image
W=os.path.expanduser('~/.config/omalauncher/widgets'); src,which=sys.argv[1:3]; N=f'bm-rec-{os.getpid()}'; F=f'{W}/{N}.owl'; last={}
def S(k,v):
    if last.get(k)==v: return
    r=subprocess.run(['owl-send',F,'set',k,json.dumps(v)],capture_output=True,text=True,timeout=30)
    if r.returncode: raise SystemExit(f'send {k}: {r.stdout}{r.stderr}')
    last[k]=v
class Rec:
    def __init__(s,n): s.d=f'gif905/{n}-{which}'; os.makedirs(s.d,exist_ok=True); s.n=0
    def f(s,**D):
        S('D',D); time.sleep(.3); subprocess.run(['owl-check',F],capture_output=True,text=True,timeout=60)
        Image.open(f'{W}/.preview/{N}.owl.png').convert('RGB').crop((0,0,1440,1230)).resize((720,615),Image.LANCZOS).save(f'{s.d}/{s.n:03d}.png'); s.n+=1
NO=999999999
def adv(**k): return dict(dict(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../profiler/scenes/p-walk.json')))['D']['adv'],mat=50,mx0=300,mtx=300,my0=170,mty=170),**k)
def who(c,j): S('cls',c); S('job',j)
def fight(c,j):
    who(c,j); r=Rec('fight-'+c); t=200
    for i in range(28):
        q=i*.1; up=q<1.4; s=.2 if up else 1.6; y=108 if up else 300; x=327
        D=dict(T=t+q,mode='adventure',adv=adv(),foe=dict(adv=True,kind='goblin',side=1,at=90,x=x-16,y=y-18,sx=x-16,sy=y-18,tx=x-16,ty=y-18,hp=3 if q<s+.6 else 2,mhp=3,until=NO,deadAt=-100,hitAt=t+s+.6,reward=0))
        D['shot']=dict(at=t+s,tx=x,ty=y,crit=False,el='fire') if q>=s else dict(at=-100,tx=0,ty=0,crit=False)
        r.f(**D)
def sc_fight(): fight('archer','archer'); fight('mage','black')
def sc_walk():
    for c,j in(('archer','archer'),('mage','black'),('druid','druid')):
        who(c,j); r=Rec('walk-'+c)
        for k in range(4): r.f(T=300.02+k*.125,mode='adventure',adv=adv(mat=299,mx0=60,mtx=1650),advU=.18,advV=.5,foe=dict(adv=True,kind='goblin',side=1,at=-100,x=0,y=0,hp=0,until=-100,deadAt=-100,hitAt=-100,reward=0))
def sc_pet():
    who('mage','black'); S('go',dict(at=400.4,fx=110,fy=200,tx=270,ty=205,hold=1.2)); r=Rec('pet')
    for i in range(34): r.f(T=400+i*.13,cat='follow',hour=13,rain=False,mode='go')
open(F+'.t','w').write(open(src).read().replace('  size: 6x4\n','  size: 6x6\n',1)); os.chmod(F+'.t',0o600); os.replace(F+'.t',F); time.sleep(8)
try:
    S('owned',['black','default','staff','archer','elven','quiver','druid','knight','kn-iron']); S('xp',1500); S('mp',60); S('arrows',60); S('seenNews','99')
    for n in sys.argv[3:]: a=time.time(); globals()['sc_'+n](); print(which,n,round(time.time()-a),'s',flush=True)
finally:
    os.remove(F); time.sleep(4)
    for x in ('.preview/%s.owl.png','.preview/%s.owl.screen.png','.errors/%s.owl.txt','.check/%s.owl.txt'):
        x=f'{W}/{x%N}'
        if os.path.exists(x): os.remove(x)
print('done',flush=True)
