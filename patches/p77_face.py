# in a fight, the heroes face what they fight: left, right, up or down, as they strike and between blows.
# usage: p77_face.py in.owl out.owl
import sys,re
t=open(sys.argv[1]).read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),n,a[:160]); t=t.replace(a,b)
def sub(a,b,n=1):
    global t
    t,c=re.subn(a,b,t); assert c==n,(c,n,a[:160])
# ---- which way: one answer, read by everything that draws him
block=('''  // What he fights, as [x, y]: what he's striking; out there, the last he struck of what's alive, or the nearest; a moment
  // more, where he struck.
  let swT = isKnight && T >= swg.at && swg.all != true ? T - swg.at : 100
  let svT = T >= sv.at ? T - sv.at : 100
  let heX = mageX + sprW / 2
  let heY = mageY + sprH * 0.6
  let fFoe = foeLive && T < fv.until && abs(kDX) < W ? [foePX + foeW / 2, foePY + foeH / 2] : []
  let fBoss = bossLive && bIn > 0.3 && abs(kBX) < W ? [bossCX, bossCY] : []
  let fFromX = svT < 4 ? sv.tx : swT < 4 ? heX + swg.ux * 24 * mpx : heX
  let fFromY = svT < 4 ? sv.ty : swT < 4 ? heY + swg.uy * 24 * mpx : heY
  let fNear = len(fFoe) == 0 ? fBoss : len(fBoss) == 0 ? fFoe : isDruid ? (focus == "foe" ? fFoe : fBoss) : pow(fFoe[0] - fFromX, 2) + pow(fFoe[1] - fFromY, 2) < pow(fBoss[0] - fFromX, 2) + pow(fBoss[1] - fFromY, 2) ? fFoe : fBoss
  let fIdle = mode == "adventure" ? !av.fainted : !walking && doing == ""
  let fAim = atkT >= 0 ? [atkX, atkY] : swT < 0.45 ? [heX + swg.ux * 50, heY + swg.uy * 50] : !fIdle ? [] : mode == "adventure" && len(fNear) > 0 ? fNear : svT < 2 ? [sv.tx, sv.ty] : swT < 2 ? [heX + swg.ux * 50, heY + swg.uy * 50] : []
  let fX = len(fAim) == 0 ? 0 : fAim[0] - heX
  let fY = len(fAim) == 0 ? 0 : fAim[1] - heY
  // U, D, L or R; it takes a little more to change it than to keep it
  state fKeep = ""
  let fDir = len(fAim) == 0 ? "" : abs(fY) > abs(fX) * (fKeep == "U" || fKeep == "D" ? 0.8 : 1.1) ? (fY < 0 ? "U" : "D") : fX < 0 ? "L" : "R"
  on fDir { fKeep = fDir }
  // he walks facing it too, but turns his back to walk away
  let fAway = walking && (walkDX * fX + walkDY * fY) < -0.3 * sqrt((walkDX * walkDX + walkDY * walkDY) * (fX * fX + fY * fY))
  let face = fDir != "" && (atkT >= 0 || swT < 0.45 || !fAway) ? fDir : !walking ? "" : abs(walkDX) >= abs(walkDY) ? (walkDX < 0 ? "L" : "R") : walkDY < 0 ? "U" : "D"
  let faceS = face == "L" || face == "R"
  // a shot straight up or down: U or D, and how far it leans from that, in degrees
  let atkV = atkT >= 0 && !faceS ? face : ""
  let atkU = clamp((atkX - heX) / max(abs(atkY - heY), 1), -0.9, 0.9)
  let atkW = atkU * 57.3 / (1 + 0.28 * atkU * atkU)
  // then the Archer turns so as to aim past his head, on the side it's on: the bow arm's lean, and the hand
  let bowA = max(10, abs(atkW))
  let bowX = (atkV == "U" ? 17.6 : 15.8) + 5.2 * sin(rad(bowA))
  let bowY = (atkV == "U" ? 19.5 : 21.7) + (atkV == "U" ? -5.2 : 5.2) * cos(rad(bowA))
''')
# a let reads only what's above it, and the Knight's facing comes first: this goes above that, and what it reads above this
up=''
for k in ('cTrain','vlAt','vlOn','atkT','atkX','atkY'):
    m=re.search(r'(?m)^  let %s = .*\n'%k,t); assert m,k; up+=m[0]; t=t.replace(m[0],'',1)
