# the Druid's spirit beasts in fine pixels, facing right, feet at y=54: S stands, A and B walk, X strikes
import math,json
import knightart as ka
from knightart import K
from panther2 import ik
from PIL import Image, ImageDraw
ka.R=1; W,H,G=80,56,53.4
ka.RAMP.clear(); ka.GL.clear()
ka.RAMP.update({'b':'abcdef','f':'abc','m':'ghij','g':'xyz','d':'qrst'})
ka.GL.update({'b':(.08,.8,.3,10),'f':(.08,.7,.1,8),'m':(.1,.8,.25,10),'g':(.3,.6,.4,10),'d':(.08,.8,.3,10)})
C,Sn=math.cos,math.sin
def ch(k,pts,z,m):
    for (x0,y0,r0),(x1,y1,r1) in zip(pts,pts[1:]): k.cap(x0,y0,r0,x1,y1,r1,z,m)
def gait(po,f):
    if po not in'AB': return 0,0
    p=(0 if po=='A' else .5)+f; return 6*C(6.2832*p+.5),-max(0,Sn(6.2832*p+.5))*5
def fore(k,x,y,fx,po,f,z,m,w,hoof):
    ox,oy=gait(po,f); px,py=fx+ox,G-1.6+oy; e=ik((x,y),(px-1,py-4),(py-y)*.52,(py-y)*.52,1); a=(px-1,py-3.4)
    k.cap(x,y,4.9*w,e[0],e[1],3.2*w,z,m); k.cap(e[0],e[1],3.1*w,a[0],a[1],2*w,z,m); k.cap(a[0],a[1],2.1*w,px+(0 if hoof else 1.8),py,2.5*w,z+.5,hoof or m)
    if not hoof and z>0: claws(k,px,py)
def hind(k,x,y,fx,po,f,z,m,w,hoof):
    ox,oy=gait(po,f); px,py=fx+ox,G-1.6+oy; hk=(px-4.4,py-9); n=ik((x,y),hk,10,9,-1)
    k.cap(x,y,7.4*w,n[0],n[1],4.4*w,z,m); k.cap(n[0],n[1],4*w,hk[0],hk[1],2.4*w,z,m); k.cap(hk[0],hk[1],2.3*w,px-2,py-2.4,2*w,z,m); k.cap(px-2,py-2.4,2.1*w,px+(0 if hoof else 1.4),py,2.4*w,z+.5,hoof or m)
    if not hoof and z>0: claws(k,px,py)
def claws(k,x,y):
    for q in(1.6,3.4): k.line([(x+q,y+1),(x+q+.4,y+1.8)],'W',.8)
def quad(k,po,w=1,rb=(7.8,7,8.8),hoof=None,dy=0):
    "body and legs; gives back where the neck starts"
    if po=='X':
        ch(k,[(56,28,4.2*w),(63,31,3*w),(70,30,2.2*w),(73,30,2.4*w)],-5,hoof and 'f' or 'f'); ch(k,[(24,33,6*w),(18,42,3.4*w),(11,46,2.2*w),(8,49,2.3*w)],-5,'f')
        ch(k,[(26,30,rb[0]),(38,27,rb[1]),(50,25,rb[2])],0,'b'); k.cap(32,32,4.6,46,29,6,-1,'b')
        ch(k,[(25,31,7.4*w),(25,41,4.4*w),(17,45,2.5*w),(13,50,2.3*w)],2,'b'); ch(k,[(53,28,5*w),(60,34,3.4*w),(68,36,2.3*w),(71.5,37,2.5*w)],3,'b')
        if hoof: k.ball(13,50,2.6,4,'g'); k.ball(72,37,2.6,4,'g')
        else: claws(k,70,36); claws(k,12,50)
        return 54,21
    fore(k,51,30+dy,56,po,.5,-6,'f',w,hoof); hind(k,26,28+dy,33,po,0,-6,'f',w*.9,hoof)
    ch(k,[(26,26+dy,rb[0]),(37,27+dy,rb[1]),(49,26+dy,rb[2])],0,'b'); k.cap(31,30+dy,4.8,44,30+dy,6,-1,'b')
    hind(k,25,28+dy,23,po,.5,2,'b',w,hoof); fore(k,50,30+dy,48.5,po,0,3,'b',w,hoof); k.cap(49,25+dy,rb[2]*.74,50,31+dy,5.2*w,3,'b')
    return 51,22+dy
