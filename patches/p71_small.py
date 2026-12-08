# the last small art as images, drawn at its exact size (an image's place and size are cut to whole dp, so the size goes in a
# scale), and whatever nothing uses any more taken out. usage: p71_small.py in.owl out.owl [as released, to leave its own unused values]
import re,io,sys,base64
from PIL import Image
t=open(sys.argv[1]).read(); A={}
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:160]); t=t.replace(a,b)
def sprite(name,r,pal,z=6):
    w,h=max(map(len,r)),len(r); im=Image.new('RGBA',(w,h))
    for y,l in enumerate(r):
        for x,c in enumerate(l):
            if c in pal: im.putpixel((x,y),tuple(int(pal[c][i:i+2],16) for i in (0,2,4))+(255,))
    b=io.BytesIO(); im.resize((w*z,h*z),0).save(b,'WEBP',lossless=True,quality=100,method=6); A[name]=base64.b64encode(b.getvalue()).decode(); return w,h
rows=lambda n:re.findall(r'"([^"]*)"',re.search(r'(?ms)^  let '+n+r' = \[(.*?)\]\n',t)[1])
pal=lambda s:dict(re.findall(r'(\w): #(\w{6})',s))
at=lambda img,x,y,px,wh:'translate(%s, %s) { scale(%s, %s, 0, 0) { image(%s, 0, 0, %d, %d) } }'%(x,y,px,px,img,*wh)
m=re.search(r'sprite\(xPom, (.*?), (headY[^,]*), hdPx, palette: \{([^}]*)\}\)',t); rep(m[0],at('pomArt',m[1],m[2],'hdPx',sprite('pomArt',rows('xPom'),pal(m[3]))))
m=re.search(r'sprite\(altar, altarX, altarY, cpx, palette: \{(k: [^}]*)\}\)',t); rep(m[0],at('altarArt','altarX','altarY','cpx',sprite('altarArt',rows('altar'),pal(m[1]))))
rep('image(awake ? crystalOn : crystalOff, crystalX, crystalY, 13 * cpx, 22 * cpx)',at('awake ? crystalOn : crystalOff','crystalX','crystalY','cpx',(13,22)))
rep('sprite(crystal, s.x, s.y, 1, palette: shardPal)',at('awake ? crystalOn : crystalOff','s.x','s.y','1',(13,22)).replace('scale(1, 1, 0, 0) { image(awake ? crystalOn : crystalOff, 0, 0, 13, 22) }','image(awake ? crystalOn : crystalOff, 0, 0, 13, 22)'))
t=re.sub(r'(?m)^ *let shardPal = .*\n','',t)
m=re.search(r'image\((i \+ 0\.5 < av\.hp \? heartFull : i < av\.hp \? heartHalf : heartNone), fx \+ 2 \+ i \* heartStep, 8, 10\.5, 9\)',t); rep(m[0],at(m[1],'fx + 2 + i * heartStep','8','1.5',(7,6)))
m=re.search(r'sprite\(heart, fx \+ 2, 8, 1\.5, [^\n]*\)\n',t); rep(m[0],at('heartFull','fx + 2','8','1.5',(7,6))+'\n')
m=re.search(r'sprite\(av\.opened >= av\.at \? chestOpen : chestShut, chestX, chy, 2, palette: [^\n]*\)\n',t); dim=lambda n:(max(map(len,rows(n))),len(rows(n)))
rep(m[0],'if av.opened >= av.at { %s } else { %s }\n'%(at('chestOpenI','chestX','chy','2',dim('chestOpen')),at('chestShutI','chestX','chy','2',dim('chestShut'))))
i=t.index('\n  asset '); t=t[:i]+''.join('\n  asset %s = base64"%s"'%x for x in A.items())+t[i:]
def unused(t):
    code=re.sub(r'//.*','',re.sub(r'base64"[^"]*"','',t)); n={}
    for w in re.findall(r'\b[A-Za-z_]\w*\b',code): n[w]=n.get(w,0)+1
    return {m for m in re.findall(r'(?m)^  let (\w+) = ',t) if n.get(m)==1}
old=unused(open(sys.argv[3]).read())-{'palShut','palBack','palSinged','head'} if len(sys.argv)>3 else set(); gone=[]
while True:
    u=unused(t)-old
    if not u: break
    for n in sorted(u):
        m=re.search(r'(?m)^  let '+n+r' = [^\n]*[\[{(]\n(?:    [^\n]*\n)*  [\]})]+[^\n]*\n|^  let '+n+r' = [^\n]*\n',t); t=t.replace(m[0],''); gone.append((n,len(m[0])))
print('gone',gone); open(sys.argv[2],'w').write(t); print(len(t.encode()),'bytes')
