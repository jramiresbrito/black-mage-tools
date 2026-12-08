# HD mage, Archer and Druid: heads and bodies apart, in letters that the game colors from what he wears.
import math,json
import knightart as ka
from knightart import K,R,W,H,PW,PH
from PIL import Image, ImageDraw
ka.RAMP.update({'r':'CDEFG','h':'UVWXY','k':'hijk','g':'xyz','l':'lmn','v':'PQ'})
ka.RAMP['p']='qp'; ka.GL['p']=(.25,.8,.1,6)
ka.GL.update({'r':(.08,.86,.1,8),'h':(.08,.86,.14,8),'v':(.1,.8,.1,6)})
import types
src=open('knightart.py').read()
# ---- heads (face middle at 42,49)
def face(k,f=0):
    x,y=42+f,49; k.cap(42+f*.4,y-2,14.5,42+f*.4,y+1,14,6,'k')
    for q in(-1,1):
        ex=x+q*(6.2 if f==0 else 5.2)+f*.2
        k.poly([(ex-2.5,y-2.6),(ex+2.5,y-2.6),(ex+2.5,y+4.6),(ex-2.5,y+4.6)],'e'); k.poly([(ex-1.9,y-2),(ex,y-2),(ex,y+.6),(ex-1.9,y+.6)],'w'); k.poly([(ex-2.5,y+3),(ex+2.5,y+3),(ex+2.5,y+4.6),(ex-2.5,y+4.6)],'f')
        k.line([(ex-q*2.4,y-4.2),(ex+q*2.8,y-5.2)],'b',1.5)
        k.poly([(ex+q*1.8-2.2,y+6),(ex+q*1.8+2.2,y+6),(ex+q*1.8+2.2,y+7.6),(ex+q*1.8-2.2,y+7.6)],'J')
    k.line([(x-1.6,y+8),(x+1.6,y+8)],'h',1.1)
def head(kind,view):
    k=K(); f={'F':0,'S':4.5 if kind in('hat','red') else 2.6,'B':0}[view]
    if kind=='hat':
        if view!='B': face(k,f)
        else: k.cap(42,47,14.5,42,50,14,6,'k')
        # the brim, then the crooked cone with its band
        k.cap(42-18,42,4.4,42+18,42,4.4,16,'h'); k.cap(42-25,43.5,2.2,42+25,43.5,2.2,15,'h'); k.cap(42-9,39,8,42+9,39,8,17,'h')
        s=-1 if view!='B' else 1
        k.cap(42,36,11.5,43,26,8,18,'h'); k.cap(43,26,8,44,17,5,18,'h'); k.cap(44,17,5,44+s*-5,10.5,3.4,18,'h'); k.cap(44+s*-5,10.5,3.2,44+s*-11,12.5,1.6,18,'h')
        k.line([(31,37.5),(36,39.6),(42,40.2),(48,39.6),(53,37.5)],'y',3); k.line([(31.5,36.4),(37,38.4),(42,39)],'z',1)
        if view!='B': k.poly([(39+f,36.6),(45+f,36.6),(45+f,42),(39+f,42)],'z'); k.poly([(40.6+f,38),(43.4+f,38),(43.4+f,40.6),(40.6+f,40.6)],'x')
        k.line([(38,31),(44,29)],'V',1.1); k.line([(39.4,23),(45,21)],'V',1.1); k.poly([(20,43),(28,45.4),(40,46.4),(52,45.4),(64,43),(56,47.6),(42,48.6),(28,47.6)],'U') if view=='B' else k.line([(20,45.4),(30,47),(42,47.6),(54,47),(64,45.4)],'U',1.2)
    elif kind=='red':
        if view!='B': face(k,f)
        k.cap(34,44,10,32,58,6,3,'l') if view!='S' else k.cap(30,44,9,27,58,6,3,'l')
        if view!='S': k.cap(50,44,10,52,58,6,3,'l')
        if view=='B': k.cap(42,46,15,42,56,12,8,'l')
        k.cap(42-21,39,3.6,42+21,39,3.6,16,'h'); k.cap(42-30,37.5,1.8,42+30,40.5,1.8,15,'h'); k.cap(36,33,8.6,48,32,8.6,17,'h'); k.cap(37,29,6,48,29,6.4,18,'h')
        k.line([(29,36.5),(42,38.4),(55,36)],'y',2.2)
        k.cap(52,34,2.2,44,20,4.4,21,'p'); k.cap(44,20,4.4,32,13,4,21,'p'); k.cap(32,13,4,23,17,2,21,'p')
        k.line([(51,33),(44,21),(33,14),(25,16)],'q',1.1)
    else:
        cowl=kind=='cowl'
        if view!='B': face(k,f)
        # the hood round his face
        k.cap(42-f*.8,40,17.4,42-f*.8,48,17,-1,'h'); k.cap(42-f*.8,30,9,38-f,25,6,0,'h')
        if cowl: k.cap(38-f,25,6,29-f,22,3.4,0,'h'); k.cap(29-f,22,3.2,23-f,26,1.6,0,'h')
        else: k.cap(38-f,25,5.6,35-f,20,2.4,0,'h')
        if view=='B':
            k.cap(42,40,17.4,42,50,16.4,14,'h'); k.cap(42,30,10,38,25,6,14,'h'); k.line([(42,24),(42,64)],'V',1.3); k.line([(30,62),(42,66),(54,62)],'y',1.5)
            if cowl: k.cap(38,25,6,30,24,3.6,15,'h')
        else:
            x=42+f
            pts=[(x-12.6,60),(x-15.2,50),(x-13,39),(x-6,33.6),(x+3,33),(x+10,36),(x+14,44),(x+13.6,54),(x+11,60)]
            k.line(pts,'W',3.6); k.line([(a+(1.2 if a<x else -1.2),b+1) for a,b in pts],'y',1.3); k.line(pts[:5],'Y',1.2)
            if cowl:   # hair under it
                for a,b in((-8,41),(-3,42.6),(2,42),(7,40.6)): k.poly([(x+a-3,36.4),(x+a+3,36.4),(x+a+.6,b+1.6)],'l')
                k.line([(x-8,38),(x+6,38)],'n',1.1)

    return k.render()