def lion(po):
    k=K(); x,y=quad(k,po); hx,hy=x+9,y-5
    ch(k,[(19,26,2.8),(12,29,1.9),(7,24,1.6),(8,16,1.5)] if po!='X' else [(19,29,2.8),(11,25,1.9),(6,18,1.6),(4,11,1.4)],-3,'b'); tx,ty=(8,16) if po!='X' else (4,11)
    for a in(-.5,0,.5): k.cap(tx,ty,2.2,tx+Sn(a)*5,ty-C(a)*7,.5,-2,'m')
    k.cap(x,y,8,hx-3,hy+2,7,2,'b')
    # the mane, three rings of locks, the longest behind
    for z,l,n0,r in((1,18,12,5),(6,15,13,5),(9,11,11,4.4)):
        for n in range(n0): a=math.radians(48+n*268/(n0-1)+(8 if n0==12 else 0)); k.cap(hx-3+C(a)*4,hy+2+Sn(a)*4,r,hx-4+C(a)*l,hy+2+Sn(a)*l,.8,z,'m')
    for q in range(4): k.cap(x+1+q*2.2,y+4,4.6,x-3+q*3.4,y+18-abs(q-1)*2.4,.8,8,'m')
    for q in range(5): k.line([(hx-9+q*2-abs(q-2),hy-8+q*4.4),(hx-14+q*2.4-abs(q-2)*-1,hy-9+q*5.4)],'R' if q%2 else 'j',1)
    k.ball(hx-3.6,hy-6.4,2.5,16,'b'); k.ball(hx-3.2,hy-6,1.2,19,'m')
    k.ball(hx+1,hy,6,15,'b'); k.cap(hx+2,hy-1,4.6,hx+7,hy+.4,2.4,17,'b'); k.cap(hx+5,hy+3,3.6,hx+8,hy+3.4,3,19,'b')
    if po=='X': k.cap(hx+2.4,hy+8,2.6,hx+6.6,hy+9.4,2,15,'m'); k.poly([(hx+2.6,hy+5.4),(hx+10,hy+5.8),(hx+7.4,hy+9)],'N'); k.poly([(hx+8,hy+5.4),(hx+9.6,hy+5.6),(hx+8.8,hy+8)],'W'); k.poly([(hx+5,hy+5.4),(hx+6.2,hy+5.4),(hx+5.6,hy+7)],'W')
    else: k.cap(hx+2.4,hy+6,2.4,hx+6,hy+6.6,1.9,15,'m'); k.line([(hx+10.4,hy+5.4),(hx+7,hy+6),(hx+3.6,hy+5)],'N',1)
    k.poly([(hx+8.4,hy-.4),(hx+11.6,hy+.4),(hx+10.4,hy+2.8)],'N'); k.poly([(hx+2,hy-1.4),(hx+6,hy-.6),(hx+5,hy+1),(hx+2.6,hy+.6)],'Y'); k.poly([(hx+4,hy-1.2),(hx+5.4,hy-.8),(hx+4.8,hy+.8),(hx+3.8,hy+.6)],'N'); k.line([(hx+1,hy-2.8),(hx+6.6,hy-1.4)],'a',1.2)
    for p in([(24,21),(30,24),(27,27),(33,32)],[(38,22),(42,25),(40,28),(44,32)],[(22,33),(26,36),(24,39)]): k.line([(a,b+(3 if po=='X' else 0)) for a,b in p],'R',1.3)
    return k.render(W,H)