rep('  // which way he faces: where he struck, for a moment; else where he last headed\n',up+block+'  // which way the Knight faces: what he fights; else where he last headed\n')
# ---- his pose
rep('walking ? (abs(walkDX) >= abs(walkDY) ? (step == 0 ? "sideA" : "sideB") : "front") : mode == "room" && rAct.k == "craft"','face != "" ? (faceS ? (step == 0 ? "sideA" : "sideB") : "front") : mode == "room" && rAct.k == "craft"')
rep('  let flip = atkT >= 0 ? atkL : ','  let flip = atkT >= 0 ? face == "L" || isArcher && atkV != "" && atkL : ')
rep('? kFaceL : walking ? walkDX < 0 : mode == "room"','? kFaceL : fDir != "" ? face == "L" : walking ? walkDX < 0 : mode == "room"')
rep('  let chSide = atkT >= 0 || poseKey == "sideA" || poseKey == "sideB"','  let chSide = faceS && !isKnight || poseKey == "sideA" || poseKey == "sideB"')
rep('  let chUp = walking && !casting && !chSide && walkDY < 0','  let chUp = face == "U" && (fDir != "" || !casting)')
sub(r'  let chB = atkT >= 0 \? \(atkT < \(isArcher \? 0\.26 : 0\.22\) \? "A0" : "A1"\) : chSide \? \(walking \? (\[[^\]]*\]\[chQ\]) : poseKey',
    r'  let chB = atkV == "U" ? (!isArcher && atkT >= 0.22 ? "BC" : "B") : atkV == "D" ? (isArcher ? "CN" : atkT < 0.22 ? "C" : "F") : atkT >= 0 ? (atkT < (isArcher ? 0.26 : 0.22) ? "A0" : "A1") : chUp && casting ? "BC" : faceS && casting ? "A1" : chSide ? (walking ? \1 : faceS ? "S0" : poseKey')
