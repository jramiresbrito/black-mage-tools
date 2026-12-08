# the bosses in fine pixels, 112x104, over their middle (56,52): S waits, X strikes
import math,json,sys
import beasts
from beasts import K,ch,pal
from creatures import img,star
from PIL import Image
W,H=112,104; CX,CY=56,52
C,Sn=math.cos,math.sin
def rad(a): return math.radians(a)
def spike(k,x,y,r,dx,dy,z,m): k.cap(x,y,r,x+dx,y+dy,.5,z,m)
def face(k,x,y,s,X,eye='Y',brow='a'):
    for q in(-1,1):
        k.poly([(x+q*3*s,y+1*s),(x+q*14*s,y-6*s),(x+q*13*s,y+3*s),(x+q*6*s,y+4.6*s)],'N'); k.poly([(x+q*5*s,y+1*s),(x+q*12*s,y-3.4*s),(x+q*11*s,y+2*s),(x+q*6.6*s,y+3*s)],'R' if X else eye)
        k.ell(x+q*8.4*s,y+.4*s,1.5*s,1.8*s,'N'); k.ell(x+q*8*s-.6*s,y-.6*s,.8*s,.8*s,'W')
def maw(k,x,y,w,h,n,X):
    k.poly([(x-w,y-h*.3),(x-w*.5,y+h*.1),(x,y+h*.2),(x+w*.5,y+h*.1),(x+w,y-h*.3),(x+w*.75,y+h*.7),(x+w*.3,y+h),(x-w*.3,y+h),(x-w*.75,y+h*.7)],'N')
    if X: k.ell(x,y+h*.72,w*.42,h*.24,'P')
    for i in range(n):
        t=-1+2*(i+.5)/n; tx=x+t*w*.84; ty=y+h*(.16-.42*t*t); k.poly([(tx-w*.8/n,ty),(tx+w*.8/n,ty),(tx,ty+h*.36)],'W')
    for i in range(n-1):
        t=-1+2*(i+1)/n; tx=x+t*w*.6; ty=y+h*(1-.3*t*t); k.poly([(tx-w*.5/n,ty),(tx+w*.5/n,ty),(tx,ty-h*.28)],'W')
