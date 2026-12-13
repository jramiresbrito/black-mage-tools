# the HD Knight. Units: 3 to one old art pixel; the old 24x32 box sits at (6,8)..(78,104). Facing right.
import math,json,sys
from PIL import Image, ImageDraw
W,H,R,SS=84,104,1.2,3
PW,PH=int(W/R),int(round(H/R))
def norm(v):
    n=math.sqrt(sum(a*a for a in v)) or 1; return tuple(a/n for a in v)
L=norm((-.45,-.7,.56)); HV=norm((L[0],L[1],L[2]+1))
RAMP={'s':'ABCDEFG','r':'rstuv','k':'hijk','g':'xyz','l':'lmn','d':'qp','c':'abcd'}
GL={'s':(.06,.68,.5,20),'r':(.1,.8,.08,6),'k':(.34,.66,.05,6),'g':(.1,.7,.7,12),'l':(.1,.75,.2,8),'d':(.1,.6,.3,10),'c':(.1,.7,.35,9)}
class K:
    def __init__(s): s.c=[]; s.o=[]
    def cap(s,x0,y0,r0,x1,y1,r1,z,m): s.c.append((x0,y0,r0,x1,y1,r1,z,m))
    def ball(s,x,y,r,z,m): s.cap(x,y,r,x,y,r,z,m)
    def poly(s,pts,ch): s.o.append(('p',pts,ch,0))
    def line(s,pts,ch,w=1.2): s.o.append(('l',pts,ch,w))
    def ell(s,x,y,a,b,ch): s.o.append(('p',[(x+a*math.cos(i/24*6.2832),y+b*math.sin(i/24*6.2832)) for i in range(24)],ch,0))
    def render(s,pw=PW,ph=PH):
        sub={}
        for j in range(ph*SS):
            for i in range(pw*SS):
                x,y=(i+.5)/SS*R,(j+.5)/SS*R; hs=[]
                for (x0,y0,r0,x1,y1,r1,z,m) in s.c:
                    if x<min(x0-r0,x1-r1) or x>max(x0+r0,x1+r1) or y<min(y0-r0,y1-r1) or y>max(y0+r0,y1+r1): continue
                    dx,dy=x1-x0,y1-y0; t=max(0,min(1,((x-x0)*dx+(y-y0)*dy)/(dx*dx+dy*dy+1e-9)))
                    r=r0+(r1-r0)*t; ex,ey=x-x0-dx*t,y-y0-dy*t; d2=ex*ex+ey*ey
                    if d2<r*r: h=math.sqrt(r*r-d2); hs.append((z+h,ex/r,ey/r,h/r,m,z))
                if not hs: continue
                top=max(hs); n=[0,0,0]
                for q in hs:
                    if q[4]!=top[4] or abs(q[5]-top[5])>1.5: continue
                    w=math.exp((q[0]-top[0])*1.3)
                    for k in range(3): n[k]+=q[k+1]*w
                n=norm(n); df=max(0,sum(a*b for a,b in zip(n,L))); sp=max(0,sum(a*b for a,b in zip(n,HV)))
                rim=max(0,n[0]*.7+n[1]*-.2)*max(0,1-n[2])**2
                sub.setdefault((i//SS,j//SS),[]).append((top[4],df,sp,rim,top[0]))
        out=[['.']*pw for _ in range(ph)]; hgt={}; mat={}
        for (i,j),v in sub.items():
            if len(v)*2<SS*SS: continue
            ms=[q[0] for q in v]; m=max(ms,key=ms.count); vv=[q for q in v if q[0]==m]; k=len(vv)
            df,sp,rim,h=(sum(q[c] for q in vv)/k for c in (1,2,3,4)); a,b,c,e=GL[m]
            t=a+b*df+c*sp**e+(.4*rim if m in'sg' else 0); rp=RAMP[m]; out[j][i]=rp[max(0,min(len(rp)-1,int(t*len(rp))))]; hgt[i,j]=h; mat[i,j]=m
        # a dark seam wherever one part stands clear of the one behind it
        seam={q:v[0] for q,v in RAMP.items()}
        for (i,j),h in hgt.items():
            if any(hgt.get((i+a,j+b),h)-h>3.4 for a,b in((1,0),(-1,0),(0,1),(0,-1))): out[j][i]=seam[mat[i,j]]
        f=4/R; im=Image.new('L',(pw*4,ph*4)); d=ImageDraw.Draw(im)
        for kind,pts,ch,w in s.o:
            im.paste(0,(0,0,pw*4,ph*4)); q=[(a*f,b*f) for a,b in pts]
            if kind=='p': d.polygon(q,fill=255)
            else: d.line(q,fill=255,width=max(3,int(w*f)),joint='curve')
            g=im.resize((pw,ph),Image.BOX)
            for y in range(ph):
                for x in range(pw):
                    if g.getpixel((x,y))>110 and (out[y][x]!='.' or kind=='p'): out[y][x]=ch
        base=[r[:] for r in out]
        for y in range(ph):
            for x in range(pw):
                if base[y][x]=='.' and any(0<=x+a<pw and 0<=y+b<ph and base[y+b][x+a]!='.' for a,b in((1,0),(-1,0),(0,1),(0,-1))): out[y][x]='o'
        return [''.join(r) for r in out]
# ---- parts
def plume(k,x,y,back=0,z=4):
    k.cap(x,y+1,2.4,x-3,y-5,3.4,z,'r'); k.cap(x-3,y-5,3.8,x-11,y-8,5,z,'r'); k.cap(x-11,y-8,5,x-20,y-3,4.2,z,'r'); k.cap(x-20,y-3,4.2,x-24,y+6,2,z,'r')
    for q in (0,3): k.line([(x-4,y-5+q),(x-11,y-9+q),(x-19,y-4+q),(x-22,y+2+q)],'v' if q==0 else 's',1)
def helm(k,x,y,view='front'):
    k.cap(x,y-3,17.5,x,y+3,17,10,'s'); k.cap(x,y-12,9,x,y-15,6,12,'s')
    if view=='back':
        k.cap(x-13,y+14,4,x+13,y+14,4,14,'s')
        k.line([(x,y-20),(x,y+10)],'y',1.6); k.line([(x-14,y+10),(x,y+12.5),(x+14,y+10)],'y',1.3)
        for q in (-9,9): k.ell(x+q,y+3,1,1,'B')
        return
    f=0 if view=='front' else 4.5; rx=12.4 if f==0 else 11.4
    fx,fy=x+f,y+6.5
    k.poly([(fx-rx-1.4,fy-7),(fx-rx+1,fy-9),(fx+rx-1,fy-9),(fx+rx+1.4,fy-7),(fx+rx+.6,fy+5),(fx+rx-4,fy+11),(fx,fy+13),(fx-rx+4,fy+11),(fx-rx-.6,fy+5)],'A')
    k.poly([(fx-rx,fy-6.5),(fx+rx,fy-6.5),(fx+rx-.4,fy+4.5),(fx+rx-4.6,fy+9.6),(fx,fy+11.4),(fx-rx+4.6,fy+9.6),(fx-rx+.4,fy+4.5)],'j')
    k.poly([(fx-rx,fy-6.5),(fx+rx,fy-6.5),(fx+rx,fy-3.6),(fx-rx,fy-3.6)],'h')           # under the visor
    k.poly([(fx-rx+.4,fy-3.6),(fx-rx+3,fy-3.6),(fx-rx+3,fy+6),(fx-rx+.8,fy+4.5)],'i')
    k.poly([(fx-5,fy-3.4),(fx+5,fy-3.4),(fx+4,fy-.6),(fx-4,fy-.6)],'k')
    k.poly([(fx-rx+3.4,fy+8.4),(fx+rx-3.4,fy+8.4),(fx,fy+11.6)],'i')
    for q in (-1,1):
        ex=fx+q*(6.3 if f==0 else 5.3)+f*.3
        k.poly([(ex-2.5,fy-1.6),(ex+2.5,fy-1.6),(ex+2.5,fy+5),(ex-2.5,fy+5)],'e'); k.poly([(ex-1.9,fy-1.2),(ex-.1,fy-1.2),(ex-.1,fy+1),(ex-1.9,fy+1)],'w'); k.poly([(ex-2.5,fy+3.4),(ex+2.5,fy+3.4),(ex+2.5,fy+5),(ex-2.5,fy+5)],'f')
        k.line([(ex-q*2.6,fy-2.3),(ex+q*3,fy-4.4)],'l',1.6)
        k.poly([(ex+q*1.6-2.2,fy+6),(ex+q*1.6+2.2,fy+6),(ex+q*1.6+2.2,fy+7.6),(ex+q*1.6-2.2,fy+7.6)],'J')
    k.line([(fx-1.8,fy+8.4),(fx+1.8,fy+8.4)],'h',1.1)
    # the raised visor, its slits, the gold brow and ridge
    k.poly([(fx-rx-2.6,fy-12.5),(fx-6,fy-15.5),(fx+6,fy-15.5),(fx+rx+2.6,fy-12.5),(fx+rx+2.2,fy-6.6),(fx-rx-2.2,fy-6.6)],'D')
    k.poly([(fx-rx-1.6,fy-12),(fx-6,fy-14.8),(fx+5,fy-14.8),(fx+2,fy-12.4),(fx-rx-1,fy-10)],'F')
    k.poly([(fx+3,fy-12),(fx+rx+2,fy-12),(fx+rx+2,fy-8),(fx+5,fy-8)],'C')
    k.line([(fx-rx-2.4,fy-7.2),(fx+rx+2.4,fy-7.2)],'y',1.6); k.line([(fx-rx-2,fy-8),(fx-2,fy-8)],'z',.9)
    for q in (-7,-2.4,2.4,7): k.line([(fx+q,fy-12.6),(fx+q,fy-9.8)],'A',1.1)
    k.line([(x+f*.6,y-21),(fx,fy-15.5)],'y',2)
    for q in ((-1,1) if f==0 else (-1,)): k.ell(fx+q*(rx+2.6),fy-8,2.6,2.6,'x'); k.ell(fx+q*(rx+2.6)-.4,fy-8.4,1.5,1.5,'z')
    # cheek guards
    k.poly([(fx-rx-1.4,fy+1),(fx-rx+2.2,fy+4.5),(fx-rx+4.8,fy+11),(fx-rx+.8,fy+11.5),(fx-rx-2.6,fy+6)],'D'); k.line([(fx-rx+1.6,fy+4),(fx-rx+4.6,fy+10.6)],'F',1)
    k.poly([(fx+rx+1.4,fy+1),(fx+rx-2.2,fy+4.5),(fx+rx-4.8,fy+11),(fx+rx-.8,fy+11.5),(fx+rx+2,fy+6)],'C'); k.line([(fx+rx-1.6,fy+4),(fx+rx-4.6,fy+10.6)],'E',1)
def leg(k,hx,hy,fx,fy,z,side):
    mx,my=(hx+fx)/2+(1.6 if side else 0),(hy+fy)/2-1
    k.cap(hx,hy,5.4,mx,my,4.6,z,'c'); k.cap(mx,my+1,4.5,fx,fy-4,4,z+1,'s')
    if side: k.cap(fx-.5,fy-2.6,3.6,fx+5,fy-2,3,z+1.5,'s')
    else: k.cap(fx-.6,fy-3,4.2,fx+(-1 if hx<42 else 1),fy-2.2,4,z+2,'s')
    k.ball(mx,my,3.6,z+4,'g' if z>-3 else 's')
def torso(k,x,y,view):
    w=6 if view!='side' else 3.4
    k.cap(x-w,y,9,x+w,y,9,0,'s'); k.cap(x-w*.5,y+7,8.2,x+w*.5,y+7,8.2,0,'c')
    if view=='back': return
    # tassets, the tabard with its cross, the belt
    for q in (-1,1): k.cap(x+q*(w+2),y+12,4.6,x+q*(w+4.4),y+19,4,2,'s')
    k.cap(x,y+6,5.2,x,y+20,5.8,5,'r'); k.cap(x-w-4.5,y+10.5,2.6,x+w+4.5,y+10.5,2.6,9,'l'); k.ball(x,y+10.5,3.4,10,'g')
    f=2 if view=='side' else 0
    if EMBLEM=='sun':
        # the Paladin's: a gold sun, its rays round a bright disc
        cx,cy=x+f,y+18
        for a in range(8): ca,sa=math.cos(a*math.pi/4),math.sin(a*math.pi/4); k.line([(cx+ca*3.2,cy+sa*3.2),(cx+ca*(5 if a%2==0 else 4.3),cy+sa*(5 if a%2==0 else 4.3))],'y',1.1)
        k.ell(cx,cy,2.4,2.4,'y'); k.ell(cx-.5,cy-.5,1.1,1.1,'z')
    else: k.line([(x+f,y+14),(x+f,y+23)],'y',1.6); k.line([(x+f-3,y+17),(x+f+3,y+17)],'y',1.5)
    k.line([(x-w-6,y-3),(x-3+f,y+2),(x+f,y+4),(x+3+f,y+2),(x+w+6,y-3)],'y',1.3); k.line([(x+f,y-4),(x+f,y+5)],'G',1)
def pauldron(k,x,y,q,z=9):
    k.ball(x,y,7.6,z,'s'); k.cap(x+q*1.6,y+4.6,5.6,x+q*2.2,y+6,5,z-1.6,'s')
    k.line([(x-6.4,y+3),(x,y+5.6),(x+6.4,y+3)],'y',1.3); k.ell(x,y-1,1.5,1.5,'z')
def shieldarm(k,x,y): k.cap(x,y+2,4.4,x-3,y+10,4,5,'c'); k.cap(x-3,y+10,4.2,x-1.5,y+16,4,6,'s'); k.ball(x-1,y+17.6,4,7,'l')
def cape(k,x,y,view,sway=0):
    if view=='side':
        k.cap(x-2,y,8,x-12-sway,y+26,6,-9,'r'); k.cap(x-4,y,8,x-4-sway*.5,y+25,7,-10,'r')
    else:
        for q in (-1,0,1): k.cap(x+q*9,y,7,x+q*12.5+sway*.4,y+27,6.4,-10 if view=='front' else 6,'r')
def front(step=0,arms=True):
    k=K(); by=-1.2 if step else 0
    cape(k,42,64+by,'front',step*3)
    leg(k,36.4,82,35,101.6,-1,False) if step<=0 else leg(k,36.4,81,35.6,96.5,-1,False)
    leg(k,47.6,82 if step>=0 else 81,49 if step>=0 else 48.4,101.6 if step>=0 else 96.5,-1,False)
    torso(k,42,69+by,'front')
    if arms: shieldarm(k,27.5,66+by)
    pauldron(k,27.5,66+by,-1); pauldron(k,56.5,66+by,1); plume(k,42,24+by); helm(k,42,43+by); return k.render()
def back(step=0):
    k=K(); by=-1.2 if step else 0
    leg(k,36.4,82,35,101.6 if step<=0 else 97,-1,False); leg(k,47.6,82,49,101.6 if step>=0 else 97,-1,False)
    torso(k,42,69+by,'back'); cape(k,42,64+by,'back',step*3); pauldron(k,27.5,66+by,-1); pauldron(k,56.5,66+by,1)
    k.line([(33,70+by),(31,92)],'r',1.4); k.line([(42,72+by),(42,95)],'r',1.4); k.line([(51,70+by),(53,92)],'r',1.4); k.line([(24,94),(33,97),(42,98),(51,97),(60,94)],'y',1.4)
    if EMBLEM=='sun':
        for a in range(12): ca,sa=math.cos(a*math.pi/6),math.sin(a*math.pi/6); k.line([(42+ca*5.6,80+by+sa*6.4),(42+ca*(8 if a%2==0 else 7),80+by+sa*(9 if a%2==0 else 7.8))],'y',1.1)
    k.ell(42,80+by,4.6,5.4,'y'); k.ell(42,80+by,3,3.8,'s')
    helm(k,42,43+by,'back'); plume(k,42,25+by,z=30); return k.render()
def side(p=None,lunge=0):
    k=K(); dx=4*lunge; by=0
    if p is None: ft=[(44+12*lunge,101.6),(38-12*lunge,101.6)]; by=3*abs(lunge)
    else:
        ft=[(41+9*math.cos(6.2832*(p+o)),101.6-max(0,math.sin(6.2832*(p+o)))*6) for o in(0,.5)]; by=-1.4 if p in(.25,.75) else 0
    cape(k,36+dx,64+by,'side',4+6*abs(lunge)+(2 if p in(.25,.75) else 0))
    leg(k,42.5+dx*.5,82+by,ft[1][0],ft[1][1],-6,True); leg(k,40.5+dx*.5,82+by,ft[0][0],ft[0][1],-1,True)
    torso(k,41+dx,69+by,'side'); shieldarm(k,31+dx,67+by); pauldron(k,31+dx,66+by,-1); pauldron(k,52+dx,67+by,1,5)
    plume(k,40+dx*1.3,24+by); helm(k,41+dx*1.3,43+by,'side'); return k.render()
def sit():
    k=K(); by=9; cape(k,42,64+by,'front')
    for q in(-1,1): k.cap(42+q*6,92,5.6,42+q*17,95,5,4,'c'); k.ball(42+q*18,95,4.6,9,'g'); k.cap(42+q*16,97,4.6,42+q*3,100,4,8,'s')
    torso(k,42,69+by,'front'); shieldarm(k,27.5,66+by); pauldron(k,27.5,66+by,-1); pauldron(k,56.5,66+by,1); plume(k,42,24+by); helm(k,42,43+by); return k.render()
def shield(kind):
    k=K(); pw,ph=22,27
    pts=[(2,3),(13,1.4),(24,3),(24,16),(20,24),(13,30.4),(6,24),(2,16)]
    k.c=[(13,10,11,13,10,11,0,'l'if kind==1 else's'),(13,10,11,13,20,9,0,'l'if kind==1 else's')]
    inn=[(13+(x-13)*.8,15+(y-15)*.8) for x,y in pts]
    if kind==1:
        k.poly(pts,'B'); k.poly(inn,'m')
        for x in(8.5,13,17.5): k.line([(x,5),(x,25)],'l',1.2)
        k.line([(6,6),(6,16)],'n',1.2); k.line([(10.6,5),(10.6,24)],'n',1); k.line([(3.4,4),(13,2.6),(22.6,4)],'E',1.2); k.ell(13,14,4,4,'C'); k.ell(12.4,13.4,2.2,2.2,'F')
    else:
        k.poly(pts,'y'); k.line([(3,4),(13,2.4),(23,4)],'z',1.2); k.poly(inn,'D'); k.poly([(p if p[0]<=13 else (13,p[1])) for p in inn],'F')
        k.poly([(11,4),(15,4),(15,26),(13,27),(11,26)],'t'); k.poly([(4,10),(22,10),(22,14),(4,14)],'t'); k.line([(11.4,5),(11.4,25)],'u',1); k.ell(13,12,3,3,'y'); k.ell(12.5,11.5,1.6,1.6,'z')
    return k.render(pw,ph)
EMBLEM='cross'   # the tabard's: 'cross' (the Knight), 'sun' (the Paladin)
PAL=dict(o='#0a0812',A='#1c2030',B='#363c50',C='#555d74',D='#7c869e',E='#a2acc0',F='#c8d0de',G='#f4f8ff',r='#4a0c18',s='#7a1420',t='#a8202c',u='#cc3438',v='#ec5c54',h='#a06848',i='#d09a70',j='#f0c498',k='#ffdcb4',J='#ee9c80',x='#7a5218',y='#d8a032',z='#ffe288',l='#3a2214',m='#6a4226',n='#946238',q='#14121c',p='#2c2a38',a='#22242e',b='#3c404e',c='#5c6272',d='#868c9c',e='#1a1220',f='#5a4468',w='#ffffff')
def frames():
    return dict(F=front(),FW=front(1),FX=front(-1),FN=front(0,False),B=back(),BW=back(1),BX=back(-1),S0=side(0),S1=side(.25),S2=side(.5),S3=side(.75),L=side(None,1),U=side(None,-.5),T=sit(),H1=shield(1),H2=shield(2))
if __name__=='__main__':
    F=frames(); json.dump(F,open('knight.json','w'))
    z=5; im=Image.new('RGB',(PW*z*5,PH*z*2+150),'#38342f'); d=ImageDraw.Draw(im)
    for n,key in enumerate(['F','FW','B','S0','S1','S2','L','U','T','FN','H1','H2']):
        ox,oy=(n%5*PW*z,n//5*PH*z)
        for y,r in enumerate(F[key]):
            for x,c in enumerate(r):
                if c!='.': X,Y=x*z+ox,y*z+oy; d.rectangle([X,Y,X+z-1,Y+z-1],fill=PAL[c])
    im.save('shots/r.png'); print(PW,PH,sum(len(r.rstrip('.'))+8 for f in F.values() for r in f))
