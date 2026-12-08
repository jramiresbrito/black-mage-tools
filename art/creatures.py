# monsters and house pets in fine pixels, 56x48, facing right, feet at y=46
import math,json
import beasts
from beasts import K,ch,pal
from knightart import RAMP
from PIL import Image,ImageDraw
W,H,G=56,48,45.6
C,Sn=math.cos,math.sin
def star(k,x,y,r,c): k.poly([(x,y-r),(x+r*.3,y-r*.3),(x+r,y),(x+r*.3,y+r*.3),(x,y+r),(x-r*.3,y+r*.3),(x-r,y),(x-r*.3,y-r*.3)],c)
# ---- monsters
def slime(po):
    k=K(); s={'A':0,'B':1}[po]; y=G-11+s*2.4; w=12+s*2; cx=28
    ch(k,[(cx-w*.75,G-5,5.6),(cx,G-6.4,7.4),(cx+w*.75,G-5,5.6)],0,'b'); k.cap(cx,y,w,cx,y+1,w-.5,1,'b'); k.cap(cx,y-8+s,6,cx+1,y-15+s*3,1,0,'b')
    for x,r in((cx-w*.95,3),(cx+w*1.02,2.6)): k.ball(x,G-2.6,r,2,'b')
    for x,yy,r in((cx-6,y+6,2),(cx+9,y+7,1.6),(cx+5,y-6,1.2)): k.ell(x,yy,r,r,'m' if 0 else 'h'); k.ell(x-.4,yy-.4,r*.5,r*.5,'j')
    for q in(-1,1):
        x=cx+3+q*4.6; k.ell(x,y+1,2.5,3.3,'N'); k.ell(x-.8,y-.4,1,1.2,'W'); k.line([(x-q*-2.2,y-4.4),(x-q*1.6,y-3.4)],'a',1.1)
    k.poly([(cx-.4,y+5),(cx+6.4,y+5),(cx+5,y+8.4),(cx+1,y+8.4)],'N'); k.poly([(cx+1.4,y+7),(cx+4.8,y+7),(cx+4,y+8.4),(cx+2,y+8.4)],'P'); k.poly([(cx+.6,y+5),(cx+2,y+5),(cx+1.3,y+6.4)],'W'); k.poly([(cx+4,y+5),(cx+5.4,y+5),(cx+4.7,y+6.4)],'W')
    k.line([(cx-w*.62,y-1),(cx-w*.5,y-6),(cx-w*.2,y-9)],'W',1.5); k.ell(cx-w*.66,y+3,1,1,'W')
    return k.render(W,H)
def bat(po):
    k=K(); u={'A':-1,'B':1}[po]; cx,cy=28,25+u*-1
    for q in(-1,1):
        sh=(cx+q*4,cy-1); el=(cx+q*13,cy-(9 if u<0 else 1)); tip=(cx+q*25,cy-(6 if u<0 else -8)); fs=[(cx+q*21,cy+(5 if u<0 else 13)),(cx+q*14,cy+(8 if u<0 else 12)),(cx+q*8,cy+(8 if u<0 else 9))]
        m=lambda a,b,t=.45:((a[0]+b[0])/2-q*0,(a[1]+b[1])/2-3)
        pts=[sh,el,tip,m(tip,fs[0]),fs[0],m(fs[0],fs[1]),fs[1],m(fs[1],fs[2]),fs[2],(cx+q*3,cy+5)]
        k.poly(pts,'r'); k.poly([sh,el,fs[1],(cx+q*5,cy+6)],'q')
        for f in[tip]+fs[:2]: k.line([el,f],'t',1.2)
        k.line([sh,el],'t',2); k.poly([(el[0]-1,el[1]),(el[0]+1,el[1]),(el[0]+q*.6,el[1]-3)],'W')
    k.o2=k.o; k.o=[]
    wing=k.render(W,H) if 0 else None
    b=K(); b.cap(cx,cy+3,6.2,cx,cy+8,3.6,0,'b'); b.ball(cx,cy,7.4,3,'b')
    for q in(-1,1): b.cap(cx+q*4,cy-5,2.9,cx+q*7.4,cy-12.6,.5,2,'b'); b.poly([(cx+q*4.2,cy-6),(cx+q*6.6,cy-10.4),(cx+q*5.8,cy-5.4)],'P'); b.cap(cx+q*2,cy+10,1.2,cx+q*2.4,cy+13,.6,1,'f')
    for x in(-3,0,3): b.cap(cx+x,cy+4,2,cx+x*1.1,cy+8,.5,6,'m')
    for q in(-1,1): b.poly([(cx+1+q*1,cy-.6),(cx+1+q*5,cy-3),(cx+1+q*4.6,cy+.8),(cx+1+q*2,cy+1.2)],'Y'); b.poly([(cx+1+q*2.4,cy-1.2),(cx+1+q*3.6,cy-1.6),(cx+1+q*3,cy+.8)],'N')
    b.poly([(cx-2.4,cy+3),(cx+4.4,cy+3),(cx+1,cy+6.4)],'N'); [b.poly([(cx+x,cy+3),(cx+x+1.6,cy+3),(cx+x+.8,cy+6)],'W') for x in(-1.8,2.2)]
    body=b.render(W,H)
    # the wings behind: their shapes first, then an outline
    f=K(); f.o=k.o2; w=f.render(W,H)
    return [''.join(c if c!='.' else d for c,d in zip(r,s)) for r,s in zip(body,w)]
