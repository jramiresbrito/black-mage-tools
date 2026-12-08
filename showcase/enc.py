import glob,os,shutil
from PIL import Image,ImageDraw,ImageFont
G='gif/'; O=G+'out/'
fnt=lambda s:ImageFont.truetype('/usr/share/fonts/TTF/JetBrainsMono-Bold.ttf',s)
def frames(n,w):
    r=[]
    for f in sorted(glob.glob(f'{G}{n}/*.png')):
        i=Image.open(f).convert('RGB'); r.append(i.resize((w,round(i.height*w/i.width)),Image.LANCZOS) if i.width!=w else i)
    return r
def enc(n,w,ms,hold=None,crop=None,name=None):
    fs=frames(n,w)
    if crop: fs=[f.crop(crop(f)) for f in fs]
    k=fs[::max(1,len(fs)//12)]; st=Image.new('RGB',(k[0].width,k[0].height*len(k)))
    for a,f in enumerate(k): st.paste(f,(0,a*f.height))
    pal=st.quantize(255,method=Image.Quantize.MEDIANCUT); q=[f.quantize(palette=pal,dither=Image.Dither.NONE) for f in fs]
    d=[ms]*len(q)
    for a,v in (hold or {}).items(): d[a]=v
    p=O+(name or n)+'.gif'; q[0].save(p,save_all=True,append_images=q[1:],duration=d,loop=0,optimize=True,disposal=1); print(n,fs[0].size,len(q),os.path.getsize(p)//1024,'KB')
enc('finale',600,450,{20:900})
enc('kboss',600,130,{19:900}); enc('kfight',600,120); enc('bench',480,120)
enc('elements',600,170,{i*6+5:420 for i in range(8)})
enc('coskills',600,160,{i*6+5:500 for i in range(4)}); enc('supers',600,170,{i*6+5:500 for i in range(3)}); enc('beasts',520,230,{i*3+2:420 for i in range(8)})
enc('walk',600,130,crop=lambda f:(100,190,430,430),name='walk')
fs=[Image.open(f).convert('RGB') for f in sorted(glob.glob(G+'outfits/*.png'))]; W,H=fs[0].size; s=W/600
lab='Black Mage|White Mage|Red Mage|Astral Sage|Archer|Ranger|Scout|Verdant Warden|Druid|Shaman|Spirit Caller|Primal Elder|Knight|Azure cape|Dark Knight|Golden Knight'.split('|')
o=Image.new('RGB',(4*300,4*270),(20,22,36)); d=ImageDraw.Draw(o)
for k,f in enumerate(fs):
    x,y=k%4*300,k//4*270; c=f.crop((round(150*s),round(225*s) if False else round(270*s),round(400*s),round(470*s))); o.paste(c.resize((290,232),Image.LANCZOS),(x+5,y+5)); d.text((x+150,y+254),lab[k],font=fnt(16),fill=(255,224,112),anchor='mm')
o.save(O+'outfits.png')
for k,n in enumerate(('home','storm','wyrm','chaos','druid')):
    for t in('','-old'):
        f=sorted(glob.glob(f'{G}compare{t}/*.png'))[k]; i=Image.open(f).convert('RGB'); i.resize((560,round(i.height*560/i.width)),Image.LANCZOS).save(O+f'{n}{t}.png',optimize=True)
for n in('bosses','creatures','spirits','companions'): shutil.copy(G+n+'.gif',O)
print(sum(os.path.getsize(O+f) for f in os.listdir(O))//1024,'KB in all')
