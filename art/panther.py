from PIL import Image, ImageDraw
W,H=36,21
def build(f):
    S=8; im=Image.new('L',(W*S,H*S),0); d=ImageDraw.Draw(im)
    e=lambda x0,y0,x1,y1:d.ellipse([x0*S,y0*S,x1*S,y1*S],fill=255)
    p=lambda pts:d.polygon([(x*S,y*S) for x,y in pts],fill=255)
    l=lambda pts,w:(d.line([(x*S,y*S) for x,y in pts],fill=255,width=int(w*S),joint='curve'),[e(x-w/2,y-w/2,x+w/2,y+w/2) for x,y in pts])
    # tail: low, then a proud curl
    l([(9,9.5),(6.5,12),(4.6,14.5),(2.6,14.6),(1.6,12.4),(1.8,9.6),(3,7.6)] if f==0 else [(9,9.5),(6.5,12),(4.8,14),(2.8,13.8),(2,11.4),(2.6,8.8),(4,7.2)],1.5)
    e(6.4,7.4,14.5,15)            # haunch
    e(9,8,25,13.4)              # back and belly
    p([(9,9),(22,8.2),(24,13),(10,12.5)])
    e(18.4,6.4,26.4,14.4)       # shoulder, chest
    p([(20,8),(25,4.4),(30,8),(26,12)]) # neck
    e(24.6,2.6,32.4,10.2)          # head
    e(29,6,33.6,10)        # muzzle
    e(24.8,1.4,27.8,4.6); e(29,1.2,31.6,4.2) # ears
    if f==0:
        l([(9,13),(7.5,16),(8,19)],2.4); l([(12.5,13),(13.5,16),(12.5,19)],2.2)
        l([(21,13),(20,16),(20.5,19)],2.2); l([(24,12.5),(26,16),(26.5,19)],2.4)
        paws=[(8.6,19),(13,19),(21,19),(27.2,19)]
    else:
        l([(9.5,13),(10,16),(10.5,19)],2.4); l([(12,13),(10.5,16),(8,18.4)],2.2)
        l([(21,13),(22.5,16),(23,19)],2.2); l([(24,12.5),(23.5,16),(24.5,19)],2.4)
        paws=[(11,19),(8.2,18.8),(23.6,19),(25.2,19)]
    for x,y in paws: e(x-1.6,y-0.9,x+1.8,y+1.1)
    g=im.resize((W,H),Image.BOX); m=[[g.getpixel((x,y))>110 for x in range(W)] for y in range(H)]
    at=lambda x,y:0<=x<W and 0<=y<H and m[y][x]
    o=[['.']*W for _ in range(H)]
    for y in range(H):
        for x in range(W):
            if m[y][x]:
                up=at(x,y-1); up2=at(x,y-2); dn=at(x,y+1)
                o[y][x]='S' if not up and y<12 else 'L' if not up2 and y<12 else 'k' if not dn and y>12 else 'D'
    # muscle lines: the shoulder and the haunch
    for x,y in [(19,9),(19,10),(19,11),(20,12),(14,9),(15,10),(15,11),(14,12)]:
        if o[y][x]=='D': o[y][x]='k'
    for x,y in [(22,8),(23,8),(22,9),(10,8),(11,8),(10,9),(28,4),(27,5)]:
        if o[y][x] in 'DL': o[y][x]='L'
    # eye, nose, jaw
    for x,y,c in [(29,5,'y'),(30,5,'y'),(30,6,'y'),(29,6,'k'),(28,5,'k'),(28,4,'k'),(29,4,'k'),(33,7,'n'),(32,7,'n'),(33,9,'k'),(32,9,'k'),(31,9,'k'),(26,3,'k'),(30,2,'k')]: o[y][x]=c
    # rim so it stands out on dark floors
    out=[r[:] for r in o]
    for y in range(H):
        for x in range(W):
            if o[y][x]=='.' and any(at(x+a,y+b) for a,b in ((1,0),(-1,0),(0,1),(0,-1))): out[y][x]='o'
    return [''.join(r) for r in out]
A,B=build(0),build(1)
if __name__=='__main__':
    pal=dict(S='#6a62a8',L='#3a3564',D='#1d1a30',k='#0b0916',o='#05040a',y='#ffd23a',e='#3a2a00',n='#8a6478')
    im=Image.new('RGB',(W*10*2+30,H*10+10),'#33302e'); d=ImageDraw.Draw(im)
    for n,s in enumerate((A,B)):
        for y,r in enumerate(s):
            for x,c in enumerate(r):
                if c!='.': d.rectangle([x*10+n*(W*10+20),y*10,x*10+9+n*(W*10+20),y*10+9],fill=pal[c])
    im.save('shots/r.png')