def bomb(kind,po):
    k=K(); X=po=='X'; x,y,r=CX,CY+2,33
    k.ball(x,y,r,0,'b'); k.cap(x,y-30,8,x,y-35,7,6,'d'); k.line([(x-7,y-31),(x+7,y-31)],'q',1.4)
    for q in(-1,1): k.cap(x+q*13,y+29,6,x+q*17,y+33,6,3,'d')
    s=3 if X else 0
    if kind=='ice':
        for a,l,w in((-150,17,6),(-125,20,7),(-90,16,7),(-55,20,7),(-30,17,6),(-172,12,5),(-8,12,5)): spike(k,x+C(rad(a))*30,y+Sn(rad(a))*30,w,C(rad(a))*(l+s),Sn(rad(a))*(l+s),8,'g')
        for q in(-1,1):
            for n in range(3): spike(k,x+q*(11+n*4),y+24-n*3,2.4,0,9-n,30,'m')
        for a,b in(((-20,-20),(-12,-12)),((22,-16),(15,-9)),((-27,6),(-19,8)),((24,12),(17,12))): k.line([(x+a[0],y+a[1]),(x+b[0],y+b[1])],'j',1.4); k.line([(x+a[0]+3,y+a[1]+4),(x+b[0],y+b[1])],'j',1)
    elif kind=='storm':
        ch(k,[(x,y-38,5),(x-3,y-43,4),(x+3,y-48-s*.3,.8)],9,'g')
        for q in(-1,1): ch(k,[(x+q*25,y-19,8),(x+q*37,y-29,5.4),(x+q*37,y-43-s,.8)],4,'d')
        for q in(-1,1):
            k.line([(x+q*22,y-22),(x+q*16,y-17),(x+q*21,y-14),(x+q*14,y-8)],'R',2); k.line([(x+q*30,y+6),(x+q*23,y+10),(x+q*28,y+14),(x+q*19,y+20)],'R',2)
            k.poly([(x+q*38,y-8),(x+q*46,y-14),(x+q*43,y-7),(x+q*51,y-8),(x+q*39,y+2),(x+q*42,y-4)],'R')
        for n in range(5): k.ell(x-18+n*9,y+27-abs(n-2)*-1.6,1.6,1.6,'j')
    elif kind=='magma':
        for a,l,w in((-140,10,9),(-112,12,9),(-68,12,9),(-40,10,9),(-165,8,8),(-15,8,8)): k.cap(x+C(rad(a))*27,y+Sn(rad(a))*27,w,x+C(rad(a))*(29+l*.4),y+Sn(rad(a))*(29+l*.4),w-3,5,'d')
        for q in(-1,1): k.cap(x+q*26,y+16,9,x+q*20,y+25,8,6,'d')
        for n,(dx,h) in enumerate(((-6,9),(0,15),(6,9))): ch(k,[(x+dx,y-36,5),(x+dx*1.4-2,y-40-h*.4,3.4),(x+dx*1.2+1,y-38-h-s*.5,.6)],9,'g')
        for p in([(-18,-22),(-14,-15),(-20,-10)],[(16,-24),(19,-16),(14,-12)],[(-30,0),(-23,4),(-26,11),(-18,16)],[(30,-2),(24,5),(27,10),(20,17)],[(-4,28),(0,24),(5,30)],[(-2,-26),(2,-20),(-1,-16)]): k.line([(x+a,y+b) for a,b in p],'R',2.2); k.line([(x+a,y+b) for a,b in p],'Y',1)
    else:
        for q in(-1,1):
            for n in range(4): k.cap(x+q*28,y-8+n*4,4,x+q*(47+s-n*2.4),y-19+n*11,.8,-2+n*.4,'m')
        for n in range(5): k.cap(x-12+n*6,y-30+abs(n-2)*1.6,4,x-19+n*9.6,y-47+abs(n-2)*4-s*.6,.8,3,'m')
        for a,rr in((-22,3.4),(-28,2.2),(20,2.8),(27,2)): k.ell(x+a,y-12+abs(a)*.5,rr,rr,'f' if 0 else 'e'); k.ell(x+a-.6,y-13+abs(a)*.5,rr*.45,rr*.45,'W')
        for q in(-1,1): k.line([(x+q*18+C(t*.55)*(7-t*.42),y+18+Sn(t*.55)*(7-t*.42)) for t in range(14)],'R',1.6)
        k.line([(x-26,y+22),(x-14,y+27),(x,y+25),(x+14,y+28),(x+25,y+22)],'j',1.5)
    k.line([(x-17,y-11),(x-5,y-4)],'a',3); k.line([(x+17,y-11),(x+5,y-4)],'a',3)
    face(k,x,y-1,1.22,X); maw(k,x,y+(11 if X else 13),17 if X else 15,15 if X else 8,5,X)
    k.line([(x-27,y-11),(x-24,y-18),(x-18,y-24)],'W',2); k.ell(x-29,y-5,1.3,1.8,'W')
    return k.render(W,H)
def golem(po):
    k=K(); X=po=='X'; x,y=CX,CY
    for q in(-1,1):
        k.cap(x+q*11,y+22,9,x+q*13,y+36,8,0,'b'); k.cap(x+q*13,y+43,7.4,x+q*19,y+43.6,6.4,3,'d'); k.ball(x+q*13,y+30,5.4,9,'m')
        k.cap(x+q*21,y-30,5,x+q*23,y-43,4.4,-4,'d'); k.cap(x+q*23,y-43,5.6,x+q*23,y-44,5.6,-2,'m')
        if X: ch(k,[(x+q*32,y-14,8),(x+q*43,y-18,7),(x+q*44,y-28,7)],4,'b'); k.ball(x+q*44,y-35,10,7,'d')
        else: ch(k,[(x+q*33,y-10,8),(x+q*42,y+2,7),(x+q*42,y+12,7.4)],4,'b'); k.ball(x+q*42,y+20,10.4,7,'d'); k.ball(x+q*42,y+3,4.6,12,'m')
        k.ball(x+q*29,y-19,13,8,'b')
        for n in range(3): k.ell(x+q*(22+n*6),y-27+n*2.4+(n==2)*3,1.4,1.4,'f' if 0 else 'q')
        fy=y-35 if X else y+20; fxx=x+q*(44 if X else 42)
        for n in range(3): k.line([(fxx-5+n*5,fy+3),(fxx-5+n*5,fy+9)],'q',1.4)
    ch(k,[(x-16,y-13,14),(x,y-12,17),(x+16,y-13,14)],3,'b'); k.cap(x,y-2,20,x,y+12,17,2,'b'); k.cap(x-13,y+22,6,x+13,y+22,6,4,'d')
    # the cog on its chest, and the fire in it
    for n in range(10): a=rad(n*36+(12 if X else 0)); k.cap(x+C(a)*11,y+2+Sn(a)*11,2.8,x+C(a)*15,y+2+Sn(a)*15,2.4,22,'m')
    k.ball(x,y+2,11.6,16,'m'); k.ell(x,y+2,8,8,'N'); k.ell(x,y+2,6.4,6.4,'R'); k.ell(x,y+2,4,4,'Y'); k.ell(x,y+2,1.8,1.8,'W')
    for a in(0,90,45,135): k.line([(x-C(rad(a))*8,y+2-Sn(rad(a))*8),(x+C(rad(a))*8,y+2+Sn(rad(a))*8)],'q',1.3)
    k.cap(x-5,y-34,9.6,x+5,y-34,9.6,10,'b'); k.cap(x-7,y-26,5.4,x+7,y-26,5.4,12,'d'); k.cap(x,y-43,3,x,y-47,1.4,9,'m'); k.ball(x,y-49,2.6,9,'m')
    k.poly([(x-12,y-37),(x+12,y-37),(x+10,y-30),(x-10,y-30)],'N')
    for q in(-1,1): k.poly([(x+q*2,y-33),(x+q*9.4,y-36),(x+q*9,y-31.4),(x+q*3.4,y-31)],'R' if X else 'P'); k.ell(x+q*6,y-33.4,1.2,1.2,'W')
    for n in range(5): k.line([(x-6+n*3,y-27),(x-6+n*3,y-23.4)],'N',1.2)
    for p in([(-17,-18),(-12,-20)],[(-17,14),(-12,18)],[(17,14),(12,18)],[(12,-20),(17,-18)]): k.line([(x+a,y+b) for a,b in p],'a',1.3)
    for q in(-1,1): k.ell(x+q*15,y+9,1.6,1.6,'q'); k.ell(x+q*17,y-6,1.6,1.6,'q')
    return k.render(W,H)
