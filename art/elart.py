# the mage's eight elements in fine pixels: each flies in four frames, to the right, and has an icon
import math,random
from PIL import Image,ImageDraw
N,S=26,8
ELS=['fire','ice','bolt','water','wind','rock','dark','holy']
RAMP=dict(fire=['#4a0c08','#a82010','#e8541a','#ff9a2a','#ffd860','#fffbe0'],ice=['#0e2a54','#2464a8','#4aa4e0','#8ae0ff','#c8f6ff','#ffffff'],bolt=['#4a3008','#a87410','#f0b420','#ffe040','#fff6a0','#ffffff'],
 water=['#081c54','#1440a0','#2a74e0','#4a9aff','#9ad0ff','#f0fbff'],wind=['#0e4a44','#2a8a7c','#5ac4ac','#8ee8d0','#c8fff0','#ffffff'],rock=['#1c1610','#443828','#6e5e48','#988468','#c0ae90','#e6dcc4'],
 dark=['#08040e','#1c0c34','#42206e','#7038b4','#a86ae0','#f0d8ff'],holy=['#6a4a10','#c08a20','#f0c850','#ffe890','#fff8d8','#ffffff'])
def hx(c): return tuple(int(c[i:i+2],16) for i in(1,3,5))
class P:
    def __init__(s,el): s.im=Image.new('RGBA',(N*S,N*S)); s.d=ImageDraw.Draw(s.im); s.r=[hx(c)+(255,) for c in RAMP[el]]
    def pt(s,p): return [(13+a)*S if i==0 else (13+a)*S for i,a in enumerate(p)]
    def poly(s,pts,c): s.d.polygon([tuple(s.pt(p)) for p in pts],fill=s.r[c])
    def line(s,pts,c,w): s.d.line([tuple(s.pt(p)) for p in pts],fill=s.r[c],width=int(w*S),joint='curve')
    def ball(s,x,y,r,c): a,b=s.pt((x-r,y-r)); e,f=s.pt((x+r,y+r)); s.d.ellipse([a,b,e,f],fill=s.r[c])
    def orb(s,x,y,r,cs):
        for n,c in enumerate(cs): k=n/len(cs); s.ball(x-r*.34*k,y-r*.38*k,r*(1-k*.86),c)
    def done(s):
        sm=s.im.resize((N,N),Image.BOX); o=Image.new('RGBA',(N,N))
        for y in range(N):
            for x in range(N):
                q=sm.getpixel((x,y))
                if q[3]>110: o.putpixel((x,y),min(s.r,key=lambda c:sum((a-b)**2 for a,b in zip(c,q))))
        ol=o.copy(); dk=tuple(int(v*.45) for v in s.r[0][:3])+(255,)
        for y in range(N):
            for x in range(N):
                if o.getpixel((x,y))[3]==0 and any(0<=x+a<N and 0<=y+b<N and o.getpixel((x+a,y+b))[3] for a,b in((1,0),(-1,0),(0,1),(0,-1))): ol.putpixel((x,y),dk)
        return ol
def rot(p,a): c,s=math.cos(a),math.sin(a); return p[0]*c-p[1]*s,p[0]*s+p[1]*c
def star(p,r,w,a,c,cx=0,cy=0):
    q=[]
    for k in range(8): rr=r if k%2==0 else w; x,y=rot((rr,0),a+k*math.pi/4); q.append((cx+x,cy+y))
    p.poly(q,c)
def flame(p,sc,j,c,dx=0,dy=0): p.poly([(dx+x*sc,dy+y*sc) for x,y in[(0,10),(6,8),(8,3),(7,-2),(4.4,1),(4.6+j,-6),(.6-j,-12),(-1,-6.4),(-4.4+j,-9),(-4,-3),(-7.6,-1),(-8,4),(-5,8.6)]],c)
def crystal(p,x,y,L,w,a,sh=0):
    f=lambda u,v:(x+rot((u,v),a)[0],y+rot((u,v),a)[1])
    p.poly([f(L,0),f(L*.4,-w),f(-L*.7,-w*.8),f(-L,0),f(-L*.7,w*.8),f(L*.4,w)],2); p.poly([f(L,0),f(L*.4,-w),f(-L*.7,-w*.8),f(-L,0)],3); p.poly([f(L,0),f(L*.4,w),f(-L*.7,w*.8),f(-L,0),f(-L*.6,w*.25),f(L*.4,w*.25)],1)
    p.poly([f(L*.8,-w*.1),f(L*.36,-w*.75),f(-L*.6,-w*.55),f(-L*.6,-w*.2),f(L*.34,-w*.25)],4); u=-L*.5+L*sh; p.poly([f(u,-w*.8),f(u+L*.22,-w*.8),f(u+L*.1,w*.2),f(u-L*.12,w*.2)],5)
