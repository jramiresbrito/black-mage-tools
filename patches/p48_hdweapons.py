# the mage's staff, the Druid's, the Archer's bow, quiver and arrows, in fine pixels
import json,re
from weapons import FIRE,NAT,BOW,ELF
t=open('w90.owl').read(); A=json.load(open('weapons.json'))
rows=lambda a:'[\n'+',\n'.join('      "%s"'%(r.rstrip('.') or '.') for r in a)+'\n    ]'
P=lambda d:'{'+', '.join('%s: %s'%q for q in d.items())+'}'
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:140]); t=t.replace(a,b)
rep('  let hoodSides = [\n','  // what they fight with\n  let wpArt = {\n'+',\n'.join('    %s: %s'%(k,rows(v)) for k,v in A.items())+'\n  }\n  let hoodSides = [\n')
rep('  // how big his sword, staff or bow is drawn\n','''  let wpStaff = merge(%s, isSage ? {g: #1a4a8a, h: #3a9ae8, i: #8ae0ff, j: #ffffff} : {})
  let wpLiving = merge(%s, job == "elder" ? {a: #4a4438, b: #7a7260, c: #aaa28c, d: #e0d8c0} : {})
  let wpBow = indexOf(owned, "elven") >= 0 ? %s : merge(%s, indexOf(owned, "yew") >= 0 ? {a: #34100c, b: #642418, c: #984428, d: #d07a48} : {})
  // the feathers in his quiver show the arrow he'll shoot
  let wpFl = shotEl == "plain" || shotEl == "none" ? #d83a3a : elCol[shotEl]
  let wpQuiv = merge(wpBow, {a: #2e1a10, b: #543420, c: #7c5232, d: #a87848, r: #3a1e14, s: #64381f, t: #8e5a34, m: mix(wpFl, #000000, 0.45), n: wpFl, p: mix(wpFl, #ffffff, 0.45)})
  let wpTip = isDruid ? #7ae0a8 : isSage ? #8ae0ff : #ff9a3a
  // how big his sword, staff or bow is drawn
'''%(P(FIRE),P(NAT),P(ELF),P(BOW)))
def blocks(head):
    "each block that starts with this line: (start, end, indent, body start, body end)"
    r=[]
    for m in re.finditer(r'( *)'+re.escape(head)+r'\n',t):
        e=re.compile(r'^'+m[1]+r'\}\n',re.M).search(t,m.end()); r.append((m.start(),e.end(),m[1],m.end(),e.start()))
    return r
def inner(head,n,f):
    global t
    L=blocks(head); assert len(L)==n,(len(L),head)
    for s,e,ind,b0,b1 in reversed(L): t=t[:b0]+''.join(ind+'  '+l+'\n' for l in f(t[b0:b1]).strip('\n').split('\n'))+t[b1:]
kind=lambda b:('living','wpLiving') if '#7a5a34' in b else ('staff','wpStaff')
# ---- the staffs
inner('scale(wpK, wpK, 18.9 * mpx, bodyY + 9.7 * mpx) {',4,lambda b:'''rotate(8.7, 18.9 * mpx, bodyY + 9.7 * mpx) {
  sprite(wpArt.%s, (18.9 - 5.33) * mpx, bodyY - 10.3 * mpx, 0.4 * mpx, palette: %s)
  circle(18.9 * mpx, bodyY - 5.6 * mpx, (5.4 + 0.5 * sin(T * 2.4)) * mpx, fill: radial(18.9 * mpx, bodyY - 5.6 * mpx, 6 * mpx, [alpha(wpTip, 0.4), alpha(wpTip, 0)]))
}'''%kind(b))
inner('scale(wpK, wpK, sx5, sy5) {',4,lambda b:'''rotate(sa5, sx5, sy5) {
  sprite(wpArt.%s, sx5 - 5.33 * mpx, sy5 - 20 * mpx, 0.4 * mpx, palette: %s)
  circle(sx5, sy5 - 15.2 * mpx, (6 + atkPull * 5) * mpx, fill: radial(sx5, sy5 - 15.2 * mpx, (6 + atkPull * 5) * mpx, [alpha(wpTip, 0.8), alpha(wpTip, 0)]))
}'''%kind(b))
# ---- the bow, bent as he draws it
L=blocks('for w5 in [0, 1] {'); assert len(L)==2
for s,e,ind,b0,b1 in reversed(L):
    t=t[:s]+ind+'scale(1 + atkPull * 0.18, 1 - atkPull * 0.08, bx5, by5) { sprite(wpArt.bow, bx5 - 5.87 * mpx, by5 - 11.33 * mpx, 0.4 * mpx, palette: wpBow) }\n'+t[e:]