def legs(k,po,x,y,m,foot,r=3.4):
    for n,(dx,z) in enumerate(((3.6,-4),(-3.4,1))):
        p={'S':0,'A':1,'B':-1}[po]*(1 if n else -1); fx=x+dx+p*3.6; fy=G-2-(1.8 if p<0 else 0)
        k.cap(x+dx*.7,y,r,x+dx+p*1.6,(y+fy)/2,r-.4,z,m); k.cap(x+dx+p*1.6,(y+fy)/2,r-.5,fx,fy-1,r-1,z,m); k.cap(fx-.6,fy-.2,2.5,fx+3,fy+.2,2.2,z+1,foot)
def goblin(po):
    k=K(); d={'S':0,'A':.8,'B':0}[po]; cx=25; legs(k,po,cx,37,'d','m',3.2)
    k.cap(cx+5,30+d,2.8,cx+9,34+d,2.4,-3,'f'); k.cap(cx,29+d,6.2,cx+.6,36+d,6,0,'m'); k.cap(cx-5,38+d,3,cx+6,38+d,3,-1,'m')
    for x in(-5,-1,3): k.poly([(cx+x,39+d),(cx+x+4,39+d),(cx+x+2,43+d)],'h')
    k.line([(cx-6,35+d),(cx+6.6,35+d)],'q',2); k.ell(cx+3,35+d,1.6,1.6,'y')
    hx,hy=cx+2,17+d
    k.cap(hx-6,hy,3.8,hx-18,hy-6,.5,-1,'b'); k.poly([(hx-7,hy-.4),(hx-14,hy-4.4),(hx-7,hy+2)],'a'); k.cap(hx+7,hy-2,3,hx+16,hy-8,.5,-3,'b')
    k.ball(hx,hy,9.6,3,'b'); k.cap(hx-1,hy+4,7,hx+4,hy+5.4,5.4,4,'b')
    # his leather cap, with a bone through it
    k.cap(hx-4,hy-6.4,6.6,hx+4,hy-6.6,6,7,'m'); k.cap(hx-2,hy-11,4,hx-9,hy-14,1,7,'m'); k.line([(hx-9.6,hy-3),(hx,hy-1.8),(hx+10,hy-3.4)],'q',1.6)
    k.cap(hx+6,hy+1,2.9,hx+14.4,hy+4,1.2,14,'b'); k.line([(hx+12,hy+4.6),(hx+13,hy+4.8)],'a',.9)
    for x,w in((-1.8,1),(6,.8)): k.poly([(hx+x-2.6*w,hy-.6),(hx+x+2.4*w,hy+.2),(hx+x+2*w,hy+2.8),(hx+x-1.8*w,hy+2.6)],'Y'); k.poly([(hx+x+.2,hy),(hx+x+1.6,hy+.2),(hx+x+1.2,hy+2.6),(hx+x+.2,hy+2.4)],'R')
    k.line([(hx-5.4,hy-2),(hx+1,hy-.4)],'a',1.4); k.line([(hx+8.6,hy-1.6),(hx+4.6,hy-.2)],'a',1.2)
    k.poly([(hx-3.4,hy+6),(hx+8.4,hy+6.4),(hx+6,hy+9.4),(hx-.6,hy+9)],'N')
    for x in(-2,1.2,4.4): k.poly([(hx+x,hy+6),(hx+x+2,hy+6.2),(hx+x+1,hy+8)],'W')
    k.poly([(hx-1,hy+9),(hx+.8,hy+9),(hx-.2,hy+6.6)],'W'); k.poly([(hx+4.6,hy+9.2),(hx+6.4,hy+9),(hx+5.6,hy+6.6)],'W')
    # the arm and its jagged knife
    ax,ay=cx+13,(33 if po!='B' else 31)+d
    k.poly([(ax+1,ay-2.4),(ax+6,ay-11),(ax+8,ay-16),(ax+8.8,ay-9),(ax+7.4,ay-7.6),(ax+7.6,ay-4.6),(ax+4.4,ay-1)],'W'); k.line([(ax+2.4,ay-2),(ax+7.6,ay-13)],'g' if 0 else 'H',1)
    k.cap(cx-3,29+d,3.4,cx+5,36+d,2.7,9,'b'); k.cap(cx+5,36+d,2.6,ax,ay,2.4,10,'b'); k.ball(ax+.6,ay-.4,2.8,11,'b'); k.line([(ax-1.4,ay-3.4),(ax+4.6,ay-.2)],'y',1.6); k.cap(cx-3.4,28.4+d,3.6,cx-3,29+d,3.4,11,'m')
    return k.render(W,H)
