# the house pets, the monsters and the bosses in fine pixels, as pictures
import json,re,base64,io
from PIL import Image
import creatures as cr, bosses as bo
t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:150]); t=t.replace(a,b)
def cut(a,b,new=''):
    global t
    assert t.count(a)==1,(t.count(a),a); i=t.index(a); j=t.index(b,i); t=t[:i]+new+t[j:]
F=json.load(open('creatures.json')); B=json.load(open('bosses.json'))
def white(im): w=Image.new('RGBA',im.size,(255,255,255,255)); w.putalpha(im.getchannel('A')); return w
def asset(name,grid,w,h):
    "a grid of pictures, each with a clear pixel round it, three times the size"
    im=Image.new('RGBA',(max(map(len,grid))*(w+2),len(grid)*(h+2)))
    for j,row in enumerate(grid):
        for i,q in enumerate(row): im.paste(q,(i*(w+2)+1,j*(h+2)+1))
    im=im.resize((im.width*3,im.height*3),Image.NEAREST); cols=[c for _,c in im.getcolors(4096) if c[3]]; assert len(cols)<256,(name,len(cols))
    ix={c:n+1 for n,c in enumerate(sorted(cols))}; p=Image.new('P',im.size); p.putdata([ix.get(c,0) if c[3] else 0 for c in im.getdata()])
    p.putpalette([0,0,0]+[v for c in sorted(cols) for v in c[:3]]); p.info['transparency']=0
    b=io.BytesIO(); p.save(b,'PNG',optimize=True,transparency=0); return '  asset %s = base64"%s"\n'%(name,base64.b64encode(b.getvalue()).decode())
def draw(src,cols,rows,w,h,f,r,x,y,px):
    return 'clip(%s, %s, %d * %s, %d * %s) { image(%s, (%s) - ((%s) * %d + 1) * %s, (%s) - ((%s) * %d + 1) * %s, %d * %s, %d * %s) }'%(x,y,w,px,h,px,src,x,f,w+2,px,y,r,h+2,px,cols*(w+2),px,rows*(h+2),px)
W,H=cr.W,cr.H
mon=[]
for n,(a,b) in zip(cr.MON,F['mon']): q=[cr.img(a,cr.P[n]),cr.img(b,cr.P[n])]; mon.append(q+[white(q[0])])
out='  // pictures: the house pets, the monsters, the bosses\n'
out+=asset('moSheet',mon,W,H)+asset('peSheet',[[cr.img(r,cr.P[n]) for r in rs] for n,rs in zip(cr.PET,F['pet'])],W,H)+asset('chSheet',[[cr.img(r,cr.P['choco']) for r in F['choco']]],W,H)
dgs=dict(ruins='ice',caves='storm',keep='magma',shrine='tide',tower='golem',rift='wyrm',throne='chaos',eclipse='eclipse',blight='blight',nameless='nameless')
for d,b in dgs.items():
    q=[cr.img(r,bo.P[b]) for r in B[b]]; q=[q[0],q[1],white(q[0])]+q[2:]
    while len(q)<4 and b=='eclipse': q.append(q[0])
    out+=asset('bs'+b.capitalize(),[q],bo.W,bo.H)
