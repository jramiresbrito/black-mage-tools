# the art that never changes color, as embedded pictures: a sprite costs a drawing call for every run of a color
# (4000 a frame at most), a picture one
import json,re,base64,io
from PIL import Image
import pets,weapons,panther2
from beasts import PALS
t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:140]); t=t.replace(a,b)
def drop(head):
    global t
    i=t.index(head); j=t.index('\n  }\n' if head.rstrip().endswith('{') else '\n  ]\n',i)+5; t=t[:i]+t[j:]
B,Pt,Pn,Wp=[json.load(open(f+'.json')) for f in('beasts','pets','panther2','weapons')]
hexc=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))+(255,)
def pic(rows,pal,w,h):
    im=Image.new('RGBA',(w,h),(0,0,0,0))
    for y,r in enumerate(rows):
        for x,c in enumerate(r):
            if c!='.' and x<w and y<h: im.putpixel((x,y),hexc(pal[c]))
    return im
def asset(name,im,q=256):
    p=im.quantize(min(q,256),method=Image.Quantize.FASTOCTREE) if im.getcolors(q-1) is None else im.quantize(len(im.getcolors(q-1)),method=Image.Quantize.FASTOCTREE)
    b=io.BytesIO(); p.save(b,'PNG',optimize=True); return '  asset %s = base64"%s"\n'%(name,base64.b64encode(b.getvalue()).decode())
