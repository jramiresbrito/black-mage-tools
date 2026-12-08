# the HD panther: shaded volumes turned into fine sprites (facing right, ground at y=53)
import math
from PIL import Image, ImageDraw
W,H,SS=84,56,3
L=(-0.38,-0.75,0.54)
def norm(v):
    n=math.sqrt(sum(a*a for a in v)); return tuple(a/n for a in v)
L=norm(L)
def ik(a,b,l1,l2,bend):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=min(math.hypot(dx,dy),l1+l2-.01)
    k=(l1*l1-l2*l2+d*d)/(2*d); h=math.sqrt(max(0,l1*l1-k*k)); dd=math.hypot(dx,dy)
    return (a[0]+dx/dd*k-dy/dd*h*bend,a[1]+dy/dd*k+dx/dd*h*bend)
class P:
    def __init__(s): s.c=[]; s.lines=[]; s.polys=[]; s.dots=[]
    def cap(s,a,ra,b,rb,z=0,m='b'): s.c.append((a[0],a[1],ra,b[0],b[1],rb,z,m))
    def chain(s,pts,z=0,m='b'):
        for (x0,y0,r0),(x1,y1,r1) in zip(pts,pts[1:]): s.cap((x0,y0),r0,(x1,y1),r1,z,m)
    def fore(s,sh,paw,z,m):
        el=ik(sh,(paw[0]-1,paw[1]-4),9.2,9.4,1)
        wr=(paw[0]-1.2,paw[1]-3.4)
        s.cap(sh,5 if z>=0 else 4.4,el,3.5,z,m); s.cap(el,3.3,wr,2.2,z,m)
        s.cap(wr,2.3,(paw[0]+1.6,paw[1]-.4),2.6,z,m)
        if z>=0:
            mx,my=(el[0]+wr[0])/2,(el[1]+wr[1])/2
            s.cap((el[0]*.75+mx*.25+.3,el[1]*.75+my*.25),3.3,(wr[0],wr[1]-.6),2.7,z+.8,'a')
            s.polys.append(([(el[0]-2.4,el[1]+2),(el[0]-6.2,el[1]-3),(el[0]-1.2,el[1]-1.4)],'2'))
            s.lines.append([(el[0]+1.6,el[1]+1.6),(mx-.6,my),(wr[0]+1.4,wr[1]-2)])
        s.claw(paw)
    def hind(s,hp,paw,z,m):
        wr=(paw[0]-2.6,paw[1]-2.4); hk=(paw[0]-4.6,paw[1]-9)
        kn=ik(hp,hk,11,9.5,-1)
        s.cap(hp,8 if z>=0 else 6.6,kn,4.6,z,m); s.cap(kn,4.2,hk,2.5,z,m); s.cap(hk,2.4,wr,2.1,z,m)
        s.cap(wr,2.2,(paw[0]+1,paw[1]-.4),2.5,z,m); s.claw(paw)
    def claw(s,p):
        for k in (0,1.5,3): s.dots.append((p[0]+k+1,p[1]+1.6,'r'))
    def tail(s,pts):
        s.chain(pts,-3)
        (x0,y0,_),(x1,y1,_)=pts[-2:]; d=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/d,(y1-y0)/d
        f=lambda a,b:(x1+ux*a-uy*b,y1+uy*a+ux*b)
        s.polys.append(([f(-1,-1),f(2,-3),f(8,-1.2),f(10,1),f(5,2.6),f(0,1.6)],'2'))
        s.polys.append(([f(1,-1.4),f(7,-.6),f(9,.8),f(3,.4)],'3'))
    def head(s,h,tilt=0):
        c,n=math.cos(tilt),math.sin(tilt)
        q=lambda x,y:(h[0]+x*c-y*n,h[1]+x*n+y*c)
        s.cap(q(-6.5,-1),5.2,q(0,0),6.2,4); s.cap(q(3,1.8),4.2,q(7.2,3),3.1,5)      # skull, muzzle
        s.cap(q(2,5),2.6,q(6,5.4),1.8,4.4)                                         # jaw
        s.cap(q(1,-3),3,q(4.5,-.6),2.4,5.4)                                        # brow
        s.cap(q(-4.2,-5),2.6,q(-5.4,-8.4),1.3,5); s.cap(q(0,-6),2.1,q(-.4,-8.6),1.1,2,'f')
        # the mask: a plate over brow and crest, sweeping back into two horns of silver
        s.cap(q(3.6,-3),2.5,q(-3,-6),3.2,7,'a'); s.cap(q(-3,-6),3.2,q(-10,-4),2.4,6.6,'a')
        s.cap(q(-4,0),2.6,q(-8.4,4),2.2,6,'a')
        s.polys.append(([q(-9,-6.4),q(-16,-5),q(-10.5,-2)],'2')); s.polys.append(([q(-8.4,2),q(-13.5,5.4),q(-7,6)],'1'))
        s.lines+=[[q(5,-2.6),q(1,-5.4),q(-4,-7.4),q(-9,-5.6)],[q(2,-3),q(-2,-3.6),q(-5,-2.2),q(-4,.2),q(-6.6,1),q(-8,4)],[q(-6,-5),q(-8,-3.4)]]
        s.polys.append(([q(2,-.9),q(6,.7),q(3,1.1)],'y')); s.dots.append((*q(4.4,.3),'w'))
        s.polys.append(([q(9,1),q(10.4,2),q(9.6,3.2),q(8.4,2)],'n'))
        s.lines.append(('0',[q(9.6,4.4),q(6,4.9),q(3.6,4.2)])); s.polys.append(([q(7.2,4.8),q(8.2,4.8),q(7.6,6.8)],'4'))
    def plate(s,c,r,k=1):
        x,y=c
        s.cap((x-1.5,y-2),r,(x+1.2,y+1.4),r*.75,8,'a')
        s.polys.append(([(x-r*.9,y-r*.9),(x-r*2,y-r*.75),(x-r*1.1,y+r*.1)],'2'))
        s.lines+=[[(x-r*.9,y+r*.6),(x-r*.2,y-r*.9),(x+r*.7,y-r*.5),(x+r*.5,y+r*.4),(x-r*.1,y+r*.1)],[(x-r*.4,y+r*1.1),(x+r*.9,y+r*.8)]]
    def render(s):
        out=[['.']*W for _ in range(H)]
        sub={}
        for j in range(H*SS):
            for i in range(W*SS):
                x,y=(i+.5)/SS,(j+.5)/SS; hs=[]
                for (x0,y0,r0,x1,y1,r1,z,m) in s.c:
                    if x<min(x0-r0,x1-r1) or x>max(x0+r0,x1+r1) or y<min(y0-r0,y1-r1) or y>max(y0+r0,y1+r1): continue
                    dx,dy=x1-x0,y1-y0; t=max(0,min(1,((x-x0)*dx+(y-y0)*dy)/(dx*dx+dy*dy+1e-9)))
                    r=r0+(r1-r0)*t; ex,ey=x-x0-dx*t,y-y0-dy*t; d2=ex*ex+ey*ey
                    if d2<r*r:
                        h=math.sqrt(r*r-d2); hs.append((z+h,ex/r,ey/r,h/r,m))
                if not hs: continue
                top=max(hs); m=top[4]; nx=ny=nz=0
                for (h,a,b,c,mm) in hs:
                    if (mm=='a')!=(m=='a'): continue
                    w=math.exp((h-top[0])*1.5); nx+=a*w; ny+=b*w; nz+=c*w
                n=norm((nx,ny,nz+1e-6)); df=max(0,sum(a*b for a,b in zip(n,L)))
                hv=norm((L[0],L[1],L[2]+1)); sp=max(0,sum(a*b for a,b in zip(n,hv)))
                rim=max(0,-n[1])*max(0,1-n[2])
                sub.setdefault((i//SS,j//SS),[]).append((m,df,sp,rim))
        for (i,j),v in sub.items():
            if len(v)*2<SS*SS: continue
            ms=[q[0] for q in v]; m=max(ms,key=ms.count); k=len(v)
            df,sp,rim=(sum(q[c] for q in v)/k for c in (1,2,3))
            if m=='a': t=.15+.75*df+.6*sp**14; out[j][i]='ABCD'[min(3,int(t*3.6))]
            else:
                t=.04+.62*df+.5*sp**10+.35*rim
                if m=='f': t*=.45
                out[j][i]='abcdefgh'[max(0,min(7,int(t*7.2)))]
        im=Image.new('L',(W*4,H*4),0); d=ImageDraw.Draw(im); keys='?01234ynwr'
        def stamp(fn):
            im.paste(0,(0,0,W*4,H*4)); fn(); g=im.resize((W,H),Image.BOX)
            return [(x,y) for y in range(H) for x in range(W) if g.getpixel((x,y))>115]
        for pts,ch in s.polys:
            for x,y in stamp(lambda:d.polygon([(a*4,b*4) for a,b in pts],fill=255)): out[y][x]=ch
        for ln in s.lines:
            ch,pts=ln if isinstance(ln,tuple) else ('3',ln)
            for x,y in stamp(lambda:d.line([(a*4,b*4) for a,b in pts],fill=255,width=4,joint='curve')):
                if out[y][x]!='.': out[y][x]=ch
        for x,y,ch in s.dots:
            x,y=int(x),int(y)
            if 0<=x<W and 0<=y<H and out[y][x]!='.': out[y][x]=ch
        base=[r[:] for r in out]
        for y in range(H):
            for x in range(W):
                if base[y][x]=='.' and any(0<=x+a<W and 0<=y+b<H and base[y+b][x+a]!='.' for a,b in((1,0),(-1,0),(0,1),(0,-1))): out[y][x]='o'
        return [''.join(r) for r in out]
def stand(ph=None,bob=0):
    p=P(); b=bob
    off=lambda f:(0,0) if ph is None else (6*math.cos(2*math.pi*(ph+f)),-max(0,math.sin(2*math.pi*(ph+f)))*4)
    G=51.5
    def pw(x,f): o=off(f); return (x+o[0],G+o[1])
    p.tail([(19,25+b,3),(14,30+b,2.2),(11,37,1.8),(10.5,42,1.6),(8.5,44,1.4)] if ph is None or ph<.5 else [(19,25+b,3),(14,31+b,2.2),(12,37,1.8),(11,41,1.6),(9.5,43,1.4)])
    p.fore((51,30+b),pw(56,.5),-6,'f'); p.hind((26,27+b),pw(33,.0),-6,'f')
    p.chain([(26,25+b,8.2),(37,26+b,7),(49,26+b,9)]); p.cap((30,29+b),5.2,(44,30+b),6.2,-1)
    p.cap((45,20+b),4,(50,20+b),5,2)
    p.hind((25,27+b),pw(23,.5),2,'b'); p.fore((50,30+b),pw(48,.0),3,'b')
    p.cap((49,25+b),6.5,(50,31+b),5.4,3); p.chain([(51,23+b,7.4),(58,17+b,6.2)],2)
    p.head((65,15+b)); p.plate((48.5,21+b),4.6); p.plate((24,20+b),3.4)
    p.lines+=[[(56,27+b),(57.5,23+b),(60,23+b)],[(57,28+b),(59.5,25+b)],[(55,30+b),(57,29+b)]]
    return p.render()
def sit():
    p=P()
    p.tail([(22,47,3),(15,50,2.3),(9,49,1.9),(6,45,1.6),(6,40,1.4)])
    p.cap((31,41),9.5,(43,30),9,0); p.cap((36,40),7,(46,33),7.5,0)
    p.fore((50,33),(54,51.5),-5,'f')
    p.cap((29,43),8.8,(36,46),6.2,3); p.cap((36,46),4.4,(31,50),2.8,2); p.cap((31,50.5),2.5,(41,51),2.7,3); p.claw((39,51.2))
    p.cap((45,28),8,(48,34),6.4,2); p.fore((48,33),(47,51.5),4,'b')
    p.chain([(47,25,8),(51,17,6.4)],2); p.head((57,14)); p.plate((43.5,24),4.8); p.plate((27,36),3.6)
    p.lines+=[[(52,28),(54,25),(55.4,28)],[(53.4,29),(53.6,33)],[(51.6,31),(55,31)]]
    return p.render()
def leap():
    p=P()
    p.tail([(19,28,3),(15,24,2.2),(12,19,1.8),(11,15,1.5),(11,14,1.3)])
    p.chain([(57,27,4.4),(65,31,3.2),(72,33,2.4),(75,34,2.5)],-5,'f'); p.chain([(23,32,6.4),(19,41,3.6),(11,44,2.4),(8,47,2.3)],-5,'f')
    p.chain([(25,28,8.2),(38,25,7),(51,24,9)]); p.cap((31,30),4.6,(46,28),6,-1)
    p.chain([(24,29,7.8),(24,39,4.6),(16,43,2.6),(12,48,2.4),(13,49,2.4)],2)
    p.cap((51,24),6.6,(54,29),5.4,3); p.chain([(53,28,5),(61,34,3.5),(69,37,2.5),(72.5,38,2.7)],3); p.cap((62,34.5),3.3,(68,36.6),2.8,4,'a')
    p.lines.append([(62,33),(65,35),(69,36)]); p.claw((71,38)); p.claw((11,49))
    p.chain([(53,21,7.2),(60,17,6.2)],2); p.head((67,15),.12); p.plate((49,19),4.6); p.plate((23,22),3.4)
    return p.render()
def lie():
    p=P()
    p.tail([(18,45,3),(12,49,2.3),(7,50,1.9),(4,47,1.6),(4,44,1.4)])
    p.chain([(25,43,8.6),(37,44,7),(49,42,8.6)]); p.cap((28,47),5,(46,48),5,0)
    p.cap((52,49),3,(64,51),2.5,-4,'f'); p.cap((27,44),8,(33,48),5.6,3); p.cap((32,50.6),2.4,(39,51.2),2.5,4); p.claw((37,51.4))
    p.cap((49,42),6.4,(50,47),5.2,3); p.cap((50,49.4),3.2,(61,51),2.6,4); p.cap((53,49.6),3.2,(58,50.6),2.7,5,'a'); p.claw((60,51.4))
    p.chain([(51,38,7),(57,33,6)],2); p.head((63,33),.1); p.plate((47,37),4.6); p.plate((23,37),3.4)
    return p.render()
PAL=dict(o='#030308',a='#0a0a11',b='#12121c',c='#1c1c29',d='#2a2a3a',e='#3c3d50',f='#565870',g='#777a92',h='#a6aabf',A='#14141c',B='#2c2e3a',C='#50545f',D='#8b909c',y='#ffd23a',n='#4a3038',w='#fffbe0',r='#d83a30')
PAL.update({'0':'#020206','1':'#3a3e4a','2':'#6a707e','3':'#b4bac8','4':'#f4f4f8'})
def frames():
    return dict(Sit=sit(),Stand=stand(),W0=stand(0,0),W1=stand(.25,.6),W2=stand(.5,0),W3=stand(.75,.6),Leap=leap(),Lie=lie())
if __name__=='__main__':
    import json; F=frames(); json.dump(F,open('panther2.json','w'))
    z=6; im=Image.new('RGB',(W*z*3,H*z*3),'#38342f'); d=ImageDraw.Draw(im)
    for n,k in enumerate(F):
        for y,r in enumerate(F[k]):
            for x,c in enumerate(r):
                if c!='.': X,Y=x*z+n%3*W*z,y*z+n//3*H*z; d.rectangle([X,Y,X+z-1,Y+z-1],fill=PAL[c])
    im.save('shots/r.png')
