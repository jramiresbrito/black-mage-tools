import json,re
from knightart import PAL
t=open('w90.owl').read(); F=json.load(open('knight.json'))
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]); t=t.replace(a,b)
# ---- the panther at 0.7
rep('  let pnS = 0.52 * mpx\n','  let pnS = 0.364 * mpx\n'); rep('lerp(19, -38, pnK','lerp(21, -27, pnK')
# ---- the Knight's art
art='  // the Knight in fine pixels: the old 24x32 box, 2.5 to a pixel, with room round it for his plume\n'
for k,v in F.items(): art+='  let hd%s = [\n%s\n  ]\n'%(k,',\n'.join('    "%s"'%(r.rstrip('.') or '.') for r in v))
art+='  let hdPal = {'+', '.join('%s: %s'%q for q in PAL.items())+'}\n  let hdShut = merge(hdPal, {e: hdPal.j, w: hdPal.j, f: #6a4030})\n'
rep('  let hoodSides = [\n',art+'  let hoodSides = [\n')
# which pose
rep('    let headY = sitting ? 3 * mpx : 0\n','''    let headY = sitting ? 3 * mpx : 0
    let hdPx = 0.4 * mpx
    let hdArt = kBack ? hdB : kS >= 0 ? (kAll || !kSide ? (kS < 0.3 ? hdF : hdFW) : kS < 0.25 ? hdU : hdL) : walking ? (abs(walkDX) >= abs(walkDY) ? [hdS0, hdS1, hdS2, hdS3][floor(T * 8) % 4] : walkDY < 0 ? [hdBW, hdB, hdBX, hdB][floor(T * 8) % 4] : [hdFW, hdF, hdFX, hdF][floor(T * 8) % 4]) : sitting ? hdT : hdF
    let hdTurned = kS >= 0 && kSide && !kAll || walking && abs(walkDX) >= abs(walkDY)
''')
hd=lambda a,x,y,p,px='hdPx':'sprite(%s, %s - 2 * mpx, %s - 2.667 * mpx, %s, palette: %s)'%(a,x,y,px,p)
# ---- in the room and in the corridor
t,n=re.subn(r'( +)(sprite\(head, kLean, headY - pop, mpx, palette: .*\))\n',r'\1if !isKnight { \2 }\n',t); assert n==2
t,n=re.subn(r'( +)(sprite\(body, 0, bodyY, mpx, palette: .*\))\n',r'\1if !isKnight { \2 }\n',t); assert n==2
rep('if hasCape {','if hasCape && !isKnight {',2); rep('if hasStaff {','if hasStaff && !isKnight {',2)
rep('if job == "white" || wild || isKnight {','if job == "white" || wild {',3)
a="// a plume, the visor's edge, the shield, the sword in his hand\n"; assert t.count(a)==2
p=0
for _ in range(2):
    i=t.index(a,p); j=t.index('// the way he strikes as drawn',i)
    ind=' '*(i-t.rindex('\n',0,i)-1)
    new='''// him whole; the shield, behind him when his back's turned; then the arm with the sword
let hdShX = (hdTurned ? 2.4 : 0.8) * mpx
let hdShY = (sitting ? 21 : 18.5) * mpx
if kSh > 0 && kBack { sprite(kSh == 2 ? hdH2 : hdH1, hdShX, hdShY, hdPx, palette: hdPal) }
%s
if kSh > 0 && !kBack { sprite(kSh == 2 ? hdH2 : hdH1, kLean + hdShX, hdShY, hdPx, palette: hdPal) }
'''%hd('hdArt','kLean','0','shut ? hdShut : hdPal')
    new=''.join(ind+l+'\n' for l in new.strip('\n').split('\n')).lstrip()
    t=t[:i]+new+ind+t[j:]; p=i+len(new)+10
    # the hand
    for x,y in (('let hdx = (kS < 0 ? 20 : 12 + 8 * lux) * mpx','let hdx = (kS < 0 ? 20.5 : 12 + 8.5 * lux) * mpx'),('let hdy = bodyY + (kS < 0 ? 7 : 6 + 4 * luy) * mpx','let hdy = bodyY + (kS < 0 ? 9 : 6.5 + 4.5 * luy) * mpx')):
        q=t.index(x,p); t=t[:q]+y+t[q+len(x):]
    q=t.index('line(hdx - bvx * 3 * mpx',p); e=t.index('circle(hdx, hdy, 1.3 * mpx, fill: pal.g)',q)+len('circle(hdx, hdy, 1.3 * mpx, fill: pal.g)')
    sw='''let bl = (kdur.sword <= 0 ? 8 : 17) * mpx
let shX = kLean + (kS >= 0 && lux < -0.5 ? 8 : 17.4) * mpx
let shY = bodyY + 5 * mpx
let m = mpx
// the sword: its glow, the blade in two lights, guard, grip and pommel
if kEl != "" { line(hdx, hdy, hdx + bvx * bl, hdy + bvy * bl, stroke: alpha(bc, 0.28 + 0.1 * sin(T * 6)), width: 4.6 * m) }
path([bq(1.4 * m, -1.5 * m), bq(bl - 2.4 * m, -1.3 * m), bq(bl + 0.6 * m, 0), bq(bl - 2.4 * m, 1.3 * m), bq(1.4 * m, 1.5 * m)], closed: true, fill: #0a0812)
path([bq(1.6 * m, -1 * m), bq(bl - 2.5 * m, -0.9 * m), bq(bl, 0), bq(1.6 * m, 0)], closed: true, fill: bc)
path([bq(1.6 * m, 0), bq(bl, 0), bq(bl - 2.5 * m, 0.9 * m), bq(1.6 * m, 1 * m)], closed: true, fill: mix(bc, #20283c, 0.42))
line(hdx + bvx * 2 * m, hdy + bvy * 2 * m, hdx + bvx * (bl - 5 * m), hdy + bvy * (bl - 5 * m), stroke: alpha(#ffffff, 0.75), width: 0.4 * m)
line(bq(-3.6 * m, 0)[0], bq(-3.6 * m, 0)[1], hdx, hdy, stroke: #0a0812, width: 2.2 * m)
line(bq(-3.4 * m, 0)[0], bq(-3.4 * m, 0)[1], hdx, hdy, stroke: #6a4226, width: 1.3 * m)
circle(bq(-4 * m, 0)[0], bq(-4 * m, 0)[1], 1.3 * m, fill: #d8a032, stroke: #0a0812, width: 0.4 * m)
line(bq(1.5 * m, -3.3 * m)[0], bq(1.5 * m, -3.3 * m)[1], bq(1.5 * m, 3.3 * m)[0], bq(1.5 * m, 3.3 * m)[1], stroke: #0a0812, width: 2.1 * m)
line(bq(1.5 * m, -3 * m)[0], bq(1.5 * m, -3 * m)[1], bq(1.5 * m, 3 * m)[0], bq(1.5 * m, 3 * m)[1], stroke: #d8a032, width: 1.3 * m)
// his arm, down from the pauldron, and the gauntlet
if !kBack {
  line(shX, shY, hdx, hdy, stroke: #0a0812, width: 3.6 * m)
  line(shX, shY, hdx, hdy, stroke: #555d74, width: 2.7 * m)
  line(shX - 0.5 * m, shY, hdx - 0.5 * m, hdy, stroke: #a2acc0, width: 0.8 * m)
}
circle(hdx, hdy, 1.9 * m, fill: #7c869e, stroke: #0a0812, width: 0.5 * m)
circle(hdx - 0.5 * m, hdy - 0.6 * m, 0.7 * m, fill: #c8d0de)'''
    # a point a along the blade, b across it, written out: a let can't be called
    X=lambda a,b:'hdx + bvx * (%s) - bvy * (%s)'%(a,b)
    Y=lambda a,b:'hdy + bvy * (%s) + bvx * (%s)'%(a,b)
    sw=re.sub(r'bq\(([^,()]+), ([^()]+?)\)\[0\]',lambda m:X(m[1],m[2]),sw)
    sw=re.sub(r'bq\(([^,()]+), ([^()]+?)\)\[1\]',lambda m:Y(m[1],m[2]),sw)
    sw=re.sub(r'bq\(([^,()]+), ([^()]+?)\)',lambda m:'[%s, %s]'%(X(m[1],m[2]),Y(m[1],m[2])),sw)
    t=t[:q]+sw.replace('\n','\n'+ind)+t[e:]
