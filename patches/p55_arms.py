# the bench press: real arms, in plate, from the shoulder to the bar, ten frames from his chest to straight
import math,json
import knightart as ka
from knightart import K,PW,PH,R,pauldron
t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:150]); t=t.replace(a,b)
N=10; Y0,Y1,HX=75,41,25.6
def ik(s,h,a,b,q):
    dx,dy=h[0]-s[0],h[1]-s[1]; d=min(a+b-.01,math.hypot(dx,dy)); u=(a*a-b*b+d*d)/(2*d); v=math.sqrt(max(0,a*a-u*u)); dx,dy=dx/d,dy/d
    return s[0]+dx*u-dy*v*q,s[1]+dy*u+dx*v*q
def arm(k,q,hy):
    s=(42+q*15.4,67); h=(42+q*HX,hy); e=max((ik(s,h,15.6,14.4,p) for p in(-1,1)),key=lambda e:(e[0]-42)*q+e[1]*1.15)
    # mail above the elbow, with a plate over it; the couter; the vambrace, and its gold cuff
    k.cap(s[0],s[1],5,e[0],e[1],4.4,11,'c'); mx,my=s[0]+(e[0]-s[0])*.35,s[1]+(e[1]-s[1])*.35; k.cap(mx,my,5,s[0]+(e[0]-s[0])*.75,s[1]+(e[1]-s[1])*.75,4.8,12,'s')
    k.cap(e[0],e[1],4.6,h[0],h[1],3.9,14,'s'); k.ball(e[0],e[1],5.6,16,'s'); k.ell(e[0],e[1],1.7,1.7,'y'); k.ell(e[0]-.5,e[1]-.5,.8,.8,'z')
    dx,dy=h[0]-e[0],h[1]-e[1]; l=math.hypot(dx,dy); dx,dy=dx/l,dy/l
    for f,c,w in((.42,'B',1.1),(.72,'y',1.8)): px,py=e[0]+dx*l*f,e[1]+dy*l*f; k.line([(px-dy*4.6,py+dx*4.6),(px+dy*4.6,py-dx*4.6)],c,w)
    k.ball(h[0],h[1]+.6,4.8,18,'s')
    pauldron(k,42+q*14.5,66,q,20)
def frame(n):
    k=K(); hy=Y0+(Y1-Y0)*n/(N-1); arm(k,-1,hy); arm(k,1,hy); return k.render()
def fist():
    "his fingers, over the bar: 11 by 8 pixels"
    k=K()
    k.cap(3.4,4.6,2.6,9.8,4.6,2.6,0,'s')
    for n in range(4): x=2.9+n*2.5; y=3.2+abs(n-1.5)*.5; k.cap(x,y,1.75,x,y+3,1.5,5,'s')
    for n in range(3): k.line([(4.2+n*2.5,3.4),(4.2+n*2.5,7.4)],'B',.7)
    return k.render(11,8)
F=[frame(n) for n in range(N)]; H=fist()
top=min(next(i for i,r in enumerate(f) if r.strip('.')) for f in F); bot=max(len(f)-next(i for i,r in enumerate(f[::-1]) if r.strip('.')) for f in F)
rows=lambda f:', '.join('"%s"'%(r.rstrip('.') or '.') for r in f)
art='  // the bench press: his arms as the bar goes up, then his fingers over it\n  let knArms = [\n%s\n  ]\n  let knFist = [%s]\n'%(',\n'.join('    [%s]'%rows(f[top:bot]) for f in F),rows(H))
rep('  let hdH1 = [\n',art+'  let hdH1 = [\n')
rep('        let by5 = bt + (23 - kLift * 14.5) * mpx\n','        let kFr = clamp(round(kLift * %d), 0, %d)\n        let by5 = bt + (%.3f - kFr * %.4f) * mpx\n'%(N-1,N-1,Y0/3-2.667,(Y0-Y1)/3/(N-1)))
i=t.index('        for sd in [-1, 1] {\n          let el = [benchX + sd * (12.5'); j=t.index('        path([[bx5 - 25 * bs * mpx',i)
t=t[:i]+'        sprite(knArms[kFr], bx5 - 14 * mpx, bt - 2.667 * mpx + %d * hdPx, hdPx, palette: hdPal)\n'%top+t[j:]
i=t.index('          // his gauntlets round it\n'); j=t.index('        }\n',i)
t=t[:i]+'          // his fingers round it\n          sprite(knFist, bx5 + sd * %.3f * mpx - 5.5 * hdPx, by5 + dip * 0.2 * mpx - 3.8 * hdPx, hdPx, palette: hdPal)\n'%(HX/3)+t[j:]
open('w90.owl','w').write(t)
if __name__=='__main__':
    from PIL import Image
    P=dict(ka.PAL); kn=json.load(open('knight.json'))['FN']; z=5; im=Image.new('RGB',(PW*z*5,PH*z*2),'#7a2030')
    for n in range(N):
        for rw,ox,oy in((kn,0,0),(F[n],0,0),(H,42/R-HX/R-5.5,(Y0+(Y1-Y0)*n/(N-1))/R-3.8),(H,42/R+HX/R-5.5,(Y0+(Y1-Y0)*n/(N-1))/R-3.8)):
            for y,r in enumerate(rw):
                for x,c in enumerate(r):
                    if c!='.': X,Y=int((x+ox+n%5*PW)*z),int((y+oy+n//5*PH)*z); im.paste(tuple(int(P[c][i:i+2],16) for i in(1,3,5)),(X,Y,X+z,Y+z))
    im.save('shots/r.png'); print(sum(len(r.rstrip('.')) for f in F for r in f),top,bot)