def wolf(po):
    k=K(); x,y=quad(k,po,.9,(7,6.2,8)); hx,hy=x+10,y-6
    t=[(19,26),(11,31),(4,36)] if po=='S' else [(19,26),(11,26),(3,24)] if po!='X' else [(19,29),(11,24),(4,17)]
    for n,(m,r) in enumerate((('b',4.6),('m',3))): k.cap(t[0][0],t[0][1],2.6,t[1][0],t[1][1],r,-3+n,m if n==0 else 'b'); k.cap(t[1][0],t[1][1],r,t[2][0],t[2][1],.6,-3+n,m)
    k.cap(x,y,7.4,hx-3,hy+2,6,2,'b')
    d=3 if po=='X' else 0
    for q in range(5): k.cap(28+q*5,21+d*(1-q/4),3.4,22+q*5,15.6+d*(1-q/4)+abs(q-2)*.6,.5,1,'b')
    for n in range(8): a=math.radians(95+n*19); k.cap(hx-4+C(a)*3,hy+3+Sn(a)*3,4.2,hx-4+C(a)*13,hy+4+Sn(a)*12.4,.6,4-(n%2),'m')
    k.cap(x+1,y+6,4.4,x-1,y+16,.7,6,'m'); k.cap(x+4,y+4,4,x+5,y+13,.7,5,'m')
    k.cap(hx-4,hy-4,2.8,hx-7,hy-11,.5,8,'b'); k.cap(hx+1,hy-4.4,2.6,hx,hy-11.6,.5,7,'b'); k.poly([(hx-4.4,hy-5),(hx-6.2,hy-9),(hx-3,hy-5.6)],'g')
    k.ball(hx,hy,6.2,9,'b'); k.cap(hx+3,hy+1.4,4,hx+11,hy+3.6,2.2,11,'b'); j=3.4 if po=='X' else 0
    k.cap(hx+2,hy+5+j*.3,2.4,hx+8.4,hy+6.2+j,1.5,9,'m')
    if j: k.poly([(hx+3,hy+4.4),(hx+11,hy+5.6),(hx+8,hy+9)],'N'); [k.poly([(hx+q,hy+5),(hx+q+1.4,hy+5.2),(hx+q+.7,hy+7.6)],'W') for q in(6,9)]
    else: k.line([(hx+12,hy+5.4),(hx+7,hy+5.4),(hx+3,hy+4)],'N',1); k.poly([(hx+9,hy+5.2),(hx+10.2,hy+5.4),(hx+9.6,hy+7)],'W')
    k.poly([(hx+11.4,hy+1.4),(hx+13.4,hy+2.2),(hx+12,hy+4)],'N'); k.poly([(hx+.6,hy-2.2),(hx+5.4,hy-.2),(hx+1.4,hy+.6)],'Y'); k.line([(hx-.6,hy-3.8),(hx+5.4,hy-1.4)],'N',1.2)
    k.line([(hx-3,hy-1),(hx-4.4,hy+1.4),(hx-3,hy+4)],'R',1.2); k.line([(47,23),(44.6,27),(47.4,31)],'R',1.3); k.line([(25,26+d),(22.6,30+d),(26,33+d)],'R',1.3); k.line([(34,25),(36,28),(34.6,31)],'R',1.1)
    return k.render(W,H)
