# the dungeon's floor, bricks and hearts as images. usage: p68_scene.py in.owl out.owl
import re,io,sys,base64
from PIL import Image,ImageDraw
t=open(sys.argv[1]).read()
def h32(*vs):
    h=0x811c9dc5
    for i,v in enumerate(vs):
        if i: h=h*0x01000193&0xffffffff
        for c in str(v): h=(h^ord(c))*0x01000193&0xffffffff
    h^=h>>16; h=h*0x85ebca6b&0xffffffff; h^=h>>13; h=h*0xc2b2ae35&0xffffffff; h^=h>>16
    return h/4294967296
rgb=lambda s:tuple(int(s[i:i+2],16) for i in (0,2,4)); mix=lambda a,b,k:tuple(int(x*(1-k)+y*k+.5) for x,y in zip(a,b))
def b64(im):
    b=io.BytesIO(); im.save(b,'WEBP',lossless=True,quality=100,method=4); return base64.b64encode(b.getvalue()).decode()
Z=3; CO,RO=16,8
def floor_(f1,f2,moss=False):
    im=Image.new('RGBA',(CO*32*Z,RO*32*Z)); d=ImageDraw.Draw(im)
    for c in range(CO):
        for r in range(RO):
            n=h32(c,r+40); x,y=c*32*Z,r*32*Z; col=mix(f1,f2,n)
            d.rectangle([x+Z,y+Z,x+32*Z-1,y+32*Z-1],fill=col+(255,)); d.rectangle([x+Z,y+Z,x+32*Z-1,y+2*Z-1],fill=mix(col,(255,)*3,.1)+(255,))
            if moss and n>.82:
                cx,cy=x+32*Z*h32(c,3),y+32*Z*h32(r,4); d.ellipse([cx-5*Z,cy-5*Z,cx+5*Z,cy+5*Z],fill=mix(col,rgb('6a9a4a'),.55)+(255,))
            elif n<.07: d.line([x+5*Z,y+26*Z,x+25*Z,y+6*Z],fill=mix(col,(0,0,0),.4)+(255,),width=Z)
    return b64(im)
DG=[(m[1],m[2],m[3]) for m in re.finditer(r'\{id: "(\w+)"[^\n]*?f1: #(\w{6}), f2: #(\w{6})',t)]
A={'fl_'+i:floor_(rgb(a),rgb(b),i=='ruins') for i,a,b in DG}; A['fl_boss']=floor_(rgb('3a2a30'),rgb('4a3438'))
BW,BH=480,96
im=Image.new('RGBA',(BW*Z,BH*Z)); d=ImageDraw.Draw(im)
for r in range(BH//8):
    y=r*8*Z
    d.rectangle([0,y,BW*Z-1,y+Z-1],fill=(255,255,255,31)); d.rectangle([0,y+7*Z,BW*Z-1,y+8*Z-1],fill=(0,0,0,115))
    for i in range(BW//20+1):
        x=(i*20-(r%2)*10)*Z
        if x>=0: d.rectangle([x,y,x+Z-1,y+7*Z-1],fill=(0,0,0,115))
A['brickArt']=b64(im)
hr=re.findall(r'"([^"]*)"',re.search(r'(?ms)^  let heart = \[(.*?)^  \]',t)[1])
for n,H,hh in (('heartFull','ffd0dc','ff4a6a'),('heartHalf','ffd0dc','8a3a58'),('heartNone','6a5060','3a2a34')):
    im=Image.new('RGBA',(7,6))
    for y,r in enumerate(hr):
        for x,c in enumerate(r):
            if c!='.': im.putpixel((x,y),rgb({'k':'2a0a10','H':H,'h':hh}[c])+(255,))
    A[n]=b64(im.resize((7*8,6*8),0))
print({k:len(v) for k,v in A.items()},'total',sum(map(len,A.values())))
i=t.index('\n  asset '); t=t[:i]+''.join('\n  asset %s = base64"%s"'%(k,v) for k,v in A.items())+t[i:]
def cut(a,b,new):
    global t
    i=t.index(a); assert t.count(a)==1,a; j=t.index(b,i); t=t[:i]+new+t[j:]
cut('        for i in range((ceil(W / tsz) + 2) * ceil(floorH / tsz)) {','        rect(camX, fy, W, 10, fill: linear(0, fy','''        for k in range(ceil(W / 512) + 1) {
          for j in range(ceil(floorH / 256)) {
            image(flArt, (camF + k) * 512, fy + j * 256, 512, 256)
          }
        }
        }
        if camX + W > chamX {
          clip(chamX, fy, W * 2, ceil(floorH / 32) * 32) {
            rect(chamX, fy, W * 2, ceil(floorH / 32) * 32, fill: #0c0a10)
            for k in range(ceil(W / 512) + 1) {
              for j in range(ceil(floorH / 256)) {
                image(fl_boss, (camF + k) * 512, fy + j * 256, 512, 256)
              }
            }
          }
        }
''')
cut('        for r in range(floor((topW - 4) / 8)) {\n          let by0','        rect(camX, 0, W, topW, fill: linear(0, 0, 0, topW','''        clip(camX, 4, W, floor((topW - 4) / 8) * 8) {
          for k in range(ceil(W / 480) + 1) {
            for j in range(ceil(topW / 96)) {
              image(brickArt, (floor(camX / 480) + k) * 480, 4 + j * 96, 480, 96)
            }
          }
        }
''')
a=re.search(r'        sprite\(heart, fx \+ 2 \+ i \* heartStep, 8, 1\.5, palette: .*\n',t); t=t.replace(a[0],'        image(i + 0.5 < av.hp ? heartFull : i < av.hp ? heartHalf : heartNone, fx + 2 + i * heartStep, 8, 10.5, 9)\n')
a='\n  let camB = floor(camX / 20)'; assert t.count(a)==1
t=t.replace(a,a+'\n  let camF = floor(camX / 512)\n  let chamX = ceil(bossGateX / 32) * 32\n  let flArt = get({'+', '.join('%s: fl_%s'%(x[0],x[0]) for x in DG)+'}, dg.id, fl_'+DG[0][0]+')')
open(sys.argv[2],'w').write(t); print(len(t.encode()),'bytes')