# ---- bodies
def boot(k,x,y,z,side=False):
    k.cap(x,y-6,3.6,x,y-2.6,3.8,z,'l'); k.cap(x,y-2.8,3.8,x+(4 if side else 0),y-2.4,3.2,z,'l')
def sleeve(k,x,y,hx,hy,z=7,wide=True):
    k.cap(x,y,5.4,hx,hy,6 if wide else 4.2,z,'r'); d=math.hypot(hx-x,hy-y) or 1; ux,uy=(hx-x)/d,(hy-y)/d
    k.ball(hx+ux*4.4,hy+uy*4.4,3.6,z+1,'v')
    if wide: k.line([(hx+ux*3.4-uy*6,hy+uy*3.4+ux*6),(hx+ux*4.2,hy+uy*4.2),(hx+ux*3.4+uy*6,hy+uy*3.4-ux*6)],'y',1.5)
    else: k.cap(hx-ux*5,hy-uy*5,4.4,hx+ux*.6,hy+uy*.6,4,z+1,'l')
def body(kind,view,step=0,p=None,cast=False,sit=False,atk=None):
    k=K(); by=-1.2 if step else 0; robe=kind=='robe'
    if sit:
        by=9
        if robe: k.cap(28,95,7,56,95,7,0,'r'); k.cap(34,86,9,50,86,9,1,'r'); k.line([(22,99.6),(42,101.6),(62,99.6)],'y',1.6)
        else:
            k.cap(22,80,7,22,96,6,-9,'h'); k.cap(62,80,7,62,96,6,-9,'h')
            for q in(-1,1): k.cap(42+q*6,93,5.4,42+q*17,96,4.6,3,'r'); k.cap(42+q*17,97,4.2,42+q*5,100,3.8,6,'l')
        k.cap(38,69+by,8.4,46,69+by,8.4,2,'r'); sleeve(k,31,68+by,33,79+by,7,robe); sleeve(k,53,68+by,51,79+by,7,robe)
    elif view=='S':
        q=p if p is not None else 0; ft=[(41+9*math.cos(6.2832*(q+o)),101.6-max(0,math.sin(6.2832*(q+o)))*6) for o in(0,.5)]; by=-1.4 if q in(.25,.75) else 0; sw=2.4*math.cos(6.2832*q)
        boot(k,ft[1][0],ft[1][1],-5,True); boot(k,ft[0][0],ft[0][1],-2,True)
        if robe:
            k.cap(41,72+by,8.8,36-sw,94,7.4,0,'r'); k.cap(41,72+by,8.6,48+sw,94,6.8,0,'r'); k.cap(41,80,8,42,93,9,1,'r'); k.line([(28-sw,97),(36,100),(46,100),(55+sw,97)],'y',1.7); k.line([(51,74+by),(53+sw*.6,95)],'F',1.2)
            k.cap(34,79+by,2.3,50,79+by,2.3,10,'g')
        else:
            k.cap(34,66+by,7,24-sw,88,5.4,-9,'h'); k.cap(36,66+by,7,30-sw,89,6,-9,'h')
            for (x,y),z in((ft[1],-5),(ft[0],-2)): k.cap(41,83,5,x,y-8,4,z-1,'r')
            k.cap(41,72+by,8.6,41,86,8.6,0,'r'); k.cap(33.6,79.5+by,2.6,49,79.5+by,2.6,10,'l'); k.ball(46,79.5+by,2.8,11,'g'); k.line([(33,91),(41,94),(49,91)],'y',1.3)
        k.cap(39,68+by,8,43,68+by,8,2,'r')
        if atk is None: sleeve(k,39,69+by,(43 if p is not None else 46)-sw*1.4,79+by,9,robe)
        elif robe:
            # the staff hand swung back, then thrust ahead; the other to the side for balance
            if atk==0: sleeve(k,47,69,55,74,5,robe); sleeve(k,36,68,27,66,9,robe)
            else: sleeve(k,35,69,27,77,5,robe); sleeve(k,44,68,57,66.6,9,robe)
        else:
            # the bow arm out ahead; the other draws to his cheek, then lets go
            sleeve(k,44,68,59,67,5,robe)
            if atk==0: k.cap(37,68,5,26,67,4.4,9,'r'); k.cap(26,67,4.2,35,65.4,3.8,10,'l'); k.ball(39,65,3.6,12,'v')
            else: sleeve(k,37,68,25,70,9,robe)
    else:
        l=101.6 if step<=0 else 96.6; r=101.6 if step>=0 else 96.6
        boot(k,36,l,-2); boot(k,48,r,-2)
        if robe:
            for q in(-1,0,1): k.cap(42+q*3,72+by,8.6,42+q*9.4+step*1.2,93.4,7.4,abs(q)*-1,'r')
            k.line([(26+step,97.4),(34,100.4),(42,101),(50,100.4),(58+step,97.4)],'y',1.7)
            for q in(-1,1): k.line([(42+q*4,83),(42+q*7.6,97)],'D',1.1)
            k.cap(33,79+by,2.3,51,79+by,2.3,10,'g')
            if view=='F': k.poly([(39,81+by),(45,81+by),(46,92),(42,94.4),(38,92)],'y'); k.poly([(40.2,82+by),(43.6,82+by),(44,91),(42,92.4),(39.8,90.6)],'z'); k.poly([(41.2,84+by),(42.8,84+by),(42.8,90),(41.2,90)],'x')
        else:
            k.cap(30,66+by,6.6,25,88,5.4,-9 if view=='F' else 9,'h'); k.cap(54,66+by,6.6,59,88,5.4,-9 if view=='F' else 9,'h'); k.cap(42,66+by,9,42,90,9,-10 if view=='F' else 9,'h')
            k.cap(38,82,5,36,l-8,4,-3,'r'); k.cap(46,82,5,48,r-8,4,-3,'r')
            k.cap(38,72+by,8.6,37,86,7.4,0,'r'); k.cap(46,72+by,8.6,47,86,7.4,0,'r'); k.line([(30,91),(36,94),(42,92),(48,94),(54,91)],'y',1.3)
            if view=='F': k.cap(32,79.5+by,2.6,52,79.5+by,2.6,10,'l'); k.ball(42,79.5+by,3.2,11,'g'); k.line([(42,66+by),(42,76+by)],'D',1.2); k.line([(33,62+by),(51,77+by)],'m',2.6); k.line([(33,61+by),(51,76+by)],'n',.9)
            else: k.line([(34,70),(31,92)],'V',1.3); k.line([(50,70),(53,92)],'V',1.3); k.line([(20,92),(32,97),(42,98),(52,97),(64,92)],'y',1.4)
        k.cap(38,68+by,8.4,46,68+by,8.4,2 if view=='F' else 1,'r')
        if view=='F' and robe: k.line([(33,63+by),(39,71+by),(42,74+by),(45,71+by),(51,63+by)],'y',1.6)
        if cast: sleeve(k,30,67,21,57,9,robe); sleeve(k,54,67,63,57,9,robe)
        else: sleeve(k,30.4,67+by,26.5,79+by+(step*1.6),7,robe); sleeve(k,53.6,67+by,57.5,79+by-(step*1.6),7,robe)
    return k.render()
