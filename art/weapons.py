# HD weapons: the mage's staff, the Druid's, the Archer's bow and quiver. Upright, in letters the game colors.
import json,math
import knightart as ka
from knightart import K
from PIL import Image, ImageDraw
ka.RAMP.update({'w':'abcd','y':'xyz','g':'ghij','f':'mnp','l':'rst'})
ka.GL.update({'w':(.1,.85,.25,9),'y':(.15,.8,.6,14),'g':(.2,.75,.8,16),'f':(.15,.85,.1,8),'l':(.1,.85,.12,8)})
def staff():
    k=K(); x=16
    k.cap(x,28,2.1,x,84,1.7,0,'w'); k.cap(x,81,2.3,x,85,1.3,2,'y')
    for y in(33,48,68): k.cap(x-1.5,y,1.7,x+1.5,y,1.7,4,'y')
    k.cap(x,51,2.6,x,65,2.6,3,'l')
    for y in(52,56,60,64): k.line([(x-2.6,y+1.6),(x+2.6,y-1.2)],'r',1.1)
    for q in(-1,1):
        k.cap(x,30,2.6,x+q*6.4,25,2.1,3,'y'); k.cap(x+q*6.4,25,2.1,x+q*9.2,16,1.8,3,'y'); k.cap(x+q*9.2,16,1.8,x+q*6.6,6.4,1,3,'y')
    k.ball(x,14.6,6.6,6,'g'); k.poly([(x-3.6,10),(x-1,9),(x-1.2,11.4),(x-3.6,12.6)],'j')
    k.cap(x,27.6,3,x,29.6,2.6,7,'y'); k.ball(x,28.4,1.6,10,'g')
    return k.render(27,73)
def living():
    k=K(); P=[(17,85,1.6),(15.4,72,2.1),(17.6,58,2.2),(15,44,2.4),(17,31,2.6),(11,22,2.7),(8.4,13,2.4),(12.6,5.6,2.2),(20,5.4,1.9),(24,11.4,1.6),(22,17,1.2)]
    for (x0,y0,r0),(x1,y1,r1) in zip(P,P[1:]): k.cap(x0,y0,r0,x1,y1,r1,0,'w')
    k.cap(16,50,1.8,20.6,45.6,.9,1,'w'); k.cap(15.6,70,1.6,11.8,66,.8,1,'w')
    for pts in([(13,76),(18.6,71),(13.6,66)],[(14,56),(19,51),(13.4,47)],[(13,39),(18.6,35),(12.6,29)]): k.line(pts,'n',1.5); k.line(pts,'p',.6)
    for x,y,a,s in((22.6,45,-.3,5),(9.4,65.4,3.5,4.6),(6,8,3.9,6),(5.6,19,2.8,5.4),(19,5,-.9,4),(26,9,-.2,5),(13,33,2.7,4.6),(19.6,36,-.2,4.4)):
        dx,dy=math.cos(a),math.sin(a); tx,ty=x+dx*s,y+dy*s; k.cap(x,y,1.1,x+dx*s*.5,y+dy*s*.5,2.1,6,'f'); k.cap(x+dx*s*.5,y+dy*s*.5,2.1,tx,ty,.5,6,'f'); k.line([(x,y),(tx,ty)],'m',.7)
    k.ball(16.4,12.6,3.8,8,'g'); k.poly([(14.4,10.6),(16,9.8),(16,11.6),(14.4,12.4)],'j')
    return k.render(27,73)
def bow():
    k=K(); H=34
    for q in(-1,1):
        P=[(17.5,0,2.4),(18.6,8,2.4),(16.8,17,2.1),(12.6,24.6,1.7),(8,29.4,1.4),(5,31,1.1)]
        for (x0,y0,r0),(x1,y1,r1) in zip(P,P[1:]): k.cap(x0,H+q*y0,r0,x1,H+q*y1,r1,0,'w')
        k.cap(8.4,H+q*29,1.6,4.6,H+q*31.4,1.2,3,'y'); k.cap(17.2,H+q*9,2.8,18.2,H+q*9.6,2.8,3,'y'); k.cap(15.6,H+q*19,1.9,16.2,H+q*18.6,1.9,3,'y')
    k.cap(17.6,H-5.6,2.8,17.6,H+5.6,2.8,3,'l')
    for y in(-4,0,4): k.line([(15,H+y+1.4),(20.4,H+y-1.2)],'r',1.1)
    k.ball(18.4,H-9.4,1.5,8,'g'); k.ball(18.4,H+9.4,1.5,8,'g')
    return k.render(19,57)
def quiver():
    k=K()
    for x,y,c in((8,6,'f'),(13,3,'f'),(18,6.6,'f')):
        k.cap(x,y+4,1,x-.4*(x-13)*.3,22,1,-4,'w'); k.cap(x-1.3,y+1,1.2,x-1.3,y+7,1.2,-3,c); k.cap(x+1.3,y+1,1.2,x+1.3,y+7,1.2,-3,c); k.line([(x,y),(x,y+9)],'m',.8)
    k.cap(13,23,7.4,12,48,5.2,0,'l'); k.cap(6.6,19.6,2,19.4,19.6,2,6,'y'); k.cap(8,33,1.6,18,33,1.6,7,'y'); k.cap(9,46,1.8,15.6,46,1.8,7,'y')
    k.line([(9.6,24),(9.6,30)],'t',1.2); k.line([(11,38),(16.6,38)],'r',1); k.ball(13,33,2.3,9,'g')
    return k.render(22,45)
WOOD=dict(o='#0a0812',a='#2e1a10',b='#543420',c='#7c5232',d='#a87848',r='#3a1e14',s='#64381f',t='#8e5a34',x='#7a5218',y='#d8a032',z='#ffe288')
FIRE=dict(WOOD,g='#8a1e08',h='#e8541a',i='#ffa83a',j='#fff4c0',m='#1a5a30',n='#3aa85a',p='#8af0a0'); NAT=dict(FIRE,a='#2a2014',b='#4c3c24',c='#70603c',d='#9a8a5c',g='#0e5a4a',h='#2ab08a',i='#8af0d0',j='#ffffff')
BOW=dict(FIRE,g='#1a6a3a',h='#3ac06a',i='#8af0a0',j='#ffffff'); ELF=dict(BOW,a='#6a5a30',b='#a8945a',c='#d8c88a',d='#fff4c8',r='#1a4a2a',s='#2a7a44',t='#4aa862')
QV=dict(BOW,m='#8a2020',n='#d83a3a',p='#ff8a7a')
if __name__=='__main__':
    A=dict(staff=staff(),living=living(),bow=bow(),quiver=quiver()); json.dump(A,open('weapons.json','w')); z=8; im=Image.new('RGB',(150*z,74*z),'#38342f'); d=ImageDraw.Draw(im); X=2
    for n,p in(('staff',FIRE),('living',NAT),('bow',BOW),('bow',ELF),('quiver',QV)):
        for y,r in enumerate(A[n]):
            for x,c in enumerate(r):
                if c!='.': d.rectangle([(X+x)*z,(y)*z,(X+x)*z+z-1,y*z+z-1],fill=p[c])
        X+=len(A[n][0])+4
    im.save('shots/r.png')