rep(': chUp ? ["BW", "B", "BX", "B"][chQ] : poseKey',': chUp ? (walking ? ["BW", "B", "BX", "B"][chQ] : "B") : poseKey')
rep('  let cpF = get(cpFrame, chB, 0)','  let cpF = get(cpFrame, chB == "BC" ? "B" : chB, 0)')
rep('  let hF = max(0, indexOf(["F", "FW", "FX"','  // BC, his back with his arms up, is C with B\'s back over it; CN is C without its arms\n  let hF = chB == "BC" || chB == "CN" ? 10 : max(0, indexOf(["F", "FW", "FX"')
# what he carries as he casts from the side, which isn't a blow
rep('BX: [18.63, 9.35, 9]}\n','BX: [18.63, 9.35, 9], A1: [19.6, 3.6, 7]}\n'); rep('BX: [18.9, 9.83, 8.7]}, chB','BX: [18.9, 9.83, 8.7], A1: [19.6, 3.4, 20], BC: [20, -0.6, 8.7]}, chB')
rep('if chSide { translate(-2 * q_mpx, 14.933','if chSide && len(stP) > 3 { translate(-2 * q_mpx, 14.933',6)
t=t.replace('if chSide && len(stP) > 3 { translate(-2 * q_mpx, 14.933 * q_mpx) { scale(q_hdPx, q_hdPx, 0, 0) { clip(bwP','if chSide && len(bwP) > 3 { translate(-2 * q_mpx, 14.933 * q_mpx) { scale(q_hdPx, q_hdPx, 0, 0) { clip(bwP')
# ---- the Knight, between blows
rep('swg.left : (mode == "room"','swg.left : fDir != "" ? face == "L" : (mode == "room"')
rep(': walking ? (T >= kTurnAt && T - kTurnAt < 0.14 ? 0 : abs(walkDX) >= abs(walkDY) ? [7, 10, 9, 8][floor(T * 8) % 4] : walkDY < 0 ? [5, 4, 6, 4][floor(T * 8) % 4] : [1, 0, 2, 0][floor(T * 8) % 4])',': face != "" ? (T >= kTurnAt && T - kTurnAt < 0.14 ? 0 : faceS ? (walking ? [7, 10, 9, 8][floor(T * 8) % 4] : 7) : face == "U" ? (walking ? [5, 4, 6, 4][floor(T * 8) % 4] : 4) : walking ? [1, 0, 2, 0][floor(T * 8) % 4] : 0)')
rep('  let kSideW = abs(walkDX) >= abs(walkDY)\n','  let kSideW = face == "" ? abs(walkDX) >= abs(walkDY) : faceS\n')
rep('  let kUpW = walking && !kSideW && walkDY < 0 && kS < 0','  let kUpW = face == "U" && kS < 0')
rep('|| walking && abs(walkDX) >= abs(walkDY)\n','|| faceS && (kS < 0 || walking)\n')
rep('    let kStep = sin(q_T * 6.283)','    let kStep = sin(q_T * 6.283) * (q_walking ? 1 : 0.25)')
# ---- the blow itself
m=re.search(r'\n( *)translate\(0 - 2 \* q_mpx, 14\.933 \* q_mpx\) \{ scale\(q_hdPx, q_hdPx, 0, 0\) \{ clip\(0, 0, 59, 43\) \{ (.*) \} \} \}\n',t); line=m[0]; assert t.count(line)==2,t.count(line)
back=m[2].replace('(hF % 7)','3').replace('floor(hF / 7)','0')
bk='if chB == "BC" { clip(isArcher ? 24 : 27, 0, isArcher ? 22 : 17, 43) { '+back+' } if isArcher { clip(0, 19, 59, 24) { '+back+' } } } '
elbow='if q_isArcher && atkV == "U" { translate(-3, 0) { clip(17, 7, 10, 9) { '+m[2].replace('(hF % 7)','4').replace('floor(hF / 7)','1')+' } } } '
t=t.replace(line,line.replace('clip(0, 0, 59, 43) { '+m[2]+' }','if chB == "CN" { clip(0, 11, 59, 32) { '+m[2]+' } clip(25, 0, 20, 11) { '+m[2]+' } } else { clip(0, 0, 59, 43) { '+m[2]+' } } '+bk+elbow))
# the other, its hand on the string, then let go
draw='translate((q_atkT < 0.26 ? bowX - (4 + 4.5 * atkPull) * sin(rad(bowA)) : 10) * q_mpx, (q_atkT < 0.26 ? bowY - (4 + 4.5 * atkPull) * cos(rad(bowA)) : 21) * q_mpx) { scale(q_hdPx, q_hdPx, 0, 0) { translate(-32, -9.5) { clip(17, 7, 18, 6) { '+m[2].replace('(hF % 7)','4').replace('floor(hF / 7)','1')+' } } } }\n'
# the bow arm, from the side view, turned to where he aims
arm='translate((atkV == "U" ? 17.6 : 15.8) * q_mpx, (atkV == "U" ? 19.5 : 21.7) * q_mpx) { rotate(atkV == "U" ? bowA - 90 : 90 - bowA, 0, 0) { scale(q_hdPx, q_hdPx, 0, 0) { translate(-41, -12) { clip(41, 7, 16, 10) { '+m[2].replace('(hF % 7)','5').replace('floor(hF / 7)','1')+' } } } } }\n'
rep('translate(mx + atkP * atkD * q_mpx + (flip ? q_sprW : 0), my - hop) {','translate(mx + (atkV == "" ? atkP * atkD * q_mpx : 0) + (flip ? q_sprW : 0), my - hop + (atkV == "" ? 0 : atkV == "U" ? 0 - atkP : atkP) * q_mpx) {',2)
A='clamp((q_atkT - 0.22) / 0.09, 0, 1)'
rep(f'let sa5 = q_atkT < 0.22 ? -38 : lerp(-10, 64, {A})',f'let sa5 = atkV == "U" ? (q_atkT < 0.22 ? 35 : lerp(35, atkW, {A})) : atkV == "D" ? (q_atkT < 0.22 ? -15 : lerp(60, 180 - atkW, {A})) : q_atkT < 0.22 ? -38 : lerp(-10, 64, {A})',4)
rep('let sx5 = (q_atkT < 0.22 ? 5.4 : 19.6) * q_mpx','let sx5 = (atkV != "" ? ((atkV == "U") == (q_atkT < 0.22) ? 18.9 : 20) : q_atkT < 0.22 ? 5.4 : 19.6) * q_mpx',4)
rep('let sy5 = (q_atkT < 0.22 ? 19 : 19.4) * q_mpx','let sy5 = (atkV != "" ? ((atkV == "U") == (q_atkT < 0.22) ? 25.7 : 15.4) : q_atkT < 0.22 ? 19 : 19.4) * q_mpx',4)
rep('if q_atkT >= 0.22 && q_atkT < 0.42 {','if q_atkT >= 0.22 && q_atkT < 0.42 && atkV != "U" {',4)
# the bow: side on as it was; below him in front of him; above him beyond him, so drawn before he is
a=t.index('                let bx5 = 19.6 * q_mpx\n'); L=t.rfind('if q_atkT >= 0 {\n',0,a); e=t.index('} else {',a); blk=t[L+len('if q_atkT >= 0 {\n'):e].rstrip()+'\n'
blk=re.sub(r'(?m)^ *','',blk); body=blk
new=body.replace('let bx5 = 19.6 * q_mpx','let bx5 = (atkV == "" ? 19.6 : bowX) * q_mpx').replace('let by5 = 19.6 * q_mpx','let by5 = (atkV == "" ? 19.6 : bowY) * q_mpx').replace('rotate(atkA, bx5, by5)','rotate(atkV == "" ? atkA : atkV == "U" ? bowA - 90 : 90 - bowA, bx5, by5)')
assert new.count('atkV')==4,new.count('atkV')
out=[];i=0
for m in re.finditer(r'if q_atkT >= 0 \{\n *let bx5 = 19\.6 \* q_mpx\n',t):
    e=t.index('} else {',m.start()); assert re.sub(r'(?m)^ *','',t[m.start():e]).rstrip()=='if q_atkT >= 0 {\n'+body.rstrip()
    out+= [t[i:m.start()],'if q_atkT >= 0 {\nif atkV != "U" {\n'+new+'if atkV == "D" { '+arm+draw+'}\n}\n']; i=e