def wyrm(po):
    k=K(); X=po=='X'
    def wing(q,bx,by,z,sc):
        tips=[(bx+q*30*sc,by-34*sc),(bx+q*38*sc,by-14*sc),(bx+q*34*sc,by+6*sc),(bx+q*22*sc,by+14*sc)]; el=(bx+q*16*sc,by-26*sc)
        m=lambda a,b:((a[0]+b[0])/2-q*4*sc,(a[1]+b[1])/2)
        pts=[(bx,by),el,tips[0]]
        for a,b in zip(tips,tips[1:]): pts+=[m(a,b),b]
        k.poly(pts+[(bx,by+10)],'r' if z else 'q')
        for t in tips: k.line([el,t],'t',1.6)
        k.line([(bx,by),el],'t',3); k.line([el,tips[0]],'t',2.2); k.poly([(el[0]-1.6,el[1]),(el[0]+1.6,el[1]),(el[0],el[1]-6)],'W')
    wing(1,66,40,1,1.02); wing(-1,60,38,0,.9); back=k.o; k2=K(); k2.o=back; wings=k2.render(W,H)
    k=K()
    body=[(100,98,1),(92,94,3),(80,95,5),(64,96,7),(48,93,8.4),(40,84,9.4),(46,74,10),(60,70,10.4),(74,64,10.6),(78,52,10),(72,40,9.4),(60,32,8.6),(48,29,8)]
    ch(k,body[:6],-4,'b'); ch(k,body[5:],2,'b')
    for (x0,y0,r0),(x1,y1,r1) in zip(body[5:],body[6:]): k.cap(x0-1.6,y0+r0*.46,r0*.55,x1-1.6,y1+r1*.46,r1*.55,5.6,'m')
    for (x,y,r),(dx,dy) in zip(body[3:],((0,-8),(-2,-8),(-8,-3),(-4,9),(3,9),(8,5),(9,0),(8,-5),(4,-8),(2,-9))): k.cap(x+dx*.8,y+dy*.8,3,x+dx*1.7,y+dy*1.7,.4,1,'g')
    hx,hy=36,(27 if not X else 24); k.ball(hx+6,hy,9.4,10,'b'); k.cap(hx,hy+1,7.4,hx-16,hy+4,4.4,12,'b'); k.ball(hx-18,hy+1.4,3,15,'b'); k.ball(hx-1,hy-5,4.4,15,'b')
    j=9 if X else 2; k.cap(hx+3,hy+9,4,hx-13,hy+8+j,2.6,9,'m')
    if X: k.poly([(hx+2,hy+7),(hx-18,hy+7),(hx-14,hy+14),(hx-2,hy+14)],'P'); k.poly([(hx,hy+8),(hx-14,hy+9),(hx-11,hy+14),(hx-2,hy+13)],'N'); k.ell(hx-9,hy+10.6,4,2.6,'R'); k.ell(hx-9,hy+10.6,2,1.4,'W')
    for n in range(5): k.poly([(hx-18+n*4,hy+6.4),(hx-15.4+n*4,hy+6.4),(hx-16.6+n*4,hy+10.6)],'W')
    for n in range(3): k.poly([(hx-12+n*4.4,hy+8+j),(hx-9.8+n*4.4,hy+8+j),(hx-11+n*4.4,hy+4.4+j)],'W')
    for n,(l,a) in enumerate(((22,-30),(17,-8),(11,14))): ch(k,[(hx+9,hy-5+n*5,3.6-n*.6),(hx+9+C(rad(a))*l*.6,hy-5+n*5+Sn(rad(a))*l*.6,2.4),(hx+9+C(rad(a-24))*l,hy-5+n*5+Sn(rad(a-24))*l,.4)],14-n,'g')
    k.poly([(hx-5,hy-3),(hx+3.4,hy-5),(hx+2,hy+.8),(hx-3,hy+.6)],'N'); k.poly([(hx-3.6,hy-2),(hx+2.4,hy-3.6),(hx+1.2,hy),(hx-2.4,hy)],'R' if X else 'Y'); k.ell(hx-.4,hy-1.6,.8,1.6,'N'); k.line([(hx-6,hy-4.6),(hx+4,hy-7)],'a',1.6); k.line([(hx-19,hy+.4),(hx-17.4,hy+1.4)],'N',1.4)
    ch(k,[(62,60,5),(52,64,3.6),(46,58,3)],12,'b'); [k.cap(46,58,2,40+n*2.6,53+n*3.4-abs(n-1),.4,13,'g') for n in range(3)]
    for (x,y,r) in body[6:12]: star(k,x+2,y-3,2.2,'R')
    f=k.render(W,H)
    return [''.join(c if c!='.' else d for c,d in zip(r,s)) for r,s in zip(f,wings)]
