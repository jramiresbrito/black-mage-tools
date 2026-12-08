# the game on the phone, before and after: draws the tile with two versions of the widget, the clock stopped, and puts them side
# by side. usage: look.py <old.owl> <new.owl> <cls> <job> <robe> <home|walk|sleep> <out.png>
# It puts a widget called bm-look in the launcher for a moment, and takes it away again. The bottom of the tile, which shows the
# calendar, is cut off: never publish a picture without that.
import re,sys,json,subprocess,os,time
from PIL import Image
W=os.path.expanduser('~/.config/omalauncher/widgets/'); H=os.path.dirname(os.path.abspath(__file__))+'/'
old,new,cls,job,robe,mode,out=sys.argv[1:8]
D={'T':100.0}
if mode=='walk': D=dict(json.load(open(H+'scenes/p-walk.json'))['D'],T=100.0); D['adv']=dict(D['adv'],mat=99.5)
elif mode!='home': D['mode']=mode
st=dict(cls=cls,job=job,robe=robe,D=D,xp=1500,gil=3000,arrows=60,seenNews='9.0',owned=['black','default','archer','elven','quiver','druid','knight','kn-iron','kn-shield2','staff',job,robe])
def shot(src,tag):
    s=open(src).read().replace('  size: 6x4\n','  size: 6x6\n',1)
    for k,v in st.items():
        s,n=re.subn(r'(?m)^(  state %s = ).*?( persist)?$'%k,lambda m:m[1]+json.dumps(v)+(m[2] or ''),s); assert n==1,(k,n)
    n='bm-look-'+tag+'.owl'; f=W+n; open(f,'w').write(s); os.chmod(f,0o600); time.sleep(1.5)
    try:
        r=subprocess.run(['owl-check',f],capture_output=True,text=True,timeout=60); print(tag,[l.strip() for l in (r.stdout+r.stderr).split('\n') if 'runtime' in l])
        return Image.open(W+'.preview/'+n+'.png').convert('RGB').crop((0,0,1440,1230))
    finally:
        for x in (f,W+'.preview/'+n+'.png',W+'.preview/'+n+'.screen.png',W+'.errors/'+n+'.txt'):
            if os.path.exists(x): os.remove(x)
a,b=shot(old,'a'),shot(new,'b'); o=Image.new('RGB',(a.width*2,a.height)); o.paste(a,(0,0)); o.paste(b,(a.width,0)); o.save(out)