t=''.join(out)+t[i:]; assert len(out)==4
rep('if q_isArcher && !chUp {','if q_isArcher && atkV == "U" {\n// past him, the bow\n'+new+arm+'}\nif q_isArcher && !chUp {',2)
# what he shoots comes from its point
rep('let ox = q_mageX + q_sprW / 2 + atkD * (q_isArcher','let ox = q_mageX + q_sprW / 2 + (atkV != "" ? (q_isArcher ? atkD * (bowX - 12) : atkV == "U" ? 8 : 7) : atkD * (q_isArcher'); 
rep('hasStaff || q_isDruid ? 17 : 10) * q_mpx\n      let oy = q_mageY + (q_isArcher','hasStaff || q_isDruid ? 17 : 10)) * q_mpx\n      let oy = q_mageY + (atkV != "" && q_isArcher ? bowY : atkV == "U" ? 3 : atkV == "D" ? 36 : q_isArcher')
rep('rect(q_mageX + q_sprW / 2 - atkD * 14 * q_mpx + cos','rect(q_mageX + q_sprW / 2 + (atkV == "" ? 0 - atkD * 14 : atkV == "U" ? 14 : 5) * q_mpx + cos'); rep('q_mageY + 6 * q_mpx + sin(ga) * gk','q_mageY + (atkV == "U" ? 16 : 6) * q_mpx + sin(ga) * gk')
# what went in unindented, indented by its braces
def tidy(s,base):
    d=0; o=[]
    for l in s.split('\n'):
        l=l.strip(); c=len(l)-len(l.lstrip('}')); o.append(' '*(base+2*(d-c))+l if l else l); d+=l.count('{')-l.count('}')
    return '\n'.join(o)
L=t.split('\n'); i=0; done=0
while i<len(L):
    if L[i].startswith(('if q_isArcher && atkV == "U" {','if atkV != "U" {')) or L[i].rstrip().endswith('if q_isArcher && atkV == "U" {'):
        base=len(L[i])-len(L[i].lstrip()) or len(L[i-1])-len(L[i-1].lstrip())+2; d=0; j=i
        while True:
            d+=L[j].count('{')-L[j].count('}'); j+=1
            if d==0: break
        L[i:j]=tidy('\n'.join(L[i:j]),base).split('\n'); i=j; done+=1
        if L[i].startswith('if q_isArcher && !chUp'): L[i]=' '*base+L[i]
        elif L[i].startswith('} else {'): L[i]=' '*(base-2)+L[i]
    else: i+=1
assert done==4,done
t='\n'.join(L)
open(sys.argv[2],'w').write(t)