def chaos(po):
    k=K(); X=po=='X'; x,y=CX,CY; u=-5 if X else 0
    for q in(-1,1):
        el=(x+q*26,y-38+u); tips=[(x+q*52,y-44+u*1.6),(x+q*54,y-18+u),(x+q*49,y+4),(x+q*37,y+16)]; m=lambda a,b:((a[0]+b[0])/2-q*5,(a[1]+b[1])/2-1); pts=[(x+q*8,y-14),el,tips[0]]
        for a,b in zip(tips,tips[1:]): pts+=[m(a,b),b]
        k.poly(pts+[(x+q*12,y+8)],'q'); k.poly([(x+q*8,y-14),el,tips[1],tips[2],(x+q*12,y+4)],'r')
        for t in tips: k.line([el,t],'t',1.6)
        k.line([(x+q*8,y-14),el,tips[0]],'t',2.6); k.poly([(el[0]-2,el[1]),(el[0]+2,el[1]),(el[0]+q,el[1]-7)],'W')
    k2=K(); k2.o=k.o; wings=k2.render(W,H); k=K()
    for q in(-1,1):
        ch(k,[(x+q*9,y+20,9),(x+q*14,y+32,7),(x+q*11,y+42,5)],-2,'m'); k.cap(x+q*11,y+46,4.6,x+q*16,y+47,3.4,0,'d'); [spike(k,x+q*(14+n*3),y+47,1.6,q*3,1.6,2,'g') for n in range(2)]
    k.cap(x,y-6,15,x,y+14,11,0,'b'); ch(k,[(x-16,y-14,10),(x,y-13,11),(x+16,y-14,10)],2,'b')
    for q in(-1,1): k.ball(x+q*7,y-9,7.4,6,'b'); [k.line([(x+q*2,y+3+n*5),(x+q*7,y+2+n*5)],'a',1.3) for n in range(3)]
    for n in range(7): k.cap(x-15+n*5,y+20,4.4,x-18+n*6,y+33+(n%2)*4,.8,6+(n%2),'d')
    k.cap(x-12,y+18,4,x+12,y+18,4,12,'g'); k.ball(x,y+18,4.6,15,'g'); k.ell(x,y+18,2.4,2.4,'R')
    # the hole where its heart was
    k.poly([(x,y-9),(x+7,y-2),(x,y+8),(x-7,y-2)],'N'); k.poly([(x,y-6),(x+4.6,y-2),(x,y+5),(x-4.6,y-2)],'R'); k.poly([(x,y-3.6),(x+2.4,y-1.6),(x,y+2),(x-2.4,y-1.6)],'W')
    for p in([(-6,-3),(-12,-6),(-14,-12)],[(6,-3),(12,-6),(14,-12)],[(0,8),(-2,13)],[(-5,2),(-9,6)],[(5,2),(9,6)]): k.line([(x+a,y+b) for a,b in p],'R',1.4)
    for q in(-1,1):
        if X: ch(k,[(x+q*24,y-15,7),(x+q*35,y-20,5.6),(x+q*38,y-33,5)],8,'b'); hx,hy,dy=x+q*38,y-38,-1
        else: ch(k,[(x+q*24,y-14,7),(x+q*33,y-1,5.6),(x+q*30,y+10,5)],8,'b'); hx,hy,dy=x+q*29,y+14,1
        k.ball(hx,hy,5,10,'b'); [k.cap(hx+(n-1)*3,hy+dy*2,2,hx+(n-1)*5,hy+dy*10,.4,11,'g') for n in range(3)]
        k.ball(x+q*23,y-18,8.4,11,'d'); spike(k,x+q*24,y-21,4,q*5,-12,12,'g'); spike(k,x+q*29,y-19,3.4,q*9,-7,12,'g'); ay=y-26 if X else y+4; k.cap(x+q*(37 if X else 32),ay,6,x+q*(38 if X else 31),ay+4,5.6,12,'d')
    hy=y-30; k.ball(x,hy,10,9,'b'); k.cap(x,hy+5,7,x,hy+9,5,10,'b')
    for q in(-1,1): ch(k,[(x+q*7,hy-5,4.6),(x+q*17,hy-9,4),(x+q*23,hy-14,2.8),(x+q*21,hy-20,.5)],8,'g'); k.cap(x+q*9,hy+1,2.6,x+q*17,hy-2,.4,8,'b'); [k.line([(x+q*(12+n*4),hy-11-n*2),(x+q*(13+n*4),hy-5-n*2)],'x',1.2) for n in range(3)]
    for n in range(3): spike(k,x-5+n*5,hy-8,2.6,(n-1)*2,-6-(n==1)*3,13,'g')
    k.ell(x,hy-8.4,1.8,1.8,'R')
    for q in(-1,1): k.poly([(x+q*1.6,hy+.4),(x+q*8,hy-3.4),(x+q*7.4,hy+1.4),(x+q*3,hy+2.4)],'Y'); k.ell(x+q*5,hy-.4,.9,.9,'W'); k.line([(x+q*1,hy-1.6),(x+q*8.6,hy-5)],'a',1.7)
    maw(k,x,hy+(7 if X else 8),7,7 if X else 4.4,4,X)
    f=k.render(W,H)
    return [''.join(c if c!='.' else d for c,d in zip(r,s)) for r,s in zip(f,wings)]