def zombie(po):
    k=K(); d={'S':0,'A':.8,'B':0}[po]; cx=23; legs(k,po,cx,36,'d','b',3.3)
    k.cap(cx+3,25+d,3,cx+12,23+d,2.5,-4,'m'); k.cap(cx+12,23+d,2.4,cx+20,22+d,2.1,-3,'f'); k.ball(cx+22,22+d,2.4,-2,'f')
    k.cap(cx,26+d,6.6,cx,35+d,5.6,0,'m'); 
    for x,l in((-6,3),(-2,5),(2,3.4)): k.poly([(cx+x,37+d),(cx+x+4,37+d),(cx+x+1.6,37+l+d)],'h')
    # ribs where the shirt is torn
    k.poly([(cx+.6,27+d),(cx+6,28+d),(cx+5.4,34+d),(cx+1.4,33+d)],'N')
    for y in(28.6,30.6,32.4): k.line([(cx+1,y+d),(cx+5.4,y+.5+d)],'W',.9)
    hx,hy=cx+2,13+d; k.cap(cx,22+d,3.4,hx,hy+5,3.2,1,'b')
    k.ball(hx-.4,hy,9,4,'b'); k.cap(hx+1,hy+5,6.2,hx+4,hy+7,4.4,5,'b'); k.cap(hx-7.4,hy+1,1.8,hx-9,hy+1.6,1.5,8,'b')
    k.poly([(hx-1,hy-9.4),(hx+4.6,hy-9),(hx+5,hy-4.6),(hx+2,hy-5.4),(hx+.4,hy-3.8)],'P'); k.line([(hx,hy-7.4),(hx+2,hy-6.4),(hx+4,hy-7.6)],'R',1)
    for x,y in((-8,-4),(-6,-7.6),(-3,-9)): k.cap(hx+x,hy+y,2.4,hx+x-3,hy+y-2.6,.5,9,'q' if 0 else 'd')
    k.ell(hx+.4,hy+.4,2.9,3,'N'); k.ell(hx+.8,hy+.6,1.4,1.4,'Y'); k.ell(hx+6.4,hy+.2,2.1,2.6,'N'); k.ell(hx+6.8,hy+.4,1,1,'Y')
    k.poly([(hx+.2,hy+5),(hx+8,hy+5),(hx+7,hy+10),(hx+2,hy+10)],'N')
    for x in(1.4,4.6): k.poly([(hx+x,hy+5),(hx+x+1.8,hy+5),(hx+x+.9,hy+6.8)],'W')
    k.poly([(hx+3,hy+10),(hx+4.8,hy+10),(hx+3.8,hy+8.2)],'W'); k.line([(hx-6,hy+2),(hx-3,hy+5)],'a',1); [k.line([(hx-5.4+q,hy+2.2+q),(hx-4.2+q,hy+1.4+q)],'a',.9) for q in(0,1.6)]
    u=-1.6 if po=='A' else 0
    k.cap(cx-3,26+d,3.8,cx+7,28+d+u,3.2,9,'m'); k.poly([(cx+8,25+d+u),(cx+12,27+d+u),(cx+9,32+d+u)],'h'); k.cap(cx+8,28+d+u,2.8,cx+18,27+d+u,2.4,10,'b'); k.ball(cx+20,27.4+d+u,2.8,11,'b')
    for q in(-1.8,0,1.8): k.cap(cx+21,27.4+q+d+u,1.1,cx+25,28.2+q*1.5+d+u,.6,11,'b')
    k.line([(cx+12,28.4+d+u),(cx+15,28+d+u)],'R',1.2)
    return k.render(W,H)