def unicorn(po):
    k=K(); x,y=quad(k,po,.82,(7.6,7,8.2),'g'); hx,hy=(60,15) if po!='X' else (64,14)
    s={'S':0,'A':1,'B':-1,'X':2}[po]
    for q in range(3): ch(k,[(19,25+q,3),(12-q-s,28+q*2,3.4),(8-s*1.5,37+q*2-s*2,3),(3+q*2-s,45+q*2-s*4,.6)],-3+q,'m')
    ch(k,[(x-1,y+1,7.4),(x+3,y-4,6),(hx-1,hy-1,4.8)],2,'b')
    k.ball(hx-.4,hy-.6,4.9,9,'b'); k.cap(hx,hy,4.5,hx+7.6,hy+5.6,2.9,9,'b'); k.cap(hx+7,hy+5,2.9,hx+8.4,hy+6.2,2.7,10,'m')
    k.cap(hx-2.6,hy-4,2,hx-3.4,hy-9,.4,11,'b')
    for n,(a,b) in enumerate(((hx-3,hy-5),(hx-4,hy-1),(x+1,y-6),(x-2,y-2),(x-4,y+3))): ch(k,[(a,b,3.4),(a-6-s,b+1+n*.4,3.2),(a-10-s*1.5,b+6+n*.4,.6)],6-n*.3,'m')
    ch(k,[(hx-1,hy-5,2),(hx+3,hy-3.6,1.8),(hx+4,hy,.5)],13,'m')
    k.cap(hx+2.4,hy-4,1.9,hx+9,hy-14,.4,8,'g')
    for q in(.25,.5,.75): k.line([(hx+1.6+6.6*q,hy-4.6-10*q),(hx+4.4+6*q,hy-4.2-9*q)],'x',.9)
    k.poly([(hx+1.4,hy-1.2),(hx+4,hy-.6),(hx+3.4,hy+1.8),(hx+1.2,hy+1.2)],'N'); k.poly([(hx+1.8,hy-.8),(hx+2.8,hy-.6),(hx+2.4,hy+.4)],'W'); k.line([(hx+.6,hy-1.6),(hx+4.4,hy-1)],'N',.9); k.line([(hx+8,hy+3.6),(hx+9,hy+4.2)],'N',.9); k.line([(hx+9.4,hy+7),(hx+7,hy+7)],'N',.8)
    d=4 if po=='X' else 0
    for cx,cy,r in((26,27+d,4),(48,25,2.6)): k.poly([(cx,cy-r),(cx+r*.25,cy-r*.25),(cx+r,cy),(cx+r*.25,cy+r*.25),(cx,cy+r),(cx-r*.25,cy+r*.25),(cx-r,cy),(cx-r*.25,cy-r*.25)],'R')
    return k.render(W,H)
def hippo(po):
    k=K(); X=po=='X'; l=lambda f:gait(po,f)
    for x,f,z,m,r in((54,.5,-8,'f',5.4),(30,0,-8,'f',5.6),(22,.5,6,'b',6.6),(46,0,7,'b',6.2)):
        ox,oy=l(f); ox*=.6; k.cap(x,38,r+1.4,x+ox,G-4+oy,r-.6,z,m); k.cap(x+ox-.6,G-2.6+oy,r-.9,x+ox+1.6,G-2.6+oy,r-1.2,z+.6,m)
        if z>0:
            for q in(-2,1,4): k.poly([(x+ox+q,G-1.6+oy),(x+ox+q+2,G-1.6+oy),(x+ox+q+1.6,G+.6+oy),(x+ox+q+.2,G+.6+oy)],'W')
    ch(k,[(22,31,13),(36,30,14.6),(47,29,13)],0,'b'); k.cap(25,38,9,43,38,9.6,1,'m'); ch(k,[(10,28,2),(6,32,1.4),(5,36,1)],-2,'b')
    hx,hy=58,(22 if X else 25); k.cap(50,27,11,hx,hy,9.4,4,'b')
    for q in(-5,2): k.ball(hx+q,hy-9.6,3,6,'b'); k.ball(hx+q+.4,hy-9.4,1.4,9,'m')
    k.cap(hx+4,hy+6,8.4,hx+10,hy+7.4,7.6,9,'b'); k.ball(hx+13,hy+1.6,2.8,14,'b'); k.ball(hx+8.4,hy+.8,2.6,15,'b')
    k.line([(hx+13,hy+.6),(hx+14.4,hy+1)],'N',1.3); k.line([(hx+8.6,hy-.4),(hx+10,hy)],'N',1.3)
    if X:
        k.cap(hx,hy+15,6,hx+9,hy+20,5.4,8,'m'); k.poly([(hx+1,hy+12.4),(hx+17,hy+13),(hx+14,hy+18),(hx+5,hy+17)],'P')
        for q,u in((4,1),(13,1),(6,-1),(12,-1)): yy=hy+(12.6 if u>0 else 18); k.poly([(hx+q,yy),(hx+q+2.4,yy),(hx+q+1.2,yy+u*4.4)],'W')
    else:
        k.cap(hx+2,hy+12.4,5.6,hx+9,hy+13.4,5,7,'m'); k.line([(hx+16.6,hy+10),(hx+10,hy+13),(hx+2,hy+12),(hx-2,hy+9)],'N',1.2)
        for q in(6,12.6): k.poly([(hx+q,hy+12.6),(hx+q+2.2,hy+12.4),(hx+q+1.2,hy+8.8)],'W')
    k.poly([(hx+1,hy-3.4),(hx+5.4,hy-2),(hx+4.6,hy+.4),(hx+1.4,hy-.6)],'Y'); k.poly([(hx+3,hy-2.4),(hx+4.4,hy-2),(hx+4,hy-.2),(hx+2.8,hy-.6)],'N'); k.line([(hx,hy-5),(hx+6,hy-3)],'a',1.4)
    for cx,cy,r in((25,27,6.4),(40,23,4.4)): k.line([(cx+C(t*.5)*r*(1-t/16),cy+Sn(t*.5)*r*(1-t/16)) for t in range(15)],'R',1.3)
    k.line([(14,38),(20,41),(26,39),(32,42),(38,40)],'R',1.2)
    k.cap(26,17.6,2,39,16.2,2,6,'d'); k.cap(29,16.4,2.4,36,15.6,2.4,7,'d'); ch(k,[(33,14,1.8),(31,10,.4)],9,'g'); ch(k,[(33,14,1.8),(35.6,10.4,.4)],9,'g'); ch(k,[(33,14.4,1.8),(33.4,9,.4)],10,'g')
    return k.render(W,H)
