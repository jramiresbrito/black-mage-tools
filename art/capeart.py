# the mage's cape, in the same fine pixels as him: what hangs behind him, and what lies over him, for each of his poses
import math
import chibi
from chibi import K,PW,PH,BR
from PIL import Image
P=dict(o='#080814',C='#080a26',D='#0f1546',E='#182062',F='#243080',G='#3c4cac',U='#170a2c',V='#261246',W='#381c62',X='#4e2c82',Y='#6a42a4',x='#7a5418',y='#e0b050',z='#ffe9a0')
def front(dx=0,by=0,wide=0):
    "behind: the plum lining, the blue outside turned in along both edges"
    k=K(); y0=66+by; y1=93.6
    for q in(-1,0,1): k.cap(42+q*8,y0,7,42+q*(12.4+wide)+dx,y1-abs(q)*.4,6.6,-2-abs(q)*.4,'h')
    for q in(-1,1): k.cap(42+q*11,y0,5.4,42+q*(17.6+wide)+dx,y1-1,4.6,1.4,'r'); k.line([(42+q*14,y0+6),(42+q*(16.6+wide)+dx,y1-2)],'F' if q<0 else 'D',1.1)
    k.line([(42-21.6-wide+dx,y1+1.6),(42-13+dx,y1+4.6),(42+dx,y1+5),(42+13+dx,y1+4.6),(42+21.6+wide+dx,y1+1.6)],'y',1.7)
    return k
def mantle(by=0,f=0):
    "over: the collar on his shoulders and the clasp that holds it"
    k=K(); y=65.4+by
    for q in(-1,1): k.cap(42+q*13.4+f,y+1.2,4.2,42+q*3.6+f,y+2.2,3.6,6,'r'); k.line([(42+q*17+f,y+4),(42+q*9+f,y+5.8),(42+q*2+f,y+5)],'y',1.2)
    k.ball(42+f,y+3.6,2.7,10,'g'); k.ell(41.5+f,y+3,.9,.9,'z'); return k
def back(dx=0,by=0):
    k=K(); y0=66+by; y1=93.4
    for q in(-1,0,1): k.cap(42+q*8.4,y0,7.2,42+q*13.6+dx,y1,6.8,6-abs(q)*.6,'r')
    for q,c in((-8,'C'),(-2.4,'G'),(3,'C'),(8.6,'F')): k.line([(42+q*.8,y0+6),(42+q*1.55+dx*.8,y1+2.4)],c,1.2)
    k.line([(42-19+dx,y1+2.6),(42-9+dx,y1+4.8),(42+dx,y1+5.2),(42+9+dx,y1+4.8),(42+19+dx,y1+2.6)],'y',1.8)
    k.line([(29,y0+1),(36,y0+3.4),(42,y0+4),(48,y0+3.4),(55,y0+1)],'y',1.3); return k
def side(b,lift=0,by=0):
    "in profile it billows out behind him, the lining showing under its hem; over him, only the collar"
    k=K(); y0=67+by; y1=92.4-lift; hem=[]
    k.cap(37,y0,5,33-b*.3,y1+2.4,5.6,-5,'h'); k.cap(36,y0,5,27-b*.6,y1+2,5.4,-5,'h')
    for n,(hx,c,hy) in enumerate(((18.5-b,1,-1.6),(25-b*.72,.6,-.2),(32-b*.4,.3,.8))):
        mx,my=(35+hx)/2-1-b*.1*c,(y0+y1)/2+2.4; z=-1-n*.9
        k.cap(35-n*-1.2,y0,4.4,mx,my,4.8,z,'r'); k.cap(mx,my,4.8,hx,y1+hy,4.9,z,'r')
        k.line([(35+n*1.2,y0+5),(mx+2.4,my),(hx+2.8,y1+hy+2)],'C',1.1); k.line([(34+n*1.2,y0+4),(mx-.8,my-1),(hx-1.2,y1+hy)],'F',1); hem+=[(hx-4.4,y1+hy+2),(hx,y1+hy+4.2),(hx+3.4,y1+hy+3.6)]
    k.line(hem,'y',1.6)
    n=K(); y0-=1
    n.cap(32.4,y0+1.2,4.8,44,y0+1.6,3.8,7,'r'); n.cap(32.6,y0+2,4.6,30.6-b*.1,y0+9,4,5,'r'); n.line([(36,y0+6.4),(40,y0+5.4),(46,y0+4.4)],'y',1.2); n.ball(47,y0+2.6,2.3,10,'g')
    return k,n
def frames():
    e=K(); o={}
    o['F']=(front(),mantle()); o['FW']=(front(-1.4,-1.2,.8),mantle(-1.2)); o['FX']=(front(1.4,-1.2,.8),mantle(-1.2)); o['C']=(front(0,0,2.2),mantle()); 
    k=front(0,9,5); o['T']=(k,mantle(9))
    for n in range(4): q=n/4; o['S%d'%n]=side(3.4+1.8*math.sin(6.2832*q),1+1.1*math.cos(6.2832*q),-1.4 if n%2 else 0)
    o['A0']=side(1.2); o['A1']=side(8.4,3)
    o['B']=(e,back()); o['BW']=(e,back(-1.8,-1.2)); o['BX']=(e,back(1.8,-1.2))
    return {n:tuple(x.render()[BR:] for x in v) for n,v in o.items()}
def img(rows):
    im=Image.new('RGBA',(PW,PH-BR))
    for y,r in enumerate(rows):
        for x,c in enumerate(r):
            if c!='.': im.putpixel((x,y),tuple(int(P[c][i:i+2],16) for i in(1,3,5))+(255,))
    return im
if __name__=='__main__':
    import json
    fr=frames(); hs,bs=json.load(open('chibi.json')); base=dict(s='#5a3420',g='#b07840')
    pal=chibi.palette(dict(base,H='#f05050',h='#c82828',d='#801818',f='#06040a',e='#ffd84a',R='#3a4aa8',r='#6a80e0',B='#1c2460',y='#e8c050'),True)
    z=4; im=Image.new('RGBA',(PW*7,PH*2),'#38342fff')
    def put(rows,X,Y):
        for y,r in enumerate(rows):
            for x,c in enumerate(r):
                if c!='.' and c in pal: im.putpixel((X+x,Y+y),tuple(int(pal[c][i:i+2],16) for i in(1,3,5))+(255,))
    for i,(n,(a,b)) in enumerate(fr.items()):
        X,Y=i%7*PW,i//7*PH; A,B=img(a),img(b); im.alpha_composite(A,(X,Y+BR)); put(bs['robe'][n],X,Y+BR); im.alpha_composite(B,(X,Y+BR)); put(hs['hat'+('S' if n[0] in'SA' else 'B' if n[0]=='B' else 'F')],X,Y+(7 if n=='T' else 0) if Y==0 or n!='T' else Y)
    im.convert('RGB').resize((im.width*z,im.height*z),Image.NEAREST).save('shots/r.png')
