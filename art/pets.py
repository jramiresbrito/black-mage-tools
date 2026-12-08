# HD companions: Pom the moogle, and a falcon whose colors also make the Druid's eaglet. Facing right.
import math,json
import knightart as ka
from knightart import K,R
from PIL import Image, ImageDraw
ka.RAMP.update({'w':'ABCD','v':'stu','n':'kl','p':'pqr','b':'EFGH','h':'IJK','t':'TU'})
ka.GL.update({'w':(.16,.9,.1,8),'v':(.15,.85,.2,8),'n':(.2,.8,.5,8),'p':(.15,.8,.5,10),'b':(.08,.85,.12,8),'h':(.2,.85,.1,8),'t':(.2,.8,.2,8)})
def pom(fr):
    k=K(); up={0:-9,1:0,2:7}[fr]
    for q in(-1,1):
        x=30+q*8; k.cap(x,37,4,x+q*12,34+up,5,-6,'v'); k.cap(x+q*12,34+up,5,x+q*17,38+up*1.3,2.6,-6,'v'); k.cap(x,40,3.4,x+q*10,42+up*.6,3.6,-7,'v')
        k.cap(30+q*8.6,15,3.6,30+q*12,8,2.2,2,'w'); k.cap(30+q*4.4,50,3.6,30+q*5.4,53,3.4,3,'w'); k.cap(30+q*8,40,3.4,30+q*(11 if fr<2 else 13),(45 if fr<2 else 36),2.8,6,'w')
    k.cap(30,40,10,30,44,10.4,2,'w'); k.cap(30,24,14,30,26,13.6,8,'w'); k.cap(30,11,1.2,33,7,1.2,0,'t'); k.ball(34.5,6.6,4.4,4,'p')
    k.ball(30,28.6,3.5,22,'n')
    for q in(-1,1):
        k.line([(30+q*9.4,24.6),(30+q*7,22),(30+q*4.4,24.4)],'e',1.6); k.poly([(30+q*9-2.2,29),(30+q*9+2.2,29),(30+q*9+2.2,31),(30+q*9-2.2,31)],'J'); k.line([(30+q*3,33.4),(30,34.6)],'e',1.1); k.line([(30+q*12.2,12.6),(30+q*11.4,9.4)],'J',1.4)
    k.poly([(25,38),(30,40.4),(35,38),(35,42),(30,40.6),(25,42)],'p'); k.poly([(28.6,38.8),(31.4,38.8),(31.4,42),(28.6,42)],'r')
    return k.render(50,48)
def bird(fr):
    k=K()
    if fr=='dive':
        k.cap(22,20,6.6,40,32,6.4,0,'b'); k.cap(12,12,3,22,20,5,-1,'b'); k.poly([(14,10),(4,2),(9,13),(3,11),(12,17)],'E')
        k.cap(36,26,4.6,22,10,4,6,'b'); k.cap(22,10,4,8,4,1.6,6,'b'); k.cap(34,34,4,18,28,3.4,-5,'b'); k.cap(18,28,3.2,6,24,1.4,-5,'b')
        for a in(0,3.2,6.4): k.line([(32-a,20-a*.6),(18-a,8+a*.4)],'E',1.1)
        hx,hy=45,36
    else:
        k.cap(16,30,4,28,28,6,0,'b'); k.cap(28,28,6.4,40,24,6.6,0,'b'); k.cap(32,31,4,40,28,4.6,2,'h'); k.poly([(17,27),(3,28),(1,33),(5,34),(3,37),(16,33)],'F'); k.line([(5,33.6),(15,30.6)],'E',1.2)
        tip={'up':(16,2),'mid':(8,20),'down':(18,50)}[fr]; el={'up':(30,12),'mid':(20,20),'down':(28,42)}[fr]
        k.cap(40,26,3.4,el[0]+9,el[1],3.6,-6,'b'); k.cap(el[0]+9,el[1],3.4,tip[0]+14,tip[1]+1,1.6,-6,'b')
        k.cap(35,25,5,el[0],el[1],5.2,7,'b'); k.cap(el[0],el[1],5,tip[0],tip[1],1.8,7,'b')
        for a in(.2,.42,.64,.84):
            x=el[0]+(tip[0]-el[0])*a; y=el[1]+(tip[1]-el[1])*a; s=1 if fr!='up' else 1
            k.poly([(x+2,y),(x-5,y+(7 if fr!='down' else -3)),(x-2,y)],'F'); k.line([(x+2,y),(x-4,y+(5 if fr!='down' else -2))],'E',1.1)
        if fr!='down': k.cap(30,34,1.6,27,38,1.4,3,'t'); k.poly([(26,37),(22,40),(27,40),(25,42),(30,39)],'T')
        hx,hy=46,19
    k.ball(hx,hy,6.2,10,'h'); k.cap(hx-3,hy+2,4.6,hx-5,hy+5,4.4,8,'h'); k.poly([(hx+4.6,hy-1.6),(hx+9,hy-.4),(hx+10,hy+4.6),(hx+7,hy+2.4),(hx+4.4,hy+2.4)],'T'); k.line([(hx+5,hy-.6),(hx+8.6,hy+.4)],'U',1.1)
    k.poly([(hx+.4,hy-2.2),(hx+4,hy-1.6),(hx+4,hy+1.2),(hx+.4,hy+1.2)],'y'); k.poly([(hx+1.8,hy-1.6),(hx+3.4,hy-1.6),(hx+3.4,hy+.6),(hx+1.8,hy+.6)],'e'); k.line([(hx-1,hy-3.4),(hx+5,hy-2)],'M',1.5); k.line([(hx+1,hy+2),(hx-1,hy+6)],'M',1.6)
    return k.render(50,48)
PP=dict(o='#1c1420',A='#a894a8',B='#dccadc',C='#f8eef4',D='#ffffff',s='#4a2a7a',t='#7a4ab8',u='#b08af0',k='#c04a70',l='#ff9ab8',p='#8a1028',q='#e03050',r='#ff8a90',T='#4a3a4a',U='#6a5a6a',e='#2a1a2a',J='#ffa8c0')
FP=dict(o='#160e08',E='#3a2412',F='#6a4424',G='#96683a',H='#c89a60',I='#a89070',J='#e0cfa8',K='#fff8e4',T='#d88a18',U='#ffd060',y='#ffd23a',e='#1a1008',M='#2e1c10')
EP=dict(o='#100c10',E='#2e2028',F='#54404a',G='#7c6470',H='#b09aa4',I='#b4bcc8',J='#e8eef4',K='#ffffff',T='#e09a1c',U='#ffe070',y='#8af0e0',e='#103040',M='#c4ccd8')
def frames(): return dict(pomA=pom(0),pomB=pom(1),pomC=pom(2),birdA=bird('up'),birdB=bird('mid'),birdC=bird('down'),birdD=bird('dive'))
if __name__=='__main__':
    F=frames(); json.dump(F,open('pets.json','w')); z=6; im=Image.new('RGB',(50*z*4,48*z*3),'#38342f'); d=ImageDraw.Draw(im)
    for n,(key,pal) in enumerate([('pomA',PP),('pomB',PP),('pomC',PP),('birdD',EP),('birdA',FP),('birdB',FP),('birdC',FP),('birdD',FP),('birdA',EP),('birdB',EP),('birdC',EP)]):
        for y,r in enumerate(F[key]):
            for x,c in enumerate(r):
                if c!='.': X,Y=(x+n%4*50)*z,(y+n//4*48)*z; d.rectangle([X,Y,X+z-1,Y+z-1],fill=pal[c])
    im.save('shots/r.png')
