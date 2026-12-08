import os,time,sys
def note(*a):
    with open('last.log','a') as f:
        f.write(time.strftime('%H:%M:%S ')+' '.join(map(str,a))+'\n'); f.flush(); os.fsync(f.fileno())
def mem(): return [l.split()[1] for l in open('/proc/meminfo') if l.startswith('MemAvailable')][0]
import subprocess,shutil
from PIL import Image
W=os.path.expanduser('~/.config/omalauncher/widgets'); F=W+'/black-mage-dev.owl'; P=W+'/.preview/black-mage-dev.owl.png'
good=open('widget-8.0.owl').read()
for a in ('T >= castAt','T - castAt'): assert a in good; good=good.replace(a,a.replace('castAt','(5000)'))
D="  let D = {T: 1000, hour: 13, mode: \"free\", cat: \"rug\", shot: {at: 999.7, tx: 300, ty: 300, crit: false, el: \"\"}}\n"
assert good.count('  state D = {}\n')==1; good=good.replace('  state D = {}\n',D)
assert good.count('      if crystalCast {')==1
bad=good.replace('      if crystalCast {','      if casting {')
for name,src in (('bug put back',bad),('fixed',good)):
    note('loading',name,'available kB',mem()); open('.t.owl','w').write(src); os.replace('.t.owl',F); time.sleep(15)
    note('loaded, drawing'); r=subprocess.run(['timeout','60','owl-check',F],capture_output=True,text=True); note(r.returncode,(r.stdout+r.stderr)[:160].replace('\n',' | '))
    im=Image.open(P).convert('RGB'); im=im.crop((10,10,im.width-10,int(im.height*.5))).resize((120,60)); px=[im.getpixel((x,y)) for x in range(120) for y in range(60)]
    note('RESULT',name,'white share',round(sum(min(p)>=245 for p in px)/len(px),3),'mean',round(sum(map(min,px))/len(px)))
    time.sleep(15)
note('SURVIVED')
