import re
t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:110]); t=t.replace(a,b)
# where what he strikes is, from his middle
rep('''  let kDX = foePX + foeW / 2 - advPX - sprW / 2
  let kDist = sqrt(kDX * kDX + pow(foePY + foeH / 2 - advPY - sprH * 0.6, 2))
  let kBX = bossCX - advPX - sprW / 2
  let kNear = mode != "adventure" || kDist <= 27 * mpx
''','''  let kDX = foePX + foeW / 2 - mageX - sprW / 2
  let kDY = foePY + foeH / 2 - mageY - sprH * 0.6
  let kDist = max(1, sqrt(kDX * kDX + kDY * kDY))
  let kBX = bossCX - advPX - sprW / 2
  let kBY = bossCY - advPY - sprH * 0.6
  let kBD = max(1, sqrt(kBX * kBX + kBY * kBY))
  let kNear = mode != "adventure" || kDist <= 27 * mpx
''')
rep('state swing = {at: -100, left: false}','// a swing: when, and which way (ux, uy)\n  state swing = {at: -100, left: false, ux: 1, uy: 0}')
# monsters: come up from whichever side he's on
rep('mtx: clamp(foePX + foeW / 2 - (kDX > 0 ? 1 : -1) * 24 * mpx - sprW / 2, ax0, walkMaxX), mty: clamp(foePY + foeH - sprH, y0, y1), mat: T})','mtx: clamp(foePX + foeW / 2 - kDX / kDist * 24 * mpx - sprW / 2, ax0, walkMaxX), mty: clamp(foePY + foeH / 2 - kDY / kDist * 24 * mpx - sprH * 0.6, y0, y1), mat: T})\n        } else if mode != "adventure" && canGo && roomy && kDist > 32 * mpx {\n          go = {at: T, fx: mageX, fy: mageY, tx: clamp(foePX + foeW / 2 - kDX / kDist * 24 * mpx - sprW / 2, x0, x1), ty: clamp(foePY + foeH / 2 - kDY / kDist * 24 * mpx - sprH * 0.6, y0, y1), hold: 3}')
rep('swing = {at: T, left: kDX < 0}','swing = {at: T, left: kDX < 0, ux: kDX / kDist, uy: kDY / kDist}')
rep('swing = {at: T, left: mode == "adventure" ? kDX < 0 : foePX < mageX}','swing = {at: T, left: kDX < 0, ux: kDX / kDist, uy: kDY / kDist}')
rep('let dir = kDX > 0 ? 1 : -1\n','')
rep('tx: foeLX + dir * 22 * mpx, ty: foeLY, sat: T})','tx: clamp(foeLX + kDX / kDist * 22 * mpx, ax0, ax1 + sprW), ty: clamp(foeLY + kDY / kDist * 22 * mpx, y0, y1 + sprH - foeH), sat: T})')
# the boss, from all round it
rep('          if abs(kBX) > 36 * mpx {\n','          if kBD > 46 * mpx {\n')
rep('mtx: clamp(bossCX - (kBX > 0 ? 1 : -1) * 26 * mpx - sprW / 2, ax0, ax1), mty: clamp(bossFloor - sprH, y0, y1), mat: T})','mtx: clamp(bossCX - kBX / kBD * 34 * mpx - sprW / 2, ax0, ax1), mty: clamp(bossCY - kBY / kBD * 34 * mpx - sprH * 0.6, y0, y1), mat: T})')
rep('swing = {at: T, left: kBX < 0}','swing = {at: T, left: kBX < 0, ux: kBX / kBD, uy: kBY / kBD}')
rep('mtx: clamp(advPX - (kBX > 0 ? 1 : -1) * 22 * mpx, ax0, ax1), mty: advPY, mat: T})','mtx: clamp(advPX - kBX / kBD * 24 * mpx, ax0, ax1), mty: clamp(advPY - kBY / kBD * 24 * mpx, y0, y1), mat: T + 0.3})')
rep('abs(kBX) <= 42 * mpx','kBD <= 52 * mpx')
rep('swing = {at: T, left: false, all: true}','swing = {at: T, left: false, ux: 1, uy: 0, all: true}')
# the dummy: from where he stands if he can reach, else the nearest side
i=t.index('              let sx1 = clamp(dumX'); j=t.index('              let strikeAt',i)
t=t[:i]+'''              let dx0 = dumCX - roomPX - sprW / 2
              let dy0 = dumY + 18 * mpx - roomPY - sprH * 0.6
              let dd0 = max(1, sqrt(dx0 * dx0 + dy0 * dy0))
              let close0 = dd0 <= 30 * mpx
              let sx1 = close0 ? roomPX : clamp(dumCX - dx0 / dd0 * 24 * mpx - sprW / 2, x0, rx1)
              let sy1 = close0 ? roomPY : clamp(dumY + 18 * mpx - dy0 / dd0 * 24 * mpx - sprH * 0.6, y0, y1)
'''+t[j:]
rep('if strikeAt > T + 0.05 { rw','if !close0 { rw')
rep('swing = {at: strikeAt, left: false}','swing = {at: strikeAt, left: dx0 < 0, ux: dx0 / dd0, uy: dy0 / dd0}')
# ---- his body: he draws back, lunges into it, recovers
rep('    let poseKey = casting','''    let kS = isKnight && T >= swing.at && T - swing.at < 0.45 ? (T - swing.at) / 0.45 : -1
    let kAll = swing.all == true
    let kSide = abs(swing.ux) >= 0.5
    // from behind, when he strikes at what's above him
    let kBack = kS >= 0 && !kAll && swing.uy < -0.75
    let kPush = kS < 0 || kAll ? 0 : kS < 0.25 ? -3 * kS / 0.25 : kS < 0.5 ? lerp(-3, 8, (kS - 0.25) / 0.25) : 8 * (1 - (kS - 0.5) / 0.5)
    let kLean = kPush * 0.3 * abs(swing.ux) * mpx
    let kSpin = kS >= 0 && kAll ? floor(kS * 8) % 2 == 1 : false
    let poseKey = kS >= 0 ? (kSide ? (kS < 0.25 ? "sideB" : "sideA") : kS < 0.3 ? "cast" : "front") : casting''')