t,n=re.subn(r'if petting \{\n( +)for e in \[6, 14\]',r'if petting && !isKnight {\n\1for e in [6, 14]',t); assert n==1,n
# ---- asleep, and out cold
t,n=re.subn(r'( +)sprite\(head, -sprW / 2, -sprH / 2, mpx, palette: pal\)\n +sprite\(bodyFront, -sprW / 2, -sprH / 2 \+ 16 \* mpx, mpx, palette: palShut\)\n',
 lambda m:m[1]+'if isKnight {\n'+m[1]+'  '+hd('hdF','-sprW / 2','-sprH / 2','hdShut')+'\n'+m[1]+'} else {\n'+''.join('  '+l+'\n' for l in m[0].rstrip('\n').split('\n'))+m[1]+'}\n',t); assert n==2
# ---- the bench
i=t.index('        sprite(head, benchX - 12 * mpx, bt, mpx, palette: pal)\n'); j=t.index('        if kPush5 {\n',i)
t=t[:i]+'        '+hd('hdFN','benchX - 12 * mpx','bt','kPush5 || blink ? hdShut : hdPal')+'\n'+t[j:]
rep('rect(benchX - 6 * mpx, bt + 18.6 * mpx, 2.4 * mpx','rect(benchX - 4 * mpx, bt + 16.2 * mpx, 2.2 * mpx'); rep('rect(benchX + 3.6 * mpx, bt + 18.6 * mpx, 2.4 * mpx','rect(benchX + 1.8 * mpx, bt + 16.2 * mpx, 2.2 * mpx')
rep('rect(benchX - 1.5 * mpx, bt + 18.8 * mpx, 3 * mpx, mpx,','rect(benchX - 1.2 * mpx, bt + 16.8 * mpx, 2.4 * mpx, 0.8 * mpx,')
rep('let by5 = bt + (22.5 - kLift * 11) * mpx','let by5 = bt + (23 - kLift * 14.5) * mpx'); rep('[benchX + sd * 7 * mpx, bt + 22.5 * mpx]','[benchX + sd * 5.6 * mpx, bt + 20.5 * mpx]',2)
rep('bt + (20 - bp5 * 4) * mpx','bt + (17 - bp5 * 4) * mpx')
# ---- Status
rep('          sprite(head, 0, 0, 3, palette: pal)\n','          if isKnight {\n            sprite(hdF, -6, -8, 1.2, palette: blink ? hdShut : hdPal)\n          } else {\n          sprite(head, 0, 0, 3, palette: pal)\n')
a='            sprite(hoodSides, 0, 48, 3, palette: pal)\n          }\n'; rep(a,a+'          }\n')
open('w90.owl','w').write(t)
