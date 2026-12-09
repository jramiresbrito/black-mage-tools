# the hero on the phone, moment by moment, the clock stopped at each. usage: frames.py <widget.owl> <cls> <job> <robe> <home|walk|JSON of D> <out.png> <T>...
# Puts a widget called bm-look-<number> in the launcher for a moment, and takes it away again: a new name each time, as the launcher
# keeps the values of a name it knows. SIZE=6x3, CROP=x0,y0,x1,y1 and OWN=id,id are options.
# The bottom of the tile, which shows the calendar, is cut off: never publish a picture without that.
import re,sys,json,subprocess,os,time
from PIL import Image
W=os.path.expanduser('~/.config/omalauncher/widgets/'); H=os.path.dirname(os.path.abspath(__file__))+'/'
src,cls,job,robe,mode,out=sys.argv[1:7]; TS=[float(x) for x in sys.argv[7:]]
D={}
if mode=='walk': D=dict(json.load(open(H+'scenes/p-walk.json'))['D'])
elif mode!='home': D=json.loads(mode)
own=['black','default','archer','elven','quiver','druid','knight','kn-iron','kn-shield2','staff',job,robe]+[x for x in os.environ.get('OWN','').split(',') if x]
st=dict(cls=cls,job=job,robe=robe,xp=1500,gil=3000,arrows=60,seenNews='99',owned=own)
s0=open(src).read().replace('  size: 6x4\n','  size: %s\n'%os.environ.get('SIZE','6x6'),1); n=f'bm-look-{os.getpid()}.owl'; f=W+n; ims=[]
for k,v in st.items():
    s0,c=re.subn(r'(?m)^(  state %s = ).*?( persist)?$'%k,lambda m:m[1]+json.dumps(v),s0); assert c==1,(k,c)
try:
    for T in TS:
        d=dict(D,T=T)
        if mode=='walk': d['adv']=dict(d['adv'],mat=TS[0]-.5)
        s,c=re.subn(r'(?m)^  state D = \{\}$',lambda m:'  let D = '+json.dumps(d),s0); assert c==1
        open(f+'.t','w').write(s); os.chmod(f+'.t',0o600); os.replace(f+'.t',f); time.sleep(2)
        r=subprocess.run(['owl-check',f],capture_output=True,text=True,timeout=60); print(T,[l.strip() for l in (r.stdout+r.stderr).split('\n') if 'runtime' in l or 'rror' in l],flush=True)
        ims.append(Image.open(W+'.preview/'+n+'.png').convert('RGB').crop((0,0,1440,1230)))
finally:
    for x in (f,f+'.t'):
        if os.path.exists(x): os.remove(x)
    time.sleep(3)      # the launcher may still be writing its pictures
    for x in (W+'.preview/'+n+'.png',W+'.preview/'+n+'.screen.png',W+'.errors/'+n+'.txt',W+'.check/'+n+'.txt'):
        if os.path.exists(x): os.remove(x)
if os.environ.get('CROP'): b=tuple(map(int,os.environ['CROP'].split(','))); ims=[i.crop(b) for i in ims]
c=min(len(ims),4); w,h=ims[0].size; o=Image.new('RGB',(w*c,h*-(-len(ims)//c)))
for k,i in enumerate(ims): o.paste(i,(k%c*w,k//c*h))
o.save(out); print(o.size)