# ---- pets: the cat, the fox, the dog
def eyes(k,hx,hy,shut,front,kind):
    for q in((-3.4,3.4) if front else (2.6,)):
        x=hx+q
        if shut: k.line([(x-1.8,hy),(x,hy+1),(x+1.8,hy)],'h' if kind=='cat' else 'N',1.1)
        elif kind=='cat': k.ell(x,hy,2.1,2.3,'Y'); k.ell(x,hy,.8,2,'N'); k.ell(x-.7,hy-.8,.6,.6,'W')
        else: k.ell(x,hy,1.6,2.1,'N'); k.ell(x-.5,hy-.8,.7,.7,'W')
def phead(k,hx,hy,kind,front,shut,z=10):
    "its head: from the front, or turned right"
    s=0 if front else 2.4; k.ball(hx,hy,7.4,z,'b')
    if kind=='dog':
        k.cap(hx-5.6,hy-4,3,hx-9,hy+4,2.6,z+(6 if front else 3),'f' if 0 else 'd')
        if front: k.cap(hx+5.6,hy-4,3,hx+9,hy+4,2.6,z+6,'d')
        else: k.cap(hx-1,hy-4.6,2.8,hx-3.6,hy+4,2.8,z+7,'d')
    else:
        big=1.25 if kind=='fox' else 1
        for q in((-4.4,4.4) if front else(-4.6,1.6)):
            o=q*.5 if front else -.6; k.cap(hx+q,hy-4.4,3*big,hx+q+o*1.1,hy-11*big,.5,z-1,'b'); k.poly([(hx+q-1.4,hy-6),(hx+q+o,hy-10*big),(hx+q+1.6,hy-6)],'P' if kind=='cat' else 'N')
    if kind!='cat': k.cap(hx+s*.8,hy+2.6,4.6,hx+s*2.2,hy+3.6,3.2,z+3,'m'); (k.ball(hx-5,hy+3,3,z+1,'m'),k.ball(hx+5,hy+3,3,z+1,'m')) if kind=='fox' and front else None
    else: k.ball(hx-1.8+s,hy+3.2,2.6,z+5.6,'m'); k.ball(hx+1.8+s,hy+3.2,2.6,z+5.6,'m')
    eyes(k,hx+(0 if front else 1),hy-.4,shut,front,kind)
    nx,ny=hx+s*(1 if kind=='cat' else 2.4),hy+(2 if kind=='cat' else 2.4)
    k.poly([(nx-1.5,ny-.6),(nx+1.5,ny-.6),(nx,ny+1.2)],'P' if kind=='cat' else 'N'); k.line([(nx-2,ny+3.2),(nx,ny+2.4),(nx+2,ny+3.2)],'N',.9)
    if kind=='cat':
        for q in(-1,1): k.line([(nx+q*3,ny+1.2),(nx+q*7,ny+.6)],'W',.7)
    if kind=='dog' and front: k.poly([(nx-1,ny+3),(nx+1.4,ny+3),(nx+.8,ny+5.4),(nx-.4,ny+5.4)],'P'); k.poly([(hx-1.4,hy-7),(hx+1.4,hy-7),(hx+.8,hy-2),(hx-.8,hy-2)],'j')
