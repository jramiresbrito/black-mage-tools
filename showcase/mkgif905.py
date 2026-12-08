# before/after GIFs from rec905.py's frames, into gif905/
import os,subprocess,glob,shutil
from PIL import Image,ImageDraw,ImageFont
import sys
FT=next(iter(sorted(glob.glob('/usr/share/fonts/**/*Bold.ttf',recursive=True),key=lambda p:('Sans' not in p,len(p)))),None); f=ImageFont.truetype(FT,17) if FT else ImageFont.load_default()
def gif(name,panels,n,ms,z=1,hold=0):
    d='gif905/tmp'; shutil.rmtree(d,ignore_errors=True); os.makedirs(d); H=30; G=6
    w,h=[(b[2]-b[0],b[3]-b[1]) for _,_,b in panels][0]; w=int(w*z);h=int(h*z)
    for k in range(n+hold):
        o=Image.new('RGB',(len(panels)*(w+G)-G,h+H),(18,16,28)); dr=ImageDraw.Draw(o)
        for i,(src,lab,b) in enumerate(panels):
            o.paste(Image.open(f'gif905/{src}-{lab}/{min(k,n-1):03d}.png').crop(b).resize((w,h),Image.NEAREST if z>1 else Image.LANCZOS),(i*(w+G),H)); x=i*(w+G)+w/2
            dr.text((x,H/2),lab,font=f,anchor='mm',fill=(255,150,130) if lab=='before' else (140,240,160))
        o.save(f'{d}/{k:03d}.png')
    subprocess.run(['ffmpeg','-v','error','-y','-framerate',f'1000/{ms}','-i',d+'/%03d.png','-vf','split[a][b];[a]palettegen=max_colors=160[p];[b][p]paletteuse=dither=none','-loop','0',f'gif905/{name}.gif'],check=True); shutil.rmtree(d); print(name,o.size,os.path.getsize(f'gif905/{name}.gif')//1024,'KB')
A=(190,130,430,600)
gif('fight',[(s,l,A) for s in('fight-archer','fight-mage') for l in('before','after')],28,100)
B=(230,265,390,435)
gif('walk',[(s,l,B) for s in('walk-archer','walk-mage','walk-druid') for l in('before','after')],4,125)
gif('pet',[('pet',l,(150,350,640,580)) for l in('before','after')],23,130,hold=6)