HR,BR=47,44   # heads keep rows 0..57, bodies 44..87
def build():
    heads={kd+v:head(kd,v)[:58] for kd in('hat','red','hood','cowl') for v in'FSB'}
    bodies={}
    for kd in('robe','tunic'):
        bodies[kd]={n:x[BR:] for n,x in dict(F=body(kd,'F'),FW=body(kd,'F',1),FX=body(kd,'F',-1),B=body(kd,'B'),BW=body(kd,'B',1),BX=body(kd,'B',-1),S0=body(kd,'S',p=0),S1=body(kd,'S',p=.25),S2=body(kd,'S',p=.5),S3=body(kd,'S',p=.75),C=body(kd,'F',cast=True),A0=body(kd,'S',p=0,atk=0),A1=body(kd,'S',p=0,atk=1),T=body(kd,'F',sit=True)).items()}
    return heads,bodies
def mix(a,b,t):
    A=[int(a[i:i+2],16) for i in(1,3,5)];B=[int(b[i:i+2],16) for i in(1,3,5)]; return '#%02x%02x%02x'%tuple(round(x+(y-x)*t) for x,y in zip(A,B))
def palette(p,dark=False):
    q=dict(o='#0a0812',C=mix(p['B'],'#000000',.35),D=mix(p['B'],p['R'],.5),E=p['R'],F=mix(p['R'],p['r'],.6),G=mix(p['r'],'#ffffff',.12),U=mix(p['d'],'#000000',.35),V=p['d'],W=p['h'],X=mix(p['h'],p['H'],.6),Y=p['H'],x=mix(p['y'],'#000000',.45),y=p['y'],z=mix(p['y'],'#ffffff',.5),l=mix(p['s'],'#000000',.5),m=p['s'],n=mix(p['s'],'#ffffff',.25),P=mix(p['g'],'#000000',.4),Q=p['g'],p=p.get('p','#fafafa'),q=p.get('q','#e8c050'))
    if dark: q.update(h=p['f'],i=p['f'],j=p['f'],k=mix(p['f'],'#403860',.35),e=p['e'],w=mix(p['e'],'#ffffff',.7),f=p['e'],b=p['f'],J=p['f'])
    else: q.update(h=mix(p['f'],'#502010',.45),i=mix(p['f'],'#a05030',.25),j=p['f'],k=mix(p['f'],'#ffffff',.3),e=p['e'],w='#ffffff',f=mix(p['e'],'#8a6a90',.4),b='#3a2214',J='#ee9c80')
    return q