def turtle(po):
    k=K(); X=po=='X'
    for x,f,z,m,r in((56,.5,-8,'f',4.6),(26,0,-8,'f',4.6),(18,.5,9,'b',5.6),(49,0,10,'b',5.4)):
        ox,oy=gait(po,f); ox*=.6; oy*=.7; k.cap(x,41,r+1,x+ox,G-4+oy,r-.4,z,m); k.cap(x+ox,G-2.6+oy,r-1.2,x+ox+2,G-2.6+oy,r-1.6,z+.5,m)
        if z>0: claws(k,x+ox+.4,G-2+oy); k.line([(x+ox-3,G-8+oy),(x+ox+2,G-9+oy)],'a',1)
    k.cap(7,43,.6,14,41,2.4,-2,'b'); k.cap(18,42,4.4,52,42,4.4,2,'m')
    ch(k,[(26,34,13.4),(35,31.4,15),(44,34,13.4)],0,'d'); ch(k,[(13.6,39,1.8),(20,43,2.7),(35,44.6,2.8),(50,43,2.7),(57,39,1.8)],5,'m')
    for cx,cy,s in((35,27,6),(23,33,5),(47,33,5)): k.line([(cx+C(math.radians(a))*s,cy+Sn(math.radians(a))*s*.9) for a in range(30,400,60)],'q',1.3); k.line([(cx+C(math.radians(a))*s*.45,cy+Sn(math.radians(a))*s*.4) for a in range(30,400,60)],'R',1)
    for a,b in(((35,21.6),(35,17)),((29.6,29),(27,30)),((40.4,29),(43,30)),((35,32.4),(35,40)),((22,38),(21,42)),((48,38),(49,42))): k.line([a,b],'q',1.2)
    for x,r in((17,3),(23,3.6),(40,3),(52,3.2)): k.ball(x,41-(x%3),r,10,'g') if x in(17,52) else None
    ch(k,[(35,20,3.4),(33,14,2.4),(33,7,1.6)],12,'d'); ch(k,[(33,14,1.6),(38,10,1)],12,'d')
    sw={'S':0,'A':1,'B':-1,'X':2}[po]
    for x,y,r in((26,9,5.4),(33,5.6,5.4),(39,8.4,4.8),(32,8.6,4.6),(22.6,11.6,3)): k.ball(x-sw*.6,y,r,14,'g')
    for x,y in((25,8),(34,4),(39,8),(30,11)): k.line([(x-sw*.6,y),(x+1.2-sw*.6,y)],'R',1.2)
    hx,hy=(68,33) if not X else (71,29); ch(k,[(54,40,6),(61,38,5.2),(hx-2,hy,5)],4,'b'); k.ball(hx,hy,6,8,'b'); k.cap(hx+3,hy+1.4,3.8,hx+5.6,hy+2.2,2.6,9,'m')
    k.line([(hx+8,hy+3.4),(hx+4,hy+4.4),(hx,hy+3.6)],'N',1.1)
    if X: k.poly([(hx+1,hy+3.6),(hx+8,hy+3.4),(hx+5,hy+7)],'N'); k.cap(hx,hy+5.6,2.4,hx+4.6,hy+8,1.8,7,'m')
    k.poly([(hx+.4,hy-3),(hx+4.4,hy-2.4),(hx+4,hy+.6),(hx+.6,hy)],'Y'); k.poly([(hx+2,hy-2.6),(hx+3.6,hy-2.4),(hx+3.2,hy+.2),(hx+2,hy)],'N'); k.line([(hx-.6,hy-4.2),(hx+5,hy-3)],'a',1.3); k.line([(hx+7.4,hy+.6),(hx+8,hy+1)],'N',.8)
    k.line([(57,36),(60,39)],'a',1); k.line([(54,37),(57,41)],'a',1)
    return k.render(W,H)
