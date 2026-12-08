import re
t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]); t=t.replace(a,b)
rep('  state bashAt = -100\n','''  state bashAt = -100
  // when the Knight last set off, stopped and turned, for his sword and body to ease into it
  state kWalkAt = -100
  state kStopAt = -100
  state kTurnAt = -100
''')
rep('  let kTrain = isKnight && mode == "room"','''  // which way he faces: where he struck, for a moment; else where he last headed
  let kFaceL = isKnight && (T >= swg.at && T - swg.at < 0.9 && swg.all != true ? swg.left : (mode == "room" || mode == "adventure" || mode == "go" || walking) && walkDX < 0)
  let kWalks = isKnight && walking
  when kWalks { kWalkAt = T }
  when isKnight && !walking { kStopAt = T }
  when kFaceL { kTurnAt = T }
  when isKnight && !kFaceL { kTurnAt = T }
  let kTrain = isKnight && mode == "room"''')
rep('    let flip = kS >= 0 ? (kAll ? kSpin : swg.left) : walking','    let flip = kS >= 0 ? (kAll ? kSpin : swg.left) : isKnight && (mode == "room" || mode == "adventure" || mode == "go" || walking) ? kFaceL : walking')
# ---- the carry: an angle from straight up, forward positive, and where the hand is
rep('    let hdTurned = ','''    let kSideW = abs(walkDX) >= abs(walkDY)
    let kUpW = walking && !kSideW && walkDY < 0 && kS < 0
    let kStep = sin(T * 6.283)
    let kGo = walking ? (T < kWalkAt ? 1 : clamp((T - kWalkAt) / 0.2, 0, 1)) : T < kStopAt ? 0 : 1 - clamp((T - kStopAt) / 0.2, 0, 1)
    let kEase = kGo * kGo * (3 - 2 * kGo)
    // standing: up and a little out, breathing; on the move: levelled ahead of him, or out to the side, his arm gently rising and falling
    let kAng = kUpW ? -30 + 2 * kStep : lerp(12 + 2.5 * sin(T * 1.8), kSideW ? 56 - 3 * kStep : 28 - 2 * kStep, kEase)
    let kHX = kUpW ? 3.4 : lerp(20.6, kSideW ? 20 : 20.8, kEase)
    let kHY = (sitting ? 26 : 22.9) + (kUpW ? 1.4 + 0.8 * kStep : lerp(0.25 * sin(T * 1.8), 0.8 * kStep, kEase))
    // from the strike back to the carry
    let kBackK = kS >= 0 ? 0 : kAll || T < swg.at || T - swg.at >= 0.75 ? 1 : clamp((T - swg.at - 0.45) / 0.3, 0, 1)
    let hdTurned = ''')
old=['let lux = kS < 0 ? 0 : flip ? 0 - swg.ux : swg.ux','let luy = kS < 0 ? -1 : swg.uy','let hdx = (kS < 0 ? 20.5 : 12 + 8.5 * lux) * mpx','let hdy = bodyY + (kS < 0 ? 9 : 6.5 + 4.5 * luy) * mpx','let swp = kS < 0 ? 0 : kS < 0.25','let bvx = lux * cos(rad(swp)) - luy * sin(rad(swp))','let bvy = lux * sin(rad(swp)) + luy * cos(rad(swp))']
new=['let lux = flip ? 0 - swg.ux : swg.ux','let luy = swg.uy','let hdx = lerp(12 + 8.5 * lux, kHX, kBackK) * mpx','let hdy = lerp(bodyY + (6.5 + 4.5 * luy) * mpx, kHY * mpx, kBackK)','let swp = kS < 0 ? sw1 : kS < 0.25',
'let bx7 = lerp(lux * cos(rad(swp)) - luy * sin(rad(swp)), sin(rad(kAng)), kBackK)\n              let by7 = lerp(lux * sin(rad(swp)) + luy * cos(rad(swp)), 0 - cos(rad(kAng)), kBackK)\n              let bn7 = max(0.15, sqrt(bx7 * bx7 + by7 * by7))\n              let bvx = bx7 / bn7','let bvy = by7 / bn7']
for a,b in zip(old,new): rep(a,b,2)
# seen from behind: no arm over him, the shield on the other side
rep('if !kBack {\n','if !kBack && !kUpW {\n',2)
t=t.replace('if kSh > 0 && kBack { sprite(kSh == 2 ? hdH2 : hdH1, hdShX,','if kSh > 0 && (kBack || kUpW) { sprite(kSh == 2 ? hdH2 : hdH1, kUpW ? 15.2 * mpx : hdShX,').replace('if kSh > 0 && !kBack { sprite','if kSh > 0 && !kBack && !kUpW { sprite')
# turning round: through his front
rep('kS < 0.25 ? hdU : hdL) : walking ? (','kS < 0.25 ? hdU : hdL) : walking ? (T >= kTurnAt && T - kTurnAt < 0.14 ? hdF : ')
open('w90.owl','w').write(t)
# the panther keeps behind him: she goes round as he turns
i=t.index('  let pnHX = mageX + lerp(21, -27, pnK'); e=t.index('\n',i)
t=t[:i]+'''  let pnTurn = T < kTurnAt ? 1 : clamp((T - kTurnAt) / 0.5, 0, 1)
  let pnSide = max(1 - pnK * pnK * (3 - 2 * pnK), kFaceL ? pnTurn * pnTurn * (3 - 2 * pnTurn) : 1 - pnTurn * pnTurn * (3 - 2 * pnTurn))
  let pnWant = mageX + lerp(-27, 21, pnSide) * mpx
  let pnHX = mode == "adventure" ? pnWant : min(pnWant, W - wall - 84 * pnS)'''+t[e:]
open('w90.owl','w').write(t)

# ---- his arm: upper arm and forearm of one length, bent at the elbow; it only straightens to strike
t=open('w90.owl').read()
t,n=re.subn(r'( +)let shX = kLean \+ .*\n +let shY = .*\n',r"""\1let shX = kLean + (kS >= 0 && lux < -0.5 ? 8 : hdTurned ? 15.8 : 16.9) * mpx
\1let shY = (sitting ? 23.4 : 20.4) * mpx
\1let amD = max(0.1, sqrt(pow(hdx - shX, 2) + pow(hdy - shY, 2)))
\1let amH = sqrt(max(0, pow(2.9 * mpx, 2) - pow(amD / 2, 2)))
\1let elX = (shX + hdx) / 2 - (hdy - shY) / amD * amH
\1let elY = (shY + hdy) / 2 + (hdx - shX) / amD * amH
""",t); assert n==2,n
for w,c in (('3.6','#0a0812'),('2.7','#555d74')):
    rep('line(shX, shY, hdx, hdy, stroke: %s, width: %s * m)'%(c,w),'path([[shX, shY], [elX, elY], [hdx, hdy]], stroke: %s, width: %s * m)\n                circle(elX, elY, %s * m, fill: %s)'%(c,w,float(w)/2,c),2)
rep('line(shX - 0.5 * m, shY, hdx - 0.5 * m, hdy, stroke: #a2acc0, width: 0.8 * m)','path([[shX - 0.4 * m, shY - 0.4 * m], [elX, elY - 0.4 * m], [hdx - 0.3 * m, hdy - 0.5 * m]], stroke: #a2acc0, width: 0.8 * m)',2)
open('w90.owl','w').write(t)