def eclipse(po):
    "its disc, in a ring of gold; the corona is drawn round it. S open, Z shut, X strikes"
    k=K(); x,y=CX,CY; r=31; k.ball(x,y,r,0,'b')
    for n in range(48): a0,a1=rad(n*7.5),rad(n*7.5+7.5); k.cap(x+C(a0)*r,y+Sn(a0)*r,4,x+C(a1)*r,y+Sn(a1)*r,4,3,'g')
    for n in range(12): a=rad(n*30-90); k.cap(x+C(a)*(r+1),y+Sn(a)*(r+1),3.4,x+C(a)*(r+(13 if n%3==0 else 8)),y+Sn(a)*(r+(13 if n%3==0 else 8)),.5,2,'g')
    for n in range(4): a=rad(n*90-90); k.ball(x+C(a)*r,y+Sn(a)*r,5.4,9,'m'); k.ell(x+C(a)*r,y+Sn(a)*r,2.6,2.6,'R')
    for n in range(24):
        a=rad(n*15); 
        if n%6: k.ell(x+C(a)*r,y+Sn(a)*r,.9,.9,'x')
    for px,py,pr in((-14,-16,4),(15,14,5),(-17,12,3),(10,-19,2.6),(-4,22,2.6),(20,-6,2.4)): k.ell(x+px,y+py,pr,pr,'a'); k.line([(x+px-pr*.7,y+py+pr*.7),(x+px+pr*.7,y+py+pr*.7)],'d',1)
    if po=='Z':
        k.poly([(x-21,y),(x-10,y-5),(x,y-6.4),(x+10,y-5),(x+21,y),(x+10,y+5),(x,y+6.4),(x-10,y+5)],'c'); k.line([(x-21,y),(x-10,y+3),(x,y+4),(x+10,y+3),(x+21,y)],'N',2.6); [k.line([(x+n*6,y+4),(x+n*7,y+9)],'N',1.4) for n in(-2,-1,0,1,2)]
    else:
        h=14 if po=='X' else 10.6; k.poly([(x-23,y),(x-12,y-h*.8),(x,y-h),(x+12,y-h*.8),(x+23,y),(x+12,y+h*.8),(x,y+h),(x-12,y+h*.8)],'N'); k.poly([(x-20,y),(x-11,y-h*.66),(x,y-h*.84),(x+11,y-h*.66),(x+20,y),(x+11,y+h*.66),(x,y+h*.84),(x-11,y+h*.66)],'W' if po!='X' else 'j')
        ir=8.4; c=('R','Y') if po!='X' else ('P','R'); k.ell(x,y,ir,ir,c[0]); k.ell(x,y,ir*.72,ir*.72,c[1]); [k.line([(x+C(rad(n*30))*3,y+Sn(rad(n*30))*3),(x+C(rad(n*30))*7.6,y+Sn(rad(n*30))*7.6)],c[0],.9) for n in range(12)]
        k.ell(x,y,2 if po=='X' else 2.6,h*.62,'N'); k.ell(x-3.4,y-3.4,1.9,1.9,'W')
        for q in(-1,1): k.line([(x+q*23,y),(x+q*26,y+3),(x+q*25,y+9)],'R',1.4)
    return k.render(W,H)
