# the showcase GIFs made straight from the sprites: the bosses, the monsters and pets, the spirits and companions
import json,math,os
from PIL import Image,ImageDraw,ImageFont
import creatures as cr,bosses as bo,pets,panther2
from beasts import PALS
F=json.load(open('creatures.json')); B=json.load(open('bosses.json')); Bt=json.load(open('beasts.json')); Pt=json.load(open('pets.json')); Pn=json.load(open('panther2.json'))
fnt=lambda s:ImageFont.truetype('/usr/share/fonts/TTF/JetBrainsMono-Bold.ttf',s)
BG=(20,22,36)
def pic(rows,pal): return cr.img(rows,pal) if False else _pic(rows,pal)
def _pic(rows,pal):
    w=max(map(len,rows)); im=Image.new('RGBA',(w,len(rows)))
    for y,r in enumerate(rows):
        for x,c in enumerate(r):
            if c not in'. ': im.putpixel((x,y),tuple(int(pal[c][i:i+2],16) for i in(1,3,5))+(255,))
    return im
def white(im): w=Image.new('RGBA',im.size,(255,255,255,255)); w.putalpha(im.getchannel('A')); return w
def grid(name,cells,cols,cw,ch,z,n,ms):
    "cells: (label, frame -> (picture, dx, dy)); n frames"
    rows=-(-len(cells)//cols); out=[]
    for t in range(n):
        im=Image.new('RGB',(cols*cw,rows*ch),BG); d=ImageDraw.Draw(im)
        for k,(lab,f) in enumerate(cells):
            X,Y=k%cols*cw,k//cols*ch; d.rounded_rectangle([X+4,Y+4,X+cw-5,Y+ch-5],10,fill=(30,33,52),outline=(62,68,104))
            p,dx,dy=f(t); p=p.resize((p.width*z,p.height*z),Image.NEAREST); d.ellipse([X+cw*.24,Y+ch-46,X+cw*.76,Y+ch-32],fill=(18,20,32))
            im.paste(p,(round(X+cw/2-p.width/2+dx*z),round(Y+(ch-26)/2-p.height/2+dy*z)),p); d.text((X+cw/2,Y+ch-19),lab,font=fnt(13),fill=(255,224,112),anchor='mm')
        out.append(im)
    pal=out[0].quantize(255,method=Image.Quantize.MEDIANCUT)
    st=Image.new('RGB',(out[0].width,out[0].height*min(3,n))); [st.paste(out[i*(n//3) if n>=3 else i],(0,i*out[0].height)) for i in range(min(3,n))]
    pal=st.quantize(255,method=Image.Quantize.MEDIANCUT); q=[o.quantize(palette=pal,dither=Image.Dither.NONE) for o in out]
    q[0].save(f'gif/{name}.gif',save_all=True,append_images=q[1:],duration=ms,loop=0,optimize=True,disposal=1); print(name,out[0].size,os.path.getsize(f'gif/{name}.gif')//1024,'KB')
def boss(b,k):
    q=[cr.img(r,bo.P[b]) for r in B[b]]; w=white(q[0])
    def f(t):
        u=(t-k*2)%24; bob=math.sin(t/24*6.283*2)*1.6
        return (q[1],[-1,1][u%2],bob) if u<7 else (w,0,bob) if u==10 else (q[0],0,bob)
    return f
grid('bosses',[(l,boss(b,k)) for k,(b,l) in enumerate((('ice','Ice Bomb'),('storm','Storm Bomb'),('magma','Magma Bomb'),('tide','Tide Bomb'),('golem','Iron Golem'),('wyrm','Void Wyrm'),('chaos','Chaos'),('eclipse','The Eclipse'),('blight','Hollow King'),('nameless','Nameless Beast')))],5,236,250,2,24,90)
two=lambda a,b,s=2:(lambda t:((a,b)[t//s%2],0,0))
mon=[(l,two(cr.img(F['mon'][k][0],cr.P[n]),cr.img(F['mon'][k][1],cr.P[n]))) for k,(n,l) in enumerate(zip(cr.MON,('Slime','Gold Slime','Bat','Goblin','Zombie (new!)')))]
def pet(k,n):
    q=[cr.img(r,cr.P[n]) for r in F['pet'][k]]; return lambda t:(q[2+t//2%2],0,0) if t%16<8 else (q[1] if t%16==11 else q[0],0,0)
pe=[(l,pet(k,n)) for k,(n,l) in enumerate(zip(cr.PET,('Cat','Fox','Dog (new!)','Little treant')))]
ch=[cr.img(r,cr.P['choco']) for r in F['choco']]
grid('creatures',mon+pe+[('Chocobo',two(ch[0],ch[1]))],5,196,176,3,16,100)
def beast(n):
    q=[_pic(Bt[n+p],PALS[n]) for p in'SABX']; return lambda t:(q[[1,0,2,0][t//2%4]],0,0) if t%16<11 else (q[3],[0,2,4,2,0][t%16-11],0)
def bird(pl):
    q=[_pic(Pt['bird'+p],pl) for p in'ABCD']; return lambda t:(q[[0,1,2,1][t//2%4]],0,math.sin(t/16*6.283)*2) if t%16<11 else (q[3],[0,2,4,2,0][t%16-11],0)
grid('spirits',[(l,bird(PALS['eagle']) if n=='eagle' else beast(n)) for n,l in(('golem','Golem'),('turtle','Turtle'),('hippo','Hippo'),('fire','Fire elemental'),('lion','Lion'),('eagle','Eagle'),('wolf','Wolf'),('unicorn','Unicorn'))],4,252,186,3,16,100)
pq={k:_pic(Pn[k],panther2.PAL) for k in'Sit Stand W0 W1 W2 W3 Leap Lie'.split()}
po=[_pic(Pt['pom'+p],pets.PP) for p in'ABC']
grid('companions',[('Moogle (mage)',lambda t:(po[[0,1,2,1][t//2%4]],0,math.sin(t/16*6.283)*2)),('Falcon (Archer)',bird(pets.FP)),('Eaglet (Druid)',bird(pets.EP)),('Panther (Knight, new!)',lambda t:(pq['W%d'%(t%4)],0,0) if t%16<11 else (pq['Leap'],[0,2,4,2,0][t%16-11],-2))],4,262,196,3,16,100)