def art(el,n):
    p=P(el); ic=n==4; t=0 if ic else n; rnd=random.Random(el+str(n))
    if el=='fire': flame(p,1.08,.4,1); flame(p,.86,-.3,2,0,1.2); flame(p,.62,.3,3,0,3); flame(p,.42,0,4,0,4.6); p.ball(0,6.6,2,5)
    elif el=='ice':
        for a in range(3):
            q=a*math.pi/3+math.pi/6+t*math.pi/12; u=rot((11,0),q); p.line([(-u[0],-u[1]),u],3,2.4)
            for s in(-1,1):
                for m in(-1,1): b=rot((7*m,0),q); e=rot((10*m,3.6*s),q); p.line([b,e],2,1.7)
        p.ball(0,0,3.6,4); p.ball(-.6,-.6,1.7,5)
    elif el=='bolt':
        if ic: p.poly([(2,-12),(-7,1.6),(-1,1.6),(-4,12),(7,-2.6),(1,-2.6),(5.4,-12)],2); p.poly([(2.4,-11),(-5,.6),(.6,.6),(-2,8),(4,-1.6),(-1,-1.6),(3,-11)],4)
        else:
            for k in range(7):
                a=k*.9+t*.5+rnd.random()*.5; q=[(0,0)]
                for m in(5,8.4,12): q.append(rot((m,(rnd.random()-.5)*5),a))
                p.line(q,2,1.7); p.line(q[:3],4,1)
            p.orb(0,0,6,[2,3,4,5])
    elif el=='water':
        if ic: p.poly([(0,-12),(4,-5),(7.4,1),(0,6),(-7.4,1),(-4,-5)],2); p.orb(0,3.4,7.8,[1,2,3,3]); p.poly([(0,-11),(2,-5),(0,0),(-3,-3)],3); p.line([(-4.4,2),(-4,5.4),(-1.6,8)],4,1.4); p.ball(-2.6,-1,1.4,5)
        else:
            w=math.sin(t*1.57); p.poly([(-12,-3+w*2),(-6,-6),(2,-7.4),(2,7.4),(-5,6.4),(-11,4-w*2),(-7,1)],1); p.orb(2,0,8.2,[1,2,3,3,4]); p.poly([(-6,1+w),(-2,-1.6-w),(2,1+w),(6,-1.4-w),(9,1),(8,3),(5,1.6),(2,3.6),(-2,1.4),(-6,3.4)],4); p.ball(-.6,-4,1.6,5); p.ball(-10,7-t,1.5,3); p.ball(-11.4,-6+t,1.1,4)
    elif el=='wind':
        for k in range(3):
            a0=k*2.094+t*.5236; pts=[(r:=3+9*m/14,rot((r,0),a0+m*.16)) for m in range(15)]; q=[b for _,b in pts]; p.line(q,1,3.4)
            p.line(q,3,2.2); p.line(q[4:12],5,1)
        p.ball(0,0,2.6,4)
    elif el=='rock':
        a=t*math.pi/2; V=[(10.6,1.6),(7,8.4),(-.4,10.4),(-7.6,7),(-10.6,-.6),(-7.4,-8),(0,-10.4),(7.8,-6.8)]; V=[rot(v,a) for v in V]; C=[rot(v,a) for v in[(2,-2.4),(-2.6,1.6)]]
        for k in range(8):
            u,v=V[k],V[(k+1)%8]; m=((u[0]+v[0])/2,(u[1]+v[1])/2); l=(-m[0]*.6-m[1]*.8)/10; p.poly([u,v,(C[0][0]*.3,C[0][1]*.3)],max(1,min(5,int(2.6+l*2.2))))
        I=[(v[0]*.52-1,v[1]*.52-1.2) for v in V]; p.poly(I,3); p.poly([I[k] for k in range(8) if I[k][0]+I[k][1]<1],4); p.line([rot((-2,6),a),rot((1,1),a),rot((6,2),a)],0,1); p.line([rot((-6,-3),a),rot((-2,-4),a),rot((0,-7),a)],1,1)
    elif el=='dark':
        for k in range(4):
            a0=k*1.571+t*.393; q=[rot((5+7*m/10,0),a0-m*.13) for m in range(11)]; p.line(q,2,3.2); p.line(q[:8],3,1.6)
        p.ball(0,0,8.2,4); p.ball(0,0,7.2,2); p.ball(.4,.4,6.2,0); p.line([rot((4.6,0),3.6+m*.12) for m in range(10)],3,1.2); p.ball(-2.4,-2.6,1.1,5)
    else:
        a=0; star(p,[12.4,11,9.6,11][t],2.6,a,2); star(p,7.4,2.6,a+math.pi/4,3); star(p,10,2,a,4); p.orb(0,0,4.4,[3,4,5]); star(p,6.4,1.2,a,5)
    return p.done()
if __name__=='__main__':
    z=7; im=Image.new('RGBA',(N*8,N*5),'#38342fff')
    for i,e in enumerate(ELS):
        for n in range(5): im.alpha_composite(art(e,n),(i*N,n*N))
    im.convert('RGB').resize((im.width*z,im.height*z),Image.NEAREST).save('shots/r.png')