def sheet(name,frames,w,h,cols=None):
    "frames in rows of cols, each with a clear pixel round it, three times the size so they stay sharp"
    cols=cols or len(frames); R=-(-len(frames)//cols); im=Image.new('RGBA',(cols*(w+2),R*(h+2)),(0,0,0,0))
    for n,(rows,pal) in enumerate(frames): im.paste(pic(rows,pal,w,h),(n%cols*(w+2)+1,n//cols*(h+2)+1))
    return asset(name,im.resize((im.width*3,im.height*3),Image.NEAREST))
def draw(src,n,w,h,f,x,y,px,row=None,R=1):
    yy='(%s)'%y if row is None else '(%s) - (%s) * %d * %s'%(y,row,h+2,px)
    return 'clip(%s, %s, %d * %s, %d * %s) { image(%s, (%s) - ((%s) * %d + 1) * %s, %s - %s, %d * %s, %d * %s) }'%(x,y,w,px,h,px,src,x,f,w+2,px,yy,px,n*(w+2),px,R*(h+2),px)
out='  // pictures: the spirit beasts, the companions, the weapons\n'
for b in 'golem turtle hippo fire lion wolf unicorn'.split(): out+=sheet('sp'+b.capitalize(),[(B[b+p],PALS[b]) for p in'SABX'],80,56)
birds=[Pt['bird'+p] for p in'ABCD']
out+=sheet('spEagle',[(r,PALS['eagle']) for r in birds],50,48)+sheet('coEaglet',[(r,pets.EP) for r in birds],50,48)+sheet('coFalcon',[(r,pets.FP) for r in birds],50,48)+sheet('coPom',[(Pt['pom'+p],pets.PP) for p in'ABC']+[(Pt['pomB'],pets.PP)],50,48)
shut=dict(panther2.PAL,y='#12121c',w='#12121c'); pk='Sit Stand W0 W1 W2 W3 Leap Lie'.split()
out+=sheet('pnSheet',[(Pn[k],panther2.PAL) for k in pk]+[(Pn[k],shut) for k in pk],84,56,8)
SAGE=dict(weapons.FIRE,g='#1a4a8a',h='#3a9ae8',i='#8ae0ff',j='#ffffff'); ELD=dict(weapons.NAT,a='#4a4438',b='#7a7260',c='#aaa28c',d='#e0d8c0'); YEW=dict(weapons.BOW,a='#34100c',b='#642418',c='#984428',d='#d07a48')
out+=sheet('wpStaffs',[(Wp['staff'],weapons.FIRE),(Wp['staff'],SAGE),(Wp['living'],weapons.NAT),(Wp['living'],ELD)],27,73)+sheet('wpBows',[(Wp['bow'],q) for q in(weapons.BOW,YEW,weapons.ELF)],19,57)
# the buttons' little pictures
ic=Image.new('RGBA',(11*62,44),(0,0,0,0)); src=[pic(B[b+'S'],PALS[b],80,56) for b in'golem turtle hippo fire lion'.split()]+[pic(birds[1],PALS['eagle'],50,48)]+[pic(B[b+'S'],PALS[b],80,56) for b in('wolf','unicorn')]+[pic(Pt['pomB'],pets.PP,50,48),pic(birds[1],pets.FP,50,48),pic(birds[1],pets.EP,50,48)]
for n,s in enumerate(src):
    s=s.crop(s.getbbox()); k=min(60/s.width,42/s.height); s=s.resize((s.width*4,s.height*4),Image.NEAREST).resize((round(s.width*k),round(s.height*k)),Image.LANCZOS); ic.paste(s,(n*62+31-s.width//2,22-s.height//2))
out+=asset('icSheet',ic,160)
out+='  let spSheet = {golem: spGolem, turtle: spTurtle, hippo: spHippo, fire: spFire, lion: spLion, eagle: spEagle, wolf: spWolf, unicorn: spUnicorn}\n'
for a in('  let coArt = {','  let spArt = {','  let spPal = {'): drop(a)
for a in'pnSit pnStand pnW0 pnW1 pnW2 pnW3 pnLeap pnLay'.split(): drop('  let %s = ['%a)
for a in('coPom','coFalcon','coEagle','pnPal','pnPalShut'): t,n=re.subn(r'  let %s = .*\n'%a,'',t); assert n==1,a
i=t.index('  let wpArt = {'); j=t.index('    quiver: [',i); t=t[:i]+'  let wpArt = {\n'+t[j:]
rep('  let hoodSides = [\n',out+'  let hoodSides = [\n')
# ---- the beasts
for n,b in enumerate('golem turtle hippo fire lion eagle wolf unicorn'.split()): t,k=re.subn(r'(\{id: "%s", el: .*?)w: \d+, h: \d+, art: [\w.]+, pal: [\w.]+\}'%b,r'\1ico: %d}'%n,t); assert k==1,b
rep('cost: b.cost, art: b.art, pal: b.pal, w: b.w, h: b.h}','cost: b.cost, ico: b.ico}'); rep('if it.art != null {','if it.ico != null {'); rep('if k.art != null {','if k.ico != null {')
icon=lambda f,x,y,r:draw('icSheet',11,60,42,f,'%s - 0.86 * %s'%(x,r),'%s - 0.6 * %s'%(y,r),'(1.72 * %s / 60)'%r)
rep('sprite(b.art, kx - 0.86 * r5, bbY - 0.86 * r5 * b.h / b.w, 1.72 * r5 / b.w, palette: b.pal)',icon('b.ico','kx','bbY','r5'))
rep('sprite(k.art, kx - 0.86 * r6, trY - 0.86 * r6 * k.h / k.w, 1.72 * r6 / k.w, palette: k.pal)',icon('k.ico','kx','trY','r6'))
rep('sprite(spArt.golemX, -40 * 0.36 * mpx, -54 * 0.36 * mpx, 0.36 * mpx, palette: spPal.golem)',draw('spGolem',4,80,56,'3','-40 * 0.36 * mpx','-54 * 0.36 * mpx','(0.36 * mpx)'))
t,n=re.subn(r'          let art = bird \? \(lk > 0.*\n','          let af = bird ? (lk > 0 ? 3 : [0, 1, 2, 1][floor(T * 8) % 4]) : lk > 0 ? 3 : onGo ? [1, 0, 2, 0][floor(T * 8) % 4] : 0\n          let aw = bird ? 50 : 80\n          let ah = bird ? 48 : 56\n',t); assert n==1
t,n=re.subn(r'          let bp6 = .*\n','',t); assert n==1
rep('sprite(art, (bird ? -25 : -40) * bsc, (bird ? -46 : -54) * bsc, bsc, palette: bp6)','clip(-aw / 2 * bsc, (2 - ah) * bsc, aw * bsc, ah * bsc) { image(get(spSheet, b.id), (-aw / 2 - af * (aw + 2) - 1) * bsc, (1 - ah) * bsc, 4 * (aw + 2) * bsc, (ah + 2) * bsc) }')
rep("          // what comes off it: leaves,",'''          if T - (av.pkAt ?? -100) < 0.25 && T >= (av.pkAt ?? -100) {
            circle(pp.x, bcy, 15 * mpx, fill: radial(pp.x, bcy, 15 * mpx, [alpha(#ff3a3a, 0.6), alpha(#ff3a3a, 0)]))
          }
          // what comes off it: leaves,''')
# ---- the companions
co='(isDruid ? coEaglet : isArcher ? coFalcon : coPom)'
t,n=re.subn(r'sprite\(wild \? \(pnOn && pnT < 0\.4 \? coArt\.birdD.*\n',lambda m:draw(co,4,50,48,'wild && pnOn && pnT < 0.4 ? 3 : !wild && pnOn ? 2 : [0, 1, 2, 1][coF]','0','0','cpx2')+'\n',t); assert n==1
rep('sprite(wild ? coArt.birdB : coArt.pomB, cbX - 11.5, cbY - 11, 0.46, palette: isDruid ? coEagle : isArcher ? coFalcon : coPom)',icon('8 + coK','cbX','cbY','14'))
rep('sprite(wild ? coArt.birdB : coArt.pomB, kx - 25 * r6 / 31, trY - 24 * r6 / 31, r6 / 31, palette: isDruid ? coEagle : isArcher ? coFalcon : coPom)',icon('8 + coK','kx','trY','r6'))
# ---- the panther
t,n=re.subn(r'let pnArt = pnOn \?.*\n','let pnAf = pnOn ? (pnT >= 0.35 && pnT < 0.65 ? 1 : 6) : walking ? 2 + floor(T * 8) % 4 : pnLie ? 7 : mode == "adventure" ? 1 : 0\n',t); assert n==1
rep('sprite(pnArt, 0, 0, pnS, palette: pnNuz || pnLie || T % 5 < 0.15 ? pnPalShut : pnPal)',draw('pnSheet',8,84,56,'pnAf','0','0','pnS','pnNuz || pnLie || T % 5 < 0.15 ? 1 : 0',2))
# ---- the weapons
for a,k in(('staff','isSage ? 1 : 0'),('living','job == "elder" ? 3 : 2')):
    for x,y in(('sx5 - 5.33 * mpx','sy5 - 20 * mpx'),('(18.9 - 5.33) * mpx','bodyY - 10.3 * mpx')): rep('sprite(wpArt.%s, %s, %s, 0.4 * mpx, palette: %s)'%(a,x,y,'wpStaff' if a=='staff' else 'wpLiving'),draw('wpStaffs',4,27,73,k,x,y,'(0.4 * mpx)'),2)
for x,y in(('bx5 - 5.87 * mpx','by5 - 11.33 * mpx'),('18.23 * mpx','bodyY - 5.33 * mpx')): rep('sprite(wpArt.bow, %s, %s, 0.4 * mpx, palette: wpBow)'%(x,y),draw('wpBows',3,19,57,'indexOf(owned, "elven") >= 0 ? 2 : indexOf(owned, "yew") >= 0 ? 1 : 0',x,y,'(0.4 * mpx)'),2)
for a in('wpStaff','wpLiving'): t,n=re.subn(r'  let %s = .*\n'%a,'',t); assert n==1,a
# 4000 drawing calls a frame
t,n=re.subn(r'meta \{ owl: 18;','meta { owl: 28;',t); assert n==1
open('w90.owl','w').write(t)
for m in re.finditer(r'  asset (\w+) = base64"([^"]*)"',t): print(m[1],len(m[2]),end='; ')
print()