def ptail(k,x,y,kind,up,w=0):
    if kind=='cat': ch(k,[(x,y,1.9),(x-5,y-2-up*2,1.7),(x-7+w,y-8-up*3,1.5),(x-4+w*2,y-13-up*3,1.2)],-4,'b')
    elif kind=='fox': ch(k,[(x,y,2.4),(x-5,y-3,4.2),(x-8,y-9-up*2,3.8)],-4,'b'); ch(k,[(x-8,y-9-up*2,3.7),(x-9,y-16-up*2,.8)],-3,'m')
    else: ch(k,[(x,y,2.6),(x-3,y-5,2.6),(x-1+w,y-9,2.2),(x+3+w,y-9,1.4)],-4,'m' if 0 else 'b')
def pet(kind,po):
    k=K(); shut=po=='Z'; leg='m' if kind=='cat' else 'd' if kind=='fox' else 'm'
    if po in'SZ':
        ptail(k,20,G-5,kind,.4); k.cap(28,G-9,8.6,28,G-15,6,0,'b'); k.ball(21.4,G-6,5.8,-1,'b'); k.ball(34.6,G-6,5.8,-1,'b')
        k.cap(28,G-17,4,28,G-9,4.8,4,'m')
        for q in(-3,3): k.cap(28+q,G-12,2.6,28+q,G-3,2.2,6,'b'); k.cap(28+q,G-2,2.4,28+q+.3,G-1.8,2.4,7,leg)
        for q in(-8,8): k.cap(28+q,G-1.8,2.3,28+q*1.1,G-1.8,2.3,5,leg)
        if kind=='dog': k.line([(22.4,G-18),(28,G-16.4),(33.6,G-18)],'R',2.2); k.ell(28,G-15.2,1.5,1.5,'y')
        phead(k,28,G-25,kind,True,shut)
    elif po in'AB':
        y=G-13; ptail(k,14,y,kind,1,1 if po=='A' else -1)
        for x,f,z,m in((36,0,-5,'f'),(18,1,-5,'f'),(15.6,0,3,'b'),(33.6,1,3,'b')):
            p=(1 if (po=='A')==(f==0) else -1); fx=x+p*2.8; fy=G-1.8-(1.6 if p>0 else 0); k.cap(x,y+2,3.2,x+p,y+7,2.4,z,m); k.cap(x+p,y+7,2.3,fx,fy-1,1.9,z,m); k.cap(fx,fy,2,fx+1.4,fy,1.9,z+1,leg)
        ch(k,[(17,y,6),(26,y+.4,5.6),(34,y-1,6)],0,'b'); k.cap(22,y+3.6,3,31,y+3.6,3.4,1,'m'); k.cap(34,y-2,5,37,y-7,4.4,2,'b'); k.cap(37,y,3.6,37,y+2,3,4,'m')
        if kind=='dog': k.line([(33,y-5.6),(36.4,y-2.4),(40,y-2.4)],'R',2.2)
        phead(k,39,y-10,kind,False,shut)
    else:
        y=G-6.4; ch(k,[(17,y,6.2),(27,y-1,6.8),(33,y,5.6)],0,'b')
        if kind=='fox': ch(k,[(12,y+2,4),(18,y+3.8,4.4),(27,y+4.4,3.4)],8,'b'); ch(k,[(27,y+4.4,3.2),(32,y+4.4,1)],9,'m')
        else: ch(k,[(12,y+1,2.2),(15,y+4.6,2),(23,y+5.2,1.5)],8,'b')
        k.cap(34,y+4.4,2.2,41,y+4.6,2,6,leg); phead(k,36,y-2.4,kind,False,True)
        if kind=='dog': k.line([(29.6,y-.6),(31,y+3)],'R',2)
    return k.render(W,H)