def golem(po):
    k=K(); X=po=='X'; l=gait(po,0); r=gait(po,.5)
    for (ox,oy),x,z,m in((r,47,-5,'f'),(l,31,2,'b')):
        ox*=.4; k.cap(x,39,6.4,x+ox,G-5+oy,5.6,z,m); k.cap(x+ox-1.4,G-3+oy,3.4,x+ox+3.4,G-3+oy,3.2,z+1,m)
    s=ox*.6 if po in'AB' else 0
    if X: ch(k,[(50,20,6.6),(60,21,5),(66,25,5)],8,'b'); k.ball(70,26,7.4,9,'b'); ch(k,[(26,19,6.4),(17,23,5),(14,31,5)],4,'b'); k.ball(13,36,6.4,5,'b')
    else: ch(k,[(51,20,6.2),(58,28,4.8),(58+s,37,4.6)],-5,'f'); k.ball(58+s,42,6,-4,'f')
    k.cap(39,35,10.5,39,40,9,0,'b'); ch(k,[(29,21,8.6),(40,20,10),(48,22,8)],2,'b'); k.cap(38,27,12,39,31,11,2,'b')
    if not X: ch(k,[(26,20,7.4),(18,28,5.4),(17-s,38,5.2)],8,'b'); k.ball(17-s,43,7.4,9,'b'); [k.line([(14-s+q*3,46),(14.6-s+q*3,49)],'a',1) for q in range(3)]
    else: [k.line([(73,22+q*3),(76,22.6+q*3)],'a',1) for q in range(3)]
    hx=45 if not X else 49; k.cap(hx-2,10,5.4,hx+1.4,12,5.2,8,'b'); k.cap(hx-3,7.4,3,hx+4.6,8.4,2.6,11,'b')
    for q in(0,5): k.poly([(hx-2.4+q,10.4),(hx+.6+q,10.8),(hx+.2+q,12.8),(hx-2.2+q,12.4)],'Y')
    k.line([(hx-2,15.6),(hx+4,15.6)],'a',1.2)
    for x,y,rr in((24,14.4,4.2),(29,12.8,3.4),(20,17,2.8),(hx-2,5.4,2.6),(hx+1,5,2.2)): k.ball(x,y,rr,13,'g')
    for x,y in((23,12),(29,10.6)): ch(k,[(x,y,1),(x-1.4,y-4,.3)],13,'g')
    k.ball(39,27,4.8,12,'d'); k.ell(39,27,3,3,'R'); k.ell(39,27,1.5,1.5,'W')
    for p in([(44,24),(48,20),(47,17)],[(35,30),(30,33),(31,38)],[(43,31),(46,36),(43,41)],[(34,23),(30,20)]): k.line(p,'R',1.1)
    for p in([(28,26),(33,25),(35,21)],[(46,29),(50,27)],[(34,36),(38,38),(37,43)],[(29,44),(33,45)],[(22,24),(25,27)]): k.line(p,'a',1.1)
    return k.render(W,H)