def blight(po):
    k=K(); X=po=='X'; x,y=CX,CY; u=-4 if X else 0
    for q in(-1,1):
        ch(k,[(x+q*9,y+26,8),(x+q*18,y+38,6),(x+q*30,y+44,4),(x+q*40,y+46,1)],-2,'b'); ch(k,[(x+q*5,y+30,7),(x+q*9,y+42,5),(x+q*14,y+49,1.4)],1,'b')
        if X: ch(k,[(x+q*20,y-6,8),(x+q*36,y-14,6),(x+q*43,y-28,5)],4,'b'); ex,ey,a0=x+q*43,y-30,-90
        else: ch(k,[(x+q*20,y-4,8),(x+q*35,y+2,6),(x+q*40,y+17,5)],4,'b'); ex,ey,a0=x+q*40,y+19,90
        for n in range(4): a=rad(a0+(n-1.5)*28*q); ch(k,[(ex,ey,3.2),(ex+C(a)*8,ey+Sn(a)*8,2),(ex+C(a)*9+C(a+.5*q)*5,ey+Sn(a)*9+Sn(a+.5*q)*5,.4)],6,'b')
        for gx,gy,gr in((26,-9,5),(31,-6,3.6)): k.ball(x+q*gx,y+gy-(4 if X else 0),gr,13,'g')
    ch(k,[(x,y-22,15),(x,y-4,20),(x,y+12,19),(x,y+30,14)],0,'b'); ch(k,[(x-13,y-18,9),(x-18,y+4,9),(x-14,y+26,7)],3,'b'); ch(k,[(x+13,y-18,9),(x+18,y+4,9),(x+14,y+26,7)],3,'b')
    # its crown of dead boughs
    for a,l,r0 in((-150,30,5),(-124,36,5.4),(-100,30,5),(-80,32,5),(-56,36,5.4),(-30,30,5)):
        bx,by=x+C(rad(a))*13,y-24+Sn(rad(a))*7; mx,my=bx+C(rad(a))*l*.5,by+Sn(rad(a))*l*.42; ch(k,[(bx,by,r0),(mx,my,3),(bx+C(rad(a+10))*l*.8,max(3,by+Sn(rad(a+10))*l*.8),.5)],4,'b'); ch(k,[(mx,my,2),(mx+C(rad(a-44))*9,max(3,my+Sn(rad(a-44))*9),.4)],3,'b')
    for n in range(7): k.cap(x-16+n*5.4,y-25+abs(n-3)*1.2,3,x-18+n*6,y-33+abs(n-3)*2-(n%2)*3,.5,15,'m')
    k.line([(x-17,y-21),(x,y-25),(x+17,y-21)],'x' if 0 else 'h',1.6)
    for gx,gy,gr in((-17,-16,4.4),(15,-19,4),(-20,14,4.4),(19,20,4),(-9,32,3.6),(11,-29,3)): k.ball(x+gx,y+gy,gr,14,'g')
    # the hollows: eyes, and a mouth of splinters
    for q in(-1,1): k.poly([(x+q*3,y-9),(x+q*9,y-16),(x+q*16,y-13),(x+q*14,y-5),(x+q*7,y-4)],'N')
    k.poly([(x-13,y+4),(x-5,y+6),(x,y+4),(x+5,y+6),(x+13,y+4),(x+12,y+(22 if X else 16)),(x+5,y+(27 if X else 20)),(x-5,y+(27 if X else 20)),(x-12,y+(22 if X else 16))],'N')
    for n in range(5): k.poly([(x-11+n*4.8,y+4.4+(n%2)),(x-7.4+n*4.8,y+4.4+(n%2)),(x-9+n*4.8,y+11)],'d')
    for n in range(4): k.poly([(x-9+n*5,y+(24 if X else 18)),(x-5.6+n*5,y+(24 if X else 18)),(x-7.4+n*5,y+(16 if X else 12))],'c')
    for p in([(-18,0),(-21,10),(-18,20)],[(18,-2),(21,8),(19,16)],[(-6,27),(-8,36)],[(7,28),(6,38)],[(0,-20),(-2,-14)],[(-24,42),(-32,46)],[(24,42),(32,46)]): k.line([(x+a,y+b) for a,b in p],'a',1.4)
    return k.render(W,H)