out+='  let bsSheet = {%s}\n'%', '.join('%s: bs%s'%(d,b.capitalize()) for d,b in dgs.items())
rep('  let spSheet = {',out+'  let spSheet = {')
PX='(0.4 * mpx)'
# ---- the monsters
cut('        let fr = floor(T * (fv.kind == "bat" ? 10 : 3)) % 2 == 0\n','        let faceL = foePX + foeW / 2','        // its row in the sheet, and the frame: white for a moment when hit\n        let fRow = fv.kind == "zombie" ? 4 : fv.kind == "goblin" ? 3 : fv.kind == "bat" ? 2 : fv.kind == "gold" ? 1 : 0\n        let fFr = hitNow ? 2 : floor(T * (fv.kind == "bat" ? 10 : 4)) % 2\n        let fTop = fv.kind == "bat" ? foePY + foeH / 2 - 10 * mpx : foePY + foeH - 18.4 * mpx\n')
rep('''        translate(foePX + (faceL ? foeW : 0), foePY) {
          scale(faceL ? -1 : 1, 1, 0, 0) {
            sprite(spr, 0, 0, fsc, palette: fpal)
''','''        translate(foePX + foeW / 2, fTop) {
          scale(faceL ? -1 : 1, 1, 0, 0) {
            %s
'''%draw('moSheet',3,5,W,H,'fFr','fRow','-11.2 * mpx','0',PX))
rep('* 4 + 1 + k * 8, foePY - 7, 6, 3,','* 4 + 1 + k * 8, foePY - 4 * mpx, 6, 3,')
t,n=re.subn(r'        sprite\(floor\(T \* 10\) % 2 == 0 \? batA : batB, lerp.*\n',lambda m:'        translate(lerp(W + 30, -40, bp), fy + 4 + sin(bt * 6) * 8) { scale(-1, 1, 0, 0) { %s } }\n'%draw('moSheet',3,5,W,H,'floor(T * 10) % 2','2','0','0','0.7'),t); assert n==1
t,n=re.subn(r'        sprite\(floor\(T \* 8\) % 2 == 0 \? chocoA : chocoB.*\n',lambda m:'        '+draw('chSheet',2,1,W,H,'floor(T * 8) % 2','0','chx','chy - 1.4 * mpx - (floor(T * 8) % 2) * mpx',PX)+'\n',t); assert n==1
# the moogle at the door is Pom's kind
t,n=re.subn(r'          sprite\(floor\(T \* 3\) % 2 == 0 \? moogleA : moogleB.*\n',lambda m:'          '+draw('coPom',4,1,50,48,'floor(T * 4) % 3','0','mx2 - 3 * mpx','my2 - 1 * mpx','(0.44 * mpx)')+'\n',t); assert n==1
# ---- the pets: the cat, the fox, the dog, the little treant
i=t.index('        let catK = isArcher ?'); j=t.index('        translate(catX + 5 * cs, catY + 11 * cs) {',i); t=t[:i]+t[j:]
i=t.index('        if isKnight {\n          let dS = cs * 1.15\n'); j=t.index('        if isDruid && catDo == "groom" {',i)
t=t[:i]+'''        let pRow = isKnight ? 2 : isDruid ? 3 : isArcher ? 1 : 0
        let pFr = catPose == "loaf" ? 4 : catPose == "walk" ? 2 + floor(T * 8) %% 2 : shutC ? 1 : 0
        let pBob = catPose == "loaf" ? 0 : catDo == "groom" ? abs(sin(T * 3)) * cs : petC ? 0 - abs(sin(T * 9)) * 1.5 * cs : 0
        translate(catX + 5 * cs, cy2 + 11 * cs + pBob - 18.4 * mpx) {
          scale(catLeft && catPose == "walk" ? -1 : 1, 1 + (catPose == "walk" ? 0 : sin(T * 2) * 0.012), 0, 18.4 * mpx) {
            %s
          }
        }
        if catPose == "loaf" {
          for k in range(2) {
            let zp = (T * 0.3 + k / 2) %% 1
            text(str.zee, catX + 12 * cs + zp * 8, catY + cs - zp * 14, size: 7 + zp * 4, color: alpha(#c8d4ff, 0.8 * (1 - zp)), font: pixfont)
          }
        }
'''%draw('peSheet',5,4,W,H,'pFr','pRow','-11.2 * mpx','0',PX)+t[j:]
# ---- the bosses
i=t.index('          if bossKind == "nameless" {\n            // the Nameless Beast: mist'); j=t.index('          if dead && T >= av.bDeadAt {\n            for k in range(10) {',i)
t=t[:i]+'''          let bsc = rr / (bossKind == "bomb" ? 33 : 36)
          let bsN = bossKind == "eclipse" ? 4 : 3
          let bsF = hitB ? 2 : eclShut ? 3 : bWind ? 1 : 0
          if bossKind == "nameless" {
            // lit with the element it wears
            let nc = elCol[dRes] ?? #c8d4ff
            circle(bossCX, bossCY, rr * 1.9, fill: radial(bossCX, bossCY, rr * 1.9, [alpha(nc, 0.4 * fadeB), alpha(nc, 0)]))
          } else if bossKind == "eclipse" && !eclShut {
            // its corona turns while it's open
            circle(bossCX, bossCY, rr * 1.8, fill: radial(bossCX, bossCY, rr * 1.8, [alpha(#fff0b0, 0.7 * fadeB), alpha(#ffb020, 0)]))
            for k in range(12) {
              let ra = rad(k * 30 + T * 25)
              let r2 = rr * (1.5 + 0.12 * sin(T * 5 + k))
              path([[bossCX + cos(ra - 0.14) * rr * 0.9, bossCY + sin(ra - 0.14) * rr * 0.9], [bossCX + cos(ra) * r2, bossCY + sin(ra) * r2], [bossCX + cos(ra + 0.14) * rr * 0.9, bossCY + sin(ra + 0.14) * rr * 0.9]], closed: true, fill: alpha(bWind ? #ff6a3a : #ffd060, 0.85 * fadeB))
            }
          }
          // it breathes; the wyrm sways, and turns to him
          let bBr = dead ? 0 : sin(T * 2.4) * 0.018
          let bTurn = bossKind == "wyrm" && mageX + sprW / 2 > bossCX
          translate(bossCX + (bossKind == "wyrm" ? sin(T * 3) * 3 * mpx : 0) + (bWind ? sin(T * 60) * 1.2 : 0), bossCY) {
            rotate(bossKind == "wyrm" ? sin(T * 2.2) * 4 : bossKind == "bomb" ? sin(T * 1.6) * 3 : 0, 0, 0) {
              scale((bTurn ? -1 : 1) * (1 - bBr), 1 + bBr, 0, 40 * bsc) {
                layer(fadeB) {
                  clip(-56 * bsc, -52 * bsc, 112 * bsc, 104 * bsc) { image(get(bsSheet, dg.id), (-57 - bsF * 114) * bsc, -53 * bsc, bsN * 114 * bsc, 106 * bsc) }
                }
                if !hitB && (bossKind == "blight" || bossKind == "nameless") {
                  // the fire in its eyes, the color of its weak spot or the element it wears
                  let ec = bossKind == "blight" ? elCol[blightEl] : bWind ? #ff4040 : elCol[dRes] ?? #c8d4ff
                  let ey = bossKind == "blight" ? -10 : -5
                  for sd in [-1, 1] {
                    circle(sd * 9.4 * bsc, ey * bsc, 9 * bsc, fill: radial(sd * 9.4 * bsc, ey * bsc, 9 * bsc, [alpha(ec, 0.6 * fadeB), alpha(ec, 0)]))
                    circle(sd * 9.4 * bsc, ey * bsc, (2.2 + 0.4 * sin(T * 5)) * bsc, fill: alpha(mix(ec, #ffffff, 0.35), fadeB))
                  }
                  if bossKind == "blight" { circle(0, 13 * bsc, 13 * bsc, fill: radial(0, 13 * bsc, 13 * bsc, [alpha(ec, (bWind ? 0.7 : 0.4) * fadeB), alpha(ec, 0)])) }
                }
              }
            }
          }
          for k in range(dead ? 0 : 7) {
            // what comes off it
            let ep = (T * (0.4 + 0.3 * hash(k, 720)) + hash(k, 721)) % 1
            let ex = bossCX + (hash(k, 722) - 0.5) * rr * 2.4 + sin(T * 2 + k) * 4
            circle(ex, bossCY + rr * (0.9 - ep * 2.2), (1.6 - ep) * mpx, fill: alpha(dg.fl[k % 3], (1 - ep) * 0.8))
          }
          // the golem's guard: a ring of runes while it's up
          if bGuard && bossKind != "eclipse" && !dead {
            circle(bossCX, bossCY, rr * 1.6, stroke: alpha(#8ae0ff, 0.5 + 0.3 * sin(T * 8)), width: 2.5)
            for k in range(6) {
              let ga = rad(k * 60 + T * 90)
              rect(bossCX + cos(ga) * rr * 1.6 - 2, bossCY + sin(ga) * rr * 1.6 - 2, 4, 4, fill: #c8f4ff)
            }
          }
          if T >= (av.gAt ?? -100) && T - av.gAt < 0.3 {
            circle(bossCX, bossCY, rr * 1.6, fill: alpha(#c8f4ff, 0.35))
          }
'''+t[j:]
# its chamber is lit better than the corridor, to see it by
rep('alpha(#000000, 0.15), alpha(#000008, 0.6)]))','alpha(#000000, bossShown ? 0.05 : 0.15), alpha(#000008, bossShown ? 0.28 : 0.6)]))')
# ---- the art they replace, and what nothing draws any more
for a in 'slimeA slimeB zombieA zombieB dogSit dogWalkA dogWalkB dogLoaf goblinA goblinB chocoA chocoB batA batB moogleA moogleB cat catLoaf golemArt wyrmArt chaosArt blightArt treantS falconA falconB'.split():
    h='  let %s = [\n'%a; assert t.count(h)==1,a; i=t.index(h); j=t.index('\n  ]\n',i)+5; body=t[:i]+t[j:]
    code='\n'.join(re.sub(r'"[^"]*"','',l.split('//')[0]) for l in body.split('\n')); m=re.search(r'(?<![\w.])%s(?!\w|:)'%a,code); assert not m,(a,code[m.start()-60:m.start()+40]); t=body
open('w90.owl','w').write(t); print({m[1]:len(m[2]) for m in re.finditer(r'  asset ((?:mo|pe|ch|bs)\w+) = base64"([^"]*)"',t)})