def flame(po):
    k=K(); X=po=='X'; s={'S':0,'A':2,'B':-2,'X':-4}[po]; cx=38
    for m,z,f in(('b',0,1),('m',9,.72),('g',18,.44)):
        ch(k,[(cx-3-s*.8,52,2.4*f),(cx-1,44,8*f),(cx,34,13*f),(cx+1,24,12*f),(cx-1+s*.3,16+6*(1-f),8*f),(cx-5-s*.4,8+10*(1-f),4*f),(cx-3-s,2+14*(1-f),.5)],z,m)
    for m,z,f in(('b',1,1),('m',9,.6)):
        ch(k,[(cx-9,24,6*f),(cx-15-s*.4,15+3*(1-f),4*f),(cx-13-s,5+8*(1-f),.5)],z,m); ch(k,[(cx+9,23,6*f),(cx+13-s*.3,14+3*(1-f),4.4*f),(cx+10-s,4+8*(1-f),.5)],z,m)
        ch(k,[(cx-7,44,5*f),(cx-14+s*.3,48,3*f),(cx-20+s,46,.5)],z-1,m)
    arms=((cx-11,32,cx-18,37,cx-19,43),(cx+11,32,cx+18,36,cx+22,41)) if not X else ((cx-11,30,cx-18,27,cx-22,20),(cx+11,30,cx+20,28,cx+28,27))
    for n,(a,b,c,d,e,f) in enumerate(arms):
        ch(k,[(a,b,5),(c,d,4.4),(e,f,4)],10,'b'); ch(k,[(a,b,3),(c,d,2.6)],18,'m'); k.cap(c,d,4.6,(c+e)/2,(d+f)/2,5,20,'d'); k.ball(e,f,4.4,19,'m')
        dx,dy=(e-c),(f-d); L=math.hypot(dx,dy); dx,dy=dx/L,dy/L
        for q in(-3,0,3): k.cap(e-dy*q,f+dx*q,2,e+dx*7-dy*q*1.3,f+dy*7+dx*q*1.3,.4,19,'g' if q==0 else 'm')
        k.line([((c+e)/2-dy*3,(d+f)/2+dx*3),((c+e)/2+dy*3,(d+f)/2-dx*3)],'R',1.1)
    for q in(-1,1): ch(k,[(cx+q*5,15,2.6),(cx+q*10,10,2),(cx+q*10,4,.5)],26,'d')
    ex=cx+2
    for q in(-1,1): k.poly([(ex+q*1.6,25),(ex+q*7,21.6),(ex+q*6.6,26),(ex+q*3,27)],'N'); k.poly([(ex+q*3,24.8),(ex+q*6,23),(ex+q*5.6,25.4),(ex+q*3.6,26)],'W')
    k.poly([(ex-6,30),(ex,31.6),(ex+6,30),(ex+4,34.6),(ex,36),(ex-4,34.6)] if not X else [(ex-6,29),(ex,30),(ex+6,29),(ex+5,36),(ex,38.6),(ex-5,36)],'N')
    for q in(-4,-1.2,1.6): k.poly([(ex+q,30.8),(ex+q+2.4,30.8),(ex+q+1.2,33.2)],'W')
    return k.render(W,H)