def nameless(po):
    k=K(); X=po=='X'; x,y=CX,CY+1
    # a hunched beast of mist and fur, all mane, behind a mask of bone
    for n in range(17):
        a=rad(100+n*20); l=34+(n%3)*5+(4 if X else 0); k.cap(x+C(a)*14,y+8+Sn(a)*12,11,x+C(a)*l,y+10+Sn(a)*l*.94,.8,-6+(n%2),'f' if n%2 else 'b')
    for n in range(13): a=rad(112+n*26); k.cap(x+C(a)*10,y+4+Sn(a)*9,9,x+C(a)*(26+(n%2)*4),y+6+Sn(a)*(27+(n%2)*4),.8,0,'b')
    for q in(-1,1):
        fy=y+38; fxx=x+q*(26 if not X else 33); ch(k,[(x+q*18,y+14,9),(fxx,y+28,7),(fxx-q*2,fy,6.4)],6,'b'); [k.cap(fxx-q*2+(n-1)*4.4,fy+3,2.4,fxx+(n-1)*6,fy+10,.4,9,'g') for n in range(3)]
        # antlers
        ch(k,[(x+q*9,y-20,4.4),(x+q*19,y-30,3.8),(x+q*24,y-42,3),(x+q*20,y-50,.5)],10,'m'); ch(k,[(x+q*20,y-32,3),(x+q*33,y-36,2.4),(x+q*39,y-46,.5)],9,'m'); ch(k,[(x+q*23,y-41,2.4),(x+q*32,y-48,.5)],9,'m'); ch(k,[(x+q*14,y-26,2.4),(x+q*12,y-38,.5)],9,'m'); ch(k,[(x+q*31,y-36,2),(x+q*42,y-35,.5)],9,'m')
    # the mask
    k.cap(x-7,y-12,10.4,x+7,y-12,10.4,14,'m'); ch(k,[(x,y-8,12),(x,y+6,8.6),(x,y+19,5.4)],15,'m')
    for q in(-1,1): k.ball(x+q*10,y-3,5.4,18,'m'); k.poly([(x+q*3,y-4),(x+q*8,y-11),(x+q*15,y-10),(x+q*13,y-3),(x+q*7,y-.6)],'N'); k.ell(x+q*2.2,y+17,1.3,2.6,'N'); k.line([(x+q*5,y+3),(x+q*6,y+12)],'g' if 0 else 'h',1)
    k.poly([(x,y-21),(x+4,y-15),(x,y-9),(x-4,y-15)],'d' if 0 else 'R'); k.poly([(x,y-18.6),(x+2,y-15),(x,y-11.4),(x-2,y-15)],'W')
    for p in([(-14,-17),(-9,-14),(-11,-11)],[(13,-19),(9,-16)],[(6,6),(9,3),(8,-1)]): k.line([(x+a,y+b) for a,b in p],'g' if 0 else 'h',1.1)
    if X: k.cap(x,y+26,5,x,y+30,4,12,'m'); k.poly([(x-6,y+21),(x+6,y+21),(x+4,y+29),(x-4,y+29)],'N')
    for n in range(4): k.poly([(x-5+n*2.8,y+22),(x-3+n*2.8,y+22),(x-4+n*2.8,y+25.4)],'W')
    for a in range(5): k.line([(x-20+a*10,y+20+abs(a-2)),(x-21+a*10.6,y+27+abs(a-2))],'d',1.2)
    return k.render(W,H)