def treant(po):
    k=K(); cx=28; s={'S':0,'Z':0,'A':1,'B':-1,'L':0}[po]; dy=3 if po=='L' else 0
    for n,q in enumerate((-1,1)): p=s*q; k.cap(cx+q*3.4,G-8,3,cx+q*4+p*2,G-3-(1.6 if p>0 else 0),2.6,1,'d'); k.cap(cx+q*4+p*2,G-2-(1.6 if p>0 else 0),2.6,cx+q*7+p*2,G-1.4-(1.6 if p>0 else 0),1.2,2,'d')
    k.cap(cx,G-19+dy,6.6,cx,G-9+dy*.4,6.2,0,'d')
    for q in(-1,1): ch(k,[(cx+q*5,G-13+dy,2.2),(cx+q*10,G-11+dy-s*q*2,1.8),(cx+q*12,G-15+dy-s*q*3,1.2)],2,'d'); k.ball(cx+q*12.6,G-16+dy-s*q*3,2.4,4,'g')
    for x,y,r in((-9,-25,5.6),(9,-25,5.6),(-4,-30,6.4),(5,-30.4,6.2),(0,-25,6.6),(0,-35,4)): k.ball(cx+x+s*.6,G+y+dy,r,4+(y+30)*.2,'g')
    for x,y in((-8,-27),(6,-32),(1,-28),(10,-25),(-3,-33)): k.ell(cx+x,G+y+dy,1.1,.9,'R')
    star(k,cx-6,G-31+dy,2.4,'P'); k.ell(cx-6,G-31+dy,.8,.8,'Y')
    ch(k,[(cx+2,G-38+dy,1.2),(cx+4,G-42+dy,.6)],9,'g'); k.cap(cx+4,G-42+dy,1.6,cx+8,G-43+dy,.4,10,'g')
    for q in(-3,3):
        if po in'ZL': k.line([(cx+q-1.6,G-15+dy),(cx+q,G-14+dy),(cx+q+1.6,G-15+dy)],'N',1.1)
        else: k.ell(cx+q,G-15.4+dy,1.7,2.2,'N'); k.ell(cx+q-.5,G-16.2+dy,.7,.7,'W')
    for q in(-5,5): k.ell(cx+q,G-12.4+dy,1.1,.7,'P')
    k.line([(cx-2,G-11.6+dy),(cx,G-10.6+dy),(cx+2,G-11.6+dy)],'N',1.1); k.line([(cx-4,G-7),(cx-3.4,G-5)],'q',.9)
    return k.render(W,H)
def choco(po):
    k=K(); s=1 if po=='A' else -1; cx=24; y=G-18
    for q,z,m in((s,-4,'f'),(-s,2,'g')): k.cap(cx+1,y+6,3,cx+q*3,y+11,1.8,z,m); k.cap(cx+q*3,y+11,1.6,cx+q*5,G-2-(2 if q>0 else 0),1.3,z,'g'); [k.cap(cx+q*5,G-1.6-(2 if q>0 else 0),1.2,cx+q*5+t,G-1.2-(2 if q>0 else 0),.8,z+1,'g') for t in(4,-2)]
    for n in range(3): ch(k,[(cx-8,y-1,3),(cx-15,y-5-n*2,2.6),(cx-19+n,y-9-n*3,.5)],-3+n,'b')
    k.cap(cx-4,y,9,cx+5,y+1,9,0,'b'); ch(k,[(cx+7,y-2,6),(cx+10,y-10,4.2),(cx+11,y-16,4)],2,'b'); k.ball(cx+12,y-19,6.2,6,'b')
    for n in range(3): k.cap(cx+9-n,y-23,1.8,cx+4-n*3,y-27+n*2,.5,7,'b')
    k.cap(cx+16,y-18,3.2,cx+23,y-16.4,1.2,9,'g'); k.line([(cx+23,y-16),(cx+17,y-16)],'x',.9); k.ell(cx+13.6,y-20.4,1.8,2.3,'N'); k.ell(cx+13,y-21.2,.8,.8,'W')
    for n in range(3): k.cap(cx,y-1+n,4-n*.4,cx-9+n,y+3+n*2.2-s,.6,8+n,'m')
    return k.render(W,H)