B=lambda s:dict(zip('abcdef',s.split())); M=lambda s:dict(zip('ghij',s.split())); GG=lambda s:dict(zip('xyz',s.split())); DD=lambda s:dict(zip('qrst',s.split()))
def pal(b,m,g,d,o,Y,R): return {**B(b),**M(m),**GG(g),**DD(d),'o':o,'Y':Y,'R':R,'W':'#ffffff','N':'#140a10','P':'#e05a78'}
PALS=dict(
 golem=pal('#2e2a26 #4c463e #6e675a #928a78 #b4ac98 #dcd4c0','#4c463e #6e675a #928a78 #b4ac98','#2c5a24 #4c8a38 #84c05a','#2a2018 #4a3820 #7a5a28 #b08838','#15110e','#ffd860','#ffb030'),
 turtle=pal('#2a4220 #43682e #5f8a3e #84ac56 #acca78 #d8eaa4','#8a8450 #b4ac70 #d8d098 #f4eec4','#1e5a22 #3c9a36 #8ae05a','#3a2a14 #5c441e #84662e #b48e48','#0e180a','#ffe060','#c8ff8a'),
 hippo=pal('#1e2c58 #2e4680 #4468a8 #6490cc #90b8e8 #c8e4ff','#4a6aa0 #7a9ccc #a8c8ec #dcf0ff','#a03a70 #e870a8 #ffc0dc','#14502c #1e7a40 #38a85a #78d88a','#0a1026','#fff0a0','#8af4ff'),
 fire=pal('#5a0c08 #8a1a0c #b82c10 #e04418 #f86424 #ff8a3a','#d84a10 #ff7a1a #ff9c2c #ffbc48','#ffc83c #ffe880 #fffbe0','#1c1014 #30202a #4a3440 #6a5060','#3a0804','#ffffff','#ffb040'),
 lion=pal('#6a4410 #98661a #c48c28 #e8b23c #ffd460 #fff0a8','#5a2408 #8a3c10 #bc5a18 #e88428','#ffe890 #fff8c8 #ffffff','#3a2008 #5a3410 #7a4a18 #9a6424','#221004','#8af4ff','#fffbd0'),
 wolf=pal('#1a1030 #2a1c4a #3e2c68 #584488 #7a66aa #a894d0','#4a3a78 #6e5c9e #9a8ac4 #d0c4f0','#ff5a8a #ff9ab8 #ffe0ec','#100a20 #1c1234 #2c1e4c #40306a','#080414','#ff4a6a','#c88aff'),
 unicorn=pal('#8a84b4 #aca6d0 #ccc8e6 #e4e2f4 #f6f4fc #ffffff','#a0509a #d078c4 #f0a4e0 #ffd4f4','#b07818 #f0c040 #fff4a8','#8a84b4 #aca6d0 #ccc8e6 #ffffff','#3a3260','#ffffff','#ffe890'),
 eagle=dict(o='#0a2426',E='#12484a',F='#1e7470',G='#3aa89c',H='#8ae8d4',I='#a0d0c8',J='#dcf8f0',K='#ffffff',T='#e09a1c',U='#ffe070',y='#fff060',e='#103040',M='#b8fff0'))
FN=dict(golem=golem,turtle=turtle,hippo=hippo,fire=flame,lion=lion,wolf=wolf,unicorn=unicorn)
def frames(): return {n+p:f(p) for n,f in FN.items() for p in'SABX'}
if __name__=='__main__':
    F=frames(); json.dump(F,open('beasts.json','w')); z=5; im=Image.new('RGB',(W*z*4,H*z*7),'#38342f'); d=ImageDraw.Draw(im)
    for n,b in enumerate(FN):
        for m,p in enumerate('SABX'):
            for y,r in enumerate(F[b+p]):
                for x,c in enumerate(r):
                    if c!='.': X,Y=(x+m*W)*z,(y+n*H)*z; d.rectangle([X,Y,X+z-1,Y+z-1],fill=PALS[b][c])
    im.save('shots/r.png'); print(sum(len(r.rstrip('.')) for f in F.values() for r in f))