O='#0c0610'
P=dict(
 ice=pal('#1a3a7a #2a5aa8 #4484d0 #6cb0ec #a0d8fa #e4faff','#7ac0f0 #a8dcf8 #d0f2ff #ffffff','#3a86d0 #8ad4ff #f0feff','#1a2a5a #2c4480 #4668a8 #6a90cc','#081430','#e8fbff','#ff4a5a'),
 storm=pal('#6a2c08 #9a4a0c #cc7414 #f0a024 #ffc94c #fff0a8','#d8a820 #f0c840 #ffe478 #fffbe0','#ff7a1a #ffc040 #fff8c0','#2c2438 #443a54 #625674 #887c9a','#1e0c04','#fff6c0','#fffbe0'),
 magma=pal('#4a0c08 #7a180c #b02c10 #dc4a18 #ff7428 #ffb060','#ff7a1a #ff9c2c #ffbc48 #ffe080','#ff6a10 #ffc040 #fffbd0','#1c1216 #30202a #4a343c #6a5054','#140406','#ffe890','#ff6a1a'),
 tide=pal('#0c3c48 #125a66 #1e8488 #38b0a8 #6ad8c8 #c0fff0','#1a7a98 #30a0bc #5ec8dc #a8f0f8','#2a8a90 #8af0e0 #f0fffc','#0c3040 #164a58 #226874 #3a8c94','#04181e','#fff8c0','#c0fff4'),
 golem=pal('#2c323e #464e5e #667082 #8c96a8 #b4bcca #e8ecf4','#7a4a18 #a87028 #d8a040 #ffd880','#4a5260 #8a94a8 #d8e0ec','#22262f #383e4a #525a68 #737c8c','#0c0e14','#fff0a0','#ff8a2a'),
 wyrm=pal('#2a1048 #421a6c #5e2a94 #8042bc #a866dc #dcaaff','#7a4a9a #a070c0 #c89ce0 #f0d4ff','#c8a860 #f0d898 #fff8d8','#280c40 #481a68 #6c2c92 #8e4ab8','#0c0418','#8affd8','#e89aff'),
 chaos=pal('#420a1c #6a1228 #981e36 #c23448 #e45e62 #ffa89a','#2a1a2c #44283e #644052 #8a5c6a','#8a7458 #d8c094 #fff4d0','#1e0e1e #38182e #582640 #7a3450','#0c0408','#ffe060','#ff4a3a'),
 eclipse=pal('#0c0814 #161020 #221a30 #322642 #463858 #6a5a80','#8a5a10 #c08a1c #e8b838 #fff0a0','#7a4c0c #d89c24 #fff0a0','#0c0814 #161020 #221a30 #322642','#060308','#ffe070','#e88a18'),
 blight=pal('#1e140e #342418 #4e3824 #6e5236 #927048 #bc9868','#4a3c1c #7a642c #aa9040 #dcc468','#2e5418 #5a8a2a #a0d04c','#4a3420 #6a5034 #8c7048 #b09468','#0a0604','#fff','#fff'),
 nameless=pal('#12162a #1e2440 #2e3658 #444e78 #626e9c #8e9ac8','#8a8068 #b8ae90 #dcd4b8 #fffbe8','#6a7298 #a8b0d4 #f0f4ff','#1e2440 #2e3658 #444e78 #626e9c','#05070f','#fff','#8ab0ff'))
for p in P.values():
    for a,v in list(p.items()):
        if v=='#fff': p[a]='#ffffff'
P['golem']['P']='#8ae8ff'; P['wyrm']['P']='#c83a6a'; P['eclipse']['P']='#ff3030'; P['eclipse']['j']='#ffd8c8'; P['chaos']['P']='#e03a50'
FN=dict(ice=lambda p:bomb('ice',p),storm=lambda p:bomb('storm',p),magma=lambda p:bomb('magma',p),tide=lambda p:bomb('tide',p),golem=golem,wyrm=wyrm,chaos=chaos,eclipse=eclipse,blight=blight,nameless=nameless)
if __name__=='__main__':
    names=sys.argv[1:] or list(FN)
    try: F=json.load(open('bosses.json'))
    except Exception: F={}
    for n in names: F[n]=[FN[n](p) for p in('S','X')]+([FN[n]('Z')] if n=='eclipse' else [])
    json.dump(F,open('bosses.json','w')); z=3; N=[(n,i) for n in names for i in range(2)]; im=Image.new('RGB',(W*z*5,H*z*(-(-len(N)//5))),'#2c2a36')
    for q,(n,i) in enumerate(N): g=img(F[n][i],P[n]).resize((W*z,H*z),Image.NEAREST); im.paste(g,(q%5*W*z,q//5*H*z),g)
    im.save('shots/r.png')