rep('let flip = isKnight && T >= swing.at && T - swing.at < 0.5 ? swing.left :','let flip = kS >= 0 ? (kAll ? kSpin : swing.left) :')
rep('    let mx = floor(mageX / mpx) * mpx + jitter\n    let my = floor(mageY / mpx) * mpx +','    let mx = floor(mageX / mpx) * mpx + jitter + kPush * swing.ux * mpx\n    let my = floor(mageY / mpx) * mpx + kPush * swing.uy * 0.7 * mpx +')
rep('sprite(body, 0, bodyY, mpx, palette: shut ? palShut : pal)','sprite(body, 0, bodyY, mpx, palette: kBack ? palBack : shut ? palShut : pal)',2)
rep('sprite(head, 0, headY - pop, mpx, palette: singed ?','sprite(head, kLean, headY - pop, mpx, palette: kBack ? palBack : singed ?')
rep('sprite(head, 0, headY - pop, mpx, palette: pal)','sprite(head, kLean, headY - pop, mpx, palette: kBack ? palBack : pal)')
rep('  let palShut = set(pal, "e", pal.f)\n','  let palShut = set(pal, "e", pal.f)\n  let palBack = merge(pal, {f: pal.h, e: pal.h, y: pal.R})\n')
# the sword, plume and shield, redrawn to follow
pat=re.compile(r'( +)if isKnight \{\n +// a plume, the visor.*?\n\1\}\n',re.S)
ms=list(pat.finditer(t)); assert len(ms)==2,len(ms)
L='''if isKnight {
  // a plume, the visor's edge, the shield, the sword in his hand
  let hy4 = headY - pop
  path([[kLean + 11 * mpx, hy4 + 5 * mpx], [kLean + 9 * mpx, hy4 - 2 * mpx], [kLean + (4 - max(0, kPush) * 0.4) * mpx, hy4 + 1 * mpx], [kLean + 8 * mpx, hy4 + 4 * mpx]], closed: true, fill: #c83038)
  if !kBack { rect(kLean + 6 * mpx, hy4 + 11.6 * mpx, 12 * mpx, 1.6 * mpx, fill: #e8eef8) }
  if kSh > 0 {
    let shx = kS >= 0 && kSide ? -2 * mpx : 0
    path([[shx + 1 * mpx, bodyY + 3 * mpx], [shx + 8 * mpx, bodyY + 3 * mpx], [shx + 8 * mpx, bodyY + 8 * mpx], [shx + 4.5 * mpx, bodyY + 12.5 * mpx], [shx + 1 * mpx, bodyY + 8 * mpx]], closed: true, fill: kSh == 2 ? #3a5ab0 : #8a5a2e, stroke: #e8d090, width: 1.2)
  }
  // the way he strikes as drawn (mirrored when he's turned), and the blade sweeping through it
  let lux = kS < 0 ? 0 : flip ? 0 - swing.ux : swing.ux
  let luy = kS < 0 ? -1 : swing.uy
  let sw0 = kAll ? 0 : -110
  let sw1 = kAll ? 360 : 55
  let swp = kS < 0 ? 0 : kS < 0.25 ? sw0 : kS < 0.55 ? lerp(sw0, sw1, (kS - 0.25) / 0.3) : sw1
  let hdx = (kS < 0 ? 20 : 12 + 8 * lux) * mpx
  let hdy = bodyY + (kS < 0 ? 7 : 6 + 4 * luy) * mpx
  let bvx = lux * cos(rad(swp)) - luy * sin(rad(swp))
  let bvy = lux * sin(rad(swp)) + luy * cos(rad(swp))
  let bc = kdur.sword <= 0 ? #6a5a50 : kEl != "" ? elCol[kEl] : ksword == "kn-mythril" ? #a8e8ff : #d8dce8
  if kS >= 0.25 {
    path(range(10).map(q => lerp(sw0, swp, q / 9)).map(a => [hdx + (lux * cos(rad(a)) - luy * sin(rad(a))) * 13 * mpx, hdy + (lux * sin(rad(a)) + luy * cos(rad(a))) * 13 * mpx]), stroke: alpha(kEl != "" ? elCol[kEl] : #ffffff, 0.8 * (1 - kS)), width: 4 * mpx)
  }
  line(hdx - bvx * 3 * mpx, hdy - bvy * 3 * mpx, hdx, hdy, stroke: #5a3420, width: 1.4 * mpx)
  line(hdx + bvx * 2 * mpx, hdy + bvy * 2 * mpx, hdx + bvx * 14 * mpx, hdy + bvy * 14 * mpx, stroke: bc, width: 1.9 * mpx)
  line(hdx + bvx * 1.5 * mpx - bvy * 2.6 * mpx, hdy + bvy * 1.5 * mpx + bvx * 2.6 * mpx, hdx + bvx * 1.5 * mpx + bvy * 2.6 * mpx, hdy + bvy * 1.5 * mpx - bvx * 2.6 * mpx, stroke: #c8a040, width: 1.3 * mpx)
  circle(hdx, hdy, 1.3 * mpx, fill: pal.g)
}'''
for m in reversed(ms): t=t[:m.start()]+''.join(m.group(1)+l+'\n' for l in L.split('\n'))+t[m.end():]
# the blow lands as the blade comes round
rep('foe = merge(foe, {hp: 0, slain: true, deadAt: T + 0.15, x: foePX, y: foePY})\n          } else if fv.adv','foe = merge(foe, {hp: 0, slain: true, deadAt: T + 0.2, x: foePX, y: foePY})\n          } else if fv.adv')
open('w90.owl','w').write(t)