P=dict(
 slime=pal('#0e3c2a #16603c #22884e #36b066 #62d488 #b4ffc8','#8af0a8 #a8f8c0 #c8ffd8 #f0fff4','#0e3c2a #36b066 #b4ffc8','#0e3c2a #16603c #22884e #36b066','#06180e','#fff','#fff'),
 gold=pal('#6a3c08 #98600c #cc8c14 #f4b828 #ffdc60 #fff8c0','#ffe480 #fff0a8 #fff8d0 #ffffff','#6a3c08 #f4b828 #fff8c0','#6a3c08 #98600c #cc8c14 #f4b828','#2c1604','#fff','#fff'),
 bat=pal('#241436 #38224e #523470 #704c94 #9670ba #c4a4e0','#6a5088 #8a70a8 #b09ac8 #d8c8e8','#1e102c #3a2450 #5a3c78','#3a1c44 #5c2c62 #7c3c7e #4a2a66','#0c0614','#ffd840','#ff4040'),
 goblin=pal('#22441c #34662a #4c8a3a #6aae4c #92cc68 #c8eea0','#3c2416 #5c3a22 #7e5432 #a67648','#8a94a8 #d8a032 #ffe288','#2a2018 #40342a #5a4a3a #786650','#0c1408','#ffe860','#e02818'),
 zombie=pal('#34462e #4c6642 #688558 #88a472 #aac294 #d4e4c0','#34284a #4c3c68 #665488 #8672a8','#5a1a28 #8a2a3a #b84a52','#1e1a2a #302a40 #463e58 #605674','#0a100a','#f8f070','#c02030'),
 cat=pal('#0e0a14 #1c1626 #2c2438 #40364e #5c506c #8a7e9a','#b0a8b4 #d4ccd4 #f0eaf0 #ffffff','#4a4056 #6a5e78 #988aa6','#1c1626 #2c2438 #40364e #5c506c','#05030a','#ffd838','#fff'),
 fox=pal('#7a2c0c #a84414 #d0601e #ec7e30 #ffa252 #ffd09a','#c8b8ac #e4d8cc #f8f0e6 #ffffff','#5a3018 #8a4a24 #b86a34','#1a1010 #2c1a16 #42261e #5a362a','#2a0e04','#fff','#fff'),
 dog=pal('#6a3c14 #925a24 #ba7c38 #d89c52 #f0bc78 #ffe0b0','#cfc0a8 #e8dcc4 #f8f0de #ffffff','#a87818 #e8b840 #fff0a0','#4a2810 #64381a #824c26 #a26634','#241206','#fff','#d02c38'),
 treant=pal('#2a4420 #3c6430 #548a42 #76ae5a #a0cc80 #d0eeb0','#2a4420 #3c6430 #548a42 #76ae5a','#24662e #4aa84a #9ae070','#3c2614 #5c3e22 #805a34 #a87e4e','#140c06','#fff0a0','#d8ff9a'),
 choco=pal('#9a6408 #c88a10 #eab020 #ffd040 #ffe478 #fff8c8','#b87c0c #e0a41c #f8c838 #ffe470','#c8600c #f08c20 #ffb850','#9a6408 #c88a10 #eab020 #ffd040','#3a2004','#fff','#fff'))
for p in P.values():
    for k2,v in list(p.items()):
        if v=='#fff': p[k2]='#ffffff'
P['slime']['P']='#e05a78'; P['gold']['P']='#e05a78'; P['bat']['P']='#b85a8a'; P['treant']['P']='#ff9ac0'; P['cat']['P']='#f090b0'; P['dog']['P']='#f07890'; P['goblin']['H']='#8a94a8'; P['zombie']['P']='#d86878'
def frames():
    m=[[slime('A'),slime('B')],None,[bat('A'),bat('B')],[goblin('A'),goblin('B')],[zombie('A'),zombie('B')]]; m[1]=m[0]
    p=[[pet(n,q) for q in'SZABL'] for n in('cat','fox','dog')]+[[treant(q) for q in'SZABL']]
    return dict(mon=m,pet=p,choco=[choco('A'),choco('B')])
MON=['slime','gold','bat','goblin','zombie']; PET=['cat','fox','dog','treant']
def img(rows,pl):
    im=Image.new('RGBA',(len(rows[0]),len(rows)))
    for y,r in enumerate(rows):
        for x,c in enumerate(r):
            if c!='.': q=pl[c]; im.putpixel((x,y),tuple(int(q[i:i+2],16) for i in(1,3,5))+(255,))
    return im
if __name__=='__main__':
    F=frames(); json.dump(F,open('creatures.json','w')); z=4; im=Image.new('RGB',(W*z*7,H*z*5),'#38342f')
    def put(rows,pl,i,j): q=img(rows,pl).resize((W*z,H*z),Image.NEAREST); im.paste(q,(i*W*z,j*H*z),q)
    for j,n in enumerate(MON):
        for i in(0,1): put(F['mon'][j][i],P[n],i,j)
    for j,n in enumerate(PET):
        for i in range(5): put(F['pet'][j][i],P[n],2+i,j)
    for i in(0,1): put(F['choco'][i],P['choco'],2+i,4)
    im.save('shots/r.png')
