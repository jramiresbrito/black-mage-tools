# cap2.py <scene>...: the rest of the scenes; STILL=1 keeps the menu screen (slower), SRC=<file> records another version
import re,sys,os
import cap
from cap import *
def grab(path,screen=False):
    time.sleep(.3); r=subprocess.run(['owl-check',F],capture_output=True,text=True,timeout=90)
    for l in r.stdout.splitlines():
        if 'rror' in l or 'more than' in l: print(path,l,flush=True)
    im=Image.open(f'{W}/.preview/{N}.owl'+('.screen' if screen else '')+'.png').convert('RGB')
    if not screen: im=im.crop((0,0,1394,1230)).resize((836,738),Image.LANCZOS)
    im.save(path)
cap.grab=grab
FT=(.18,.36,.48,.62,.74,.95)
def sc_elements():
    who('mage','black'); r=Rec('elements'); t=700
    for e,dg in(('fire','ruins'),('rock','caves'),('water','keep'),('bolt','shrine'),('ice','tower'),('wind','rift'),('dark','throne'),('holy','eclipse')):
        if e=='holy': who('mage','sage')
        S('mEl',e); t+=10
        for q in FT: r.f(T=t+q,mode='adventure',adv=adv(dg,hp=20 if q<.6 else 14,bHit=t+.6),shot=dict(at=t,tx=1749,ty=150,crit=False,el=e))
def sc_kboss():
    who('knight','knight'); r=Rec('kboss'); t=820; S('bashAt',t+.75)
    for q in(0,.1,.2,.3,.42,.6,.8,.95,1.15,1.35,1.5,1.6,1.75,1.9,2.1,2.2,2.35,2.5,2.7,3.0):
        S('swing',dict(at=t+.05,left=False,ux=.9,uy=-.4) if q<1.2 else dict(at=t+1.3,left=False,ux=.9,uy=-.4,all=True)); S('pounce',dict(at=t+2.0,tx=1745,ty=200,dmg=0,boss=True,done=True,big=True))
        hit=t+.2 if q<1.2 else t+1.45 if q<2.3 else t+2.35
        r.f(T=t+q,mode='adventure',adv=adv('tower',hp=18 if q<.2 else 15 if q<1.45 else 11 if q<2.35 else 7,bHit=hit if t+q>=hit else -100,mx=1690,my=185))
def sc_finale():
    who('knight','knight'); S('zodDone',True); S('zodiac',dict(archer=3,druid=3,knight=3)); S('sageStars',['a','b','c']); S('zEndAt',900); r=Rec('finale')
    for i in range(20): r.f(T=900.3+i*.9,room='roof',hour=22,rain=False)
    S('zEndAt',-100); r.f(T=930.2,room='roof',hour=22,rain=False)
def sc_companions():
    r=Rec('coskills'); t=1000
    for c,j in(('mage','red'),('archer','archer'),('druid','druid'),('knight','knight')):
        who(c,j); t+=20; S('pounce',dict(at=t,tx=DX,ty=DY+26,dmg=0,boss=False,done=True,big=True))
        for q in(.05,.2,.34,.45,.6,.95): r.f(T=t+q,**CEL)
def sc_spirits():
    who('druid','druid'); r=Rec('beasts'); t=1200
    for b in('golem','turtle','hippo','fire','lion','eagle','wolf','unicorn'):
        t+=20; S('trBeast',dict(id=b,at=t,x=170,y=242,big=False))
        for q in(.3,.6,.85,1.05): r.f(T=t+q,**CEL)
def sc_supers():
    r=Rec('supers'); t=1500
    for c,j,k in(('mage','sage','starfall'),('archer','warden','rain'),('archer','archer','volley')):
        who(c,j); t+=20; S('trn',dict(id=k,at=t,el='fire'))
        for q in(.1,.28,.42,.55,.68,.82,1.0,1.3): r.f(T=t+q,**CEL)
    S('trn',dict(id='',at=-100,el=''))
def sc_outfits():
    r=Rec('outfits')
    for c,l in(('mage',(('black','default'),('white','default'),('red','default'),('sage','default'))),('archer',(('archer','default'),('ranger','default'),('scout','default'),('warden','default'))),('druid',(('druid','default'),('shaman','default'),('caller','default'),('elder','default'))),('knight',(('knight','default'),('knight','kn-azure'),('kn-dark','default'),('kn-gold','default')))):
        for j,ro in l: who(c,j,ro); r.f(T=600.2,**CEL)
def sc_walk():
    r=Rec('walk')
    for c,j in(('mage','black'),('archer','archer'),('druid','druid'),('knight','knight')):
        who(c,j)
        for i in range(8): r.f(T=640.01+i*.125,wk=True,wx=20,wy=0,**CEL)
def sc_compare():
    r=Rec('compare'+os.environ.get('TAG','')); t=700
    S('cls','mage'); S('job','black'); r.f(T=600.2,hour=13,mode='meditate',rain=False)
    for c,j,dg in(('mage','black','caves'),('mage','black','rift'),('archer','archer','throne')): S('cls',c); S('job',j); r.f(T=700.3,mode='adventure',adv=adv(dg,mx=1650))
    S('cls','druid'); S('job','druid'); r.f(T=600.2,hour=13,mode='free',roll=.1,rain=False)
def sc_screens():
    r=Rec('screens')
    for c,j,tab in(('knight','knight','shop'),('knight','knight','status'),('mage','black','quest'),('knight','knight','stars')): who(c,j); S('D',dict(T=600.2,hour=13)); S('tab',tab); grab(f'gif/screens/{c}-{tab}.png',True)
SC={k[3:]:v for k,v in list(globals().items()) if k.startswith('sc_')}
if __name__=='__main__':
    src=os.environ.get('SRC'); subprocess.run(['python3','mk.py','t2.owl'],check=True); s=open('t2.owl').read()
    if src: s=open(src).read().replace('  size: 6x4\n','  size: 6x6\n',1)
    if not os.environ.get('STILL'):
        i=s.index('\n  screen {\n'); j=s.index('\n  }\n',i); s=s[:i]+s[j+4:]
    for n,k in(('walkDX','wx'),('walkDY','wy'),('walking','wk')): s,c=re.subn(r'\n  let %s = (.*)'%n,r'\n  let %s = D.%s != null ? D.%s : (\1)'%(n,k,k),s)
    open('t2.owl','w').write(s); shutil.move('t2.owl',F); time.sleep(15); print(subprocess.run(['owl-check',F],capture_output=True,text=True).stdout.splitlines()[:2],flush=True)
    try:
        base()
        for n in sys.argv[1:]: a=time.time(); SC[n](); print(n,round(time.time()-a),'s',flush=True)
    except Exception as e: import traceback; traceback.print_exc()
    finally: subprocess.run(['bash','clean.sh']); subprocess.run(['rm','-f',f'{W}/.removed/{N}.owl']); print('CLEANED',flush=True)