rep('let bt5 = (2.4 + atkPull * 1.6) * mpx','let bt5 = (4.2 + atkPull * 0.75) * mpx',2)
rep('path([[bx5 - bt5, by5 - 10.5 * mpx], [bx5 - bt5 - bk5 * 7 * mpx, by5], [bx5 - bt5, by5 + 10.5 * mpx]]','path([[bx5 - bt5, by5 - (10.3 - atkPull * 0.8) * mpx], [bx5 - bt5 - bk5 * 5.6 * mpx, by5], [bx5 - bt5, by5 + (10.3 - atkPull * 0.8) * mpx]]',2)
rep('let bn5 = bx5 - bt5 - bk5 * 7 * mpx','let bn5 = bx5 - bt5 - bk5 * 5.6 * mpx',2)
rep('translate(-3.6 * mpx, 2 * mpx) {','translate(-5 * mpx, 3 * mpx) {',2)
inner('scale(wpK, wpK, 22 * mpx, bodyY + 7 * mpx) {',2,lambda b:'''rotate(7, 24.1 * mpx, bodyY + 6 * mpx) {
  line(19.9 * mpx, bodyY - 4.3 * mpx, 19.9 * mpx, bodyY + 16.3 * mpx, stroke: alpha(#f4f0e0, 0.85), width: 1)
  sprite(wpArt.bow, 18.23 * mpx, bodyY - 5.33 * mpx, 0.4 * mpx, palette: wpBow)
}''')
# ---- the quiver: behind him, or on his back when that's what we see; the cape too, with folds in it
q=re.compile(r'( +)if isArcher \{\n +rect\(1\.5 \* mpx, bodyY - 1 \* mpx.*\n.*\n +for k in range\(3\) \{\n.*\n +\}\n +\}\n'); assert len(q.findall(t))==2
t=q.sub(lambda m:m[1]+'if isArcher && !chUp {\n'+m[1]+'  rotate(-14, 4.5 * mpx, bodyY + 2 * mpx) { sprite(wpArt.quiver, 0.6 * mpx, bodyY - 6 * mpx, 0.33 * mpx, palette: wpQuiv) }\n'+m[1]+'}\n',t)
c=re.compile(r'( +)if hasCape && !isKnight \{\n(?: +path\(.*\n){2} +\}\n'); assert len(c.findall(t))==2
cape='''path([[5 * mpx, bodyY + 3 * mpx], [19 * mpx, bodyY + 3 * mpx], [22 * mpx, bodyY + 14.6 * mpx], [17 * mpx, bodyY + 15.4 * mpx], [12 * mpx, bodyY + 14.8 * mpx], [7 * mpx, bodyY + 15.4 * mpx], [2 * mpx, bodyY + 14.6 * mpx]], closed: true, fill: linear(2 * mpx, 0, 22 * mpx, 0, [#3a4ab0, #24307a, #141c50]), stroke: #0a0812, width: 0.8 * mpx)
for k in range(4) { line((7.4 + k * 3) * mpx, bodyY + 5 * mpx, (5 + k * 4.7) * mpx, bodyY + 14.4 * mpx, stroke: alpha(k % 2 == 0 ? #0e1440 : #5a6ad0, 0.7), width: 0.7 * mpx) }
path([[2.2 * mpx, bodyY + 14 * mpx], [7 * mpx, bodyY + 14.8 * mpx], [12 * mpx, bodyY + 14.2 * mpx], [17 * mpx, bodyY + 14.8 * mpx], [21.8 * mpx, bodyY + 14 * mpx]], stroke: #e0b050, width: mpx)'''
ci=lambda ind:''.join(ind+'  '+l+'\n' for l in cape.split('\n'))
t=c.sub(lambda m:m[1]+'if hasCape && !isKnight && !chUp {\n'+ci(m[1])+m[1]+'}\n',t)
b=re.compile(r'( +)sprite\(chHd, 0 - 2 \* mpx, headY - pop.*\n'); assert len(b.findall(t))==2
t=b.sub(lambda m:m[1]+'if hasCape && chUp {\n'+ci(m[1])+m[1]+'}\n'+m[1]+'if isArcher && chUp { rotate(16, 12 * mpx, bodyY + 4 * mpx) { sprite(wpArt.quiver, 8.4 * mpx, bodyY - 4 * mpx, 0.33 * mpx, palette: wpQuiv) } }\n'+m[0],t)
# ---- arrows with feathers
i=t.index('            for q in [-1, 1] { line(axn - ux * 9 * mpx'); e=t.index('\n',i)
t=t[:i]+'            for q in [-1, 1] { path([[axn - ux * 6.5 * mpx, ayn - uy * 6.5 * mpx], [axn - (ux * 8.5 - q * uy * 1.7) * mpx, ayn - (uy * 8.5 + q * ux * 1.7) * mpx], [axn - (ux * 11 - q * uy * 1.7) * mpx, ayn - (uy * 11 + q * ux * 1.7) * mpx], [axn - ux * 9.4 * mpx, ayn - uy * 9.4 * mpx]], closed: true, fill: q < 0 ? ec : #f4ead0) }'+t[e:]
open('w90.owl','w').write(t)