if __name__=='__main__':
    hs,bs=build(); json.dump([hs,bs],open('chibi.json','w'))
    base=dict(s='#5a3420',g='#b07840')
    P=[('hat','robe',palette(dict(base,H='#fbe38a',h='#e8c050',d='#a07828',f='#06040a',e='#ffd84a',R='#3a4aa8',r='#6a80e0',B='#1c2460',y='#e8c050'),True)),('red','robe',palette(dict(base,H='#d83838',h='#b02828',d='#701414',f='#f2cda4',e='#3a2418',R='#c83030',r='#e86060',B='#7a1818',y='#f0c848'))),('hood','robe',palette(dict(base,H='#ffffff',h='#e2e2ee',d='#a8a8c0',f='#f2cda4',e='#3a2418',R='#f4f4fa',r='#ffffff',B='#b8b8cc',y='#d83a3a'))),('cowl','tunic',palette(dict(base,H='#3e7e3a',h='#2c602a',d='#1a3e1a',f='#f2cda4',e='#2a1a10',R='#4a8a3a',r='#7ab060',B='#2a4a1e',y='#8a5a2a',g='#8a5a2a'))),('hood','robe',palette(dict(base,H='#3a5a72',h='#2c465a',d='#182a38',f='#e8c8a0',e='#1a2430',R='#34506a',r='#6a9ab0',B='#1c3044',y='#e0d0a0',g='#8a6a4a')))]
    z=3; im=Image.new('RGB',(PW*z*7,PH*z*5),'#38342f'); d=ImageDraw.Draw(im)
    for j,(hd,bd,pal) in enumerate(P):
        for i,(b,v) in enumerate((('F','F'),('A0','S'),('A1','S'),('S1','S'),('B','B'),('C','F'),('T','F'))):
            for rows,oy in((bs[bd][b],BR),(hs[hd+v],7 if b=='T' else 0)):
                for y,r in enumerate(rows):
                    for x,c in enumerate(r):
                        if c!='.': X,Y=(x+i*PW)*z,(y+oy+j*PH)*z; d.rectangle([X,Y,X+z-1,Y+z-1],fill=pal[c])
    im.save('shots/r.png')
