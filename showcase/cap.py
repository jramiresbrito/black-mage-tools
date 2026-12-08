# cap.py <scene>...: records scenes of 9.0 frame by frame, the clock pinned, into gif/<scene>/NNN.png
import json,os,subprocess,sys,time,shutil
from PIL import Image
W=os.path.expanduser('~/.config/omalauncher/widgets'); N='black-mage-dev'; F=f'{W}/{N}.owl'
last={}
def S(k,v):
    if last.get(k)==v: return
    r=subprocess.run(['owl-send',F,'set',k,json.dumps(v)],capture_output=True,text=True,timeout=30)
    if r.returncode: print('send',k,r.stdout,r.stderr,flush=True)
    last[k]=v
def grab(path,screen=False):
    time.sleep(.35); r=subprocess.run(['owl-check',F],capture_output=True,text=True,timeout=60)
    for l in r.stdout.splitlines():
        if 'rror' in l or 'more than' in l: print(path,l,flush=True)
    im=Image.open(f'{W}/.preview/{N}.owl'+('.screen' if screen else '')+'.png').convert('RGB')
    # never the box at the bottom: it shows the phone's calendar
    if not screen: im=im.crop((0,0,1394,1230)).resize((600,529),Image.LANCZOS)
    im.save(path)
class Rec:
    def __init__(s,n): s.d=f'gif/{n}'; shutil.rmtree(s.d,ignore_errors=True); os.makedirs(s.d); s.n=0
    def f(s,**D): S('D',D); grab(f'{s.d}/{s.n:03d}.png'); s.n+=1
NO=999999999
def adv(dg,hp=20,mx=1650,my=190,bNext=NO,bHit=-100,key=True,**k): return dict(dict(on=True,leaveAt=-90,fx=0,fy=0,wd=1,at=-80,endAt=NO,hp=12,maxHp=13,gil=64,kills=4,bonus=1,opened=-100,loot=0,found=False,fainted=False,hurtAt=-100,next=NO,trip=1,dg=dg,bAt=-100,bNext=bNext,bDeadAt=-100,bHitAt=bHit,bReward=0,mat=100,sAt=-100,sRes=True,key=key,side=False,sideAt=-100,sideLoot=0,bHp=hp,bMax=20 if hp else 0,mx0=60,mtx=mx,my0=200,mty=my),**k)
def foe(kind,x,y,hp=3,hit=-100,dead=-100): return dict(at=-60,kind=kind,side=1,x=0,y=0,hp=hp,mhp=3,until=NO,deadAt=dead,hitAt=hit,reward=10,adv=True,sx=x,sy=y,tx=x,ty=y,sat=-60)
ALL=['black','default','archer','sage','druid','knight','warden','elder','kn-iron','cape','staff','fira','firaga','cure','shield','moogle','pom-blast','elven','quiver','aim','volley','snare','falcon','falcon-dive','mend','howl','eaglet','eagle-gale','kn-mythril','kn-shield1','kn-shield2','kn-chain','kn-plate','kn-bash','kn-whirl','kn-stand','kn-panther','kn-pounce']+['m-'+e for e in'ice bolt water wind rock dark holy'.split()]
def who(c,j,robe='default'): S('cls',c); S('job',j); S('robe',robe)
def base():
    S('owned',ALL); S('xp',8645); S('gil',12400); S('mp',60); S('seenNews','9.0'); S('arrows',60); S('ksword','kn-mythril'); S('dtro',['ruins','caves','keep','shrine','tower','rift','throne'])
CEL=dict(room='cellar',hour=13,rain=False)
DX,DY=327,190
def sc_elements():
    who('mage','black'); r=Rec('elements'); t=700
    for e,dg in(('fire','ruins'),('rock','caves'),('water','keep'),('bolt','shrine'),('ice','tower'),('wind','rift'),('dark','throne'),('holy','eclipse')):
        if e=='holy': who('mage','sage')
        S('mEl',e); t+=10
        for q in(0,.14,.3,.4,.5,.58,.66,.76,.9,1.15):
            r.f(T=t+.3+q,mode='adventure',adv=adv(dg,hp=20 if q<.6 else 14,bHit=t+.9),shot=dict(at=t+.3,tx=1749,ty=150,crit=False,el=e))
def sc_kfight():
    who('knight','knight'); r=Rec('kfight'); t=800
    for i in range(34):
        q=i*.08; hp=3 if q<.35 else 2 if q<1.0 else 1 if q<1.85 else 0
        hit=t+.35 if q<1 else t+1.0 if q<1.85 else t+1.85
        S('swing',dict(at=t+.2,left=False,ux=1,uy=0) if q<1.5 else dict(at=t+1.7,left=False,ux=1,uy=0,all=True)); S('bashAt',t+.88)
        r.f(T=t+q,mode='adventure',adv=adv('tower',hp=0,mx=190,key=False),foe=foe('zombie',262,225,hp,hit,t+1.9 if hp==0 else -100))
def sc_bench():
    who('knight','knight'); S('workAt',int(time.time())); r=Rec('bench')
    for i in range(20): r.f(T=600+i*.15,hour=19,mode='meditate',rain=False)
    S('workAt',0)
SC={k[3:]:v for k,v in list(globals().items()) if k.startswith('sc_')}
if __name__=='__main__':
    subprocess.run(['python3','mk.py','t2.owl'],check=True); shutil.move('t2.owl',F); time.sleep(15); print(subprocess.run(['owl-check',F],capture_output=True,text=True).stdout.splitlines()[:1],flush=True)
    try:
        base()
        for n in sys.argv[1:]: a=time.time(); SC[n](); print(n,len(os.listdir('gif/'+n)),round(time.time()-a),'s',flush=True)
    except Exception as e: import traceback; traceback.print_exc()
    finally: subprocess.run(['bash','clean.sh']); subprocess.run(['rm','-f',f'{W}/.removed/{N}.owl']); print('CLEANED',flush=True)
