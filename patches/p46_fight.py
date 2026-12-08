# every class practises its skills in the cellar; the mage's, the Archer's and the Druid's attacks, redrawn
import re
t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:140]); t=t.replace(a,b)
def cut(a,close):
    global t
    assert t.count(a)==1,(t.count(a),a[:140])
    i=t.index(a); j=t.index(close,i)+len(close); s=t[i:j]; t=t[:i]+t[j:]; return s
# ================================================================ training
rep('  state coAsk = false\n','''  state coAsk = false
  // in the cellar: the skill he's asked to practise, the last one, what it primed, the beast he called
  state trAsk = ""
  state trn = {id: "", at: -100, el: ""}
  state trUp = ""
  state trBeast = {id: "", at: -100, x: 0, y: 0, big: false}
''')
rep('  let kTrain = isKnight && mode == "room" && roomId == "cellar"\n','''  let kTrain = isKnight && mode == "room" && roomId == "cellar"
  let cTrain = !isKnight && mode == "room" && roomId == "cellar"
  let trList = !cTrain ? [] : (isArcher ? skills.map(k => {id: k.id, c: k.c, cost: get(mpCost, k.id, 0)}) : isDruid ? freed.map(b => {id: b.id, c: elCol[b.el], cost: b.cost, art: b.art, pal: b.pal}) + (hasHowl ? [{id: "howl", c: #ffe070, cost: mpCost.howl}] : []) : []) + (hasCure ? [{id: "cure", c: #a4f0c4, cost: mpCost.cure}] : []) + (hasShield ? [{id: "shield", c: #8ae0ff, cost: mpCost.shield}] : []) + (isSage ? [{id: "starfall", c: #f0fcff, cost: mpCost.starfall}] : []) + (hasCo ? [{id: "co", c: [#ff9ac0, #ffd060, #8af0e0][coK], cost: coCost}] : [])
  let trStep = min(32, (W - wall - fx - 92) / max(len(trList) - 1, 1))
  let trX = W - wall - 20 - trStep * (len(trList) - 1)
  let trY = sceneH - wall - 24
  let trT = T - trn.at
  // the beast called to the dummy: out, across, three blows, gone
  let trBT = cTrain && trBeast.id != "" ? T - trBeast.at : -1
  let trBA = trBT >= 0 && trBT < 3.2 ? beasts.find(b => b.id == trBeast.id) : null
  let trHits = [1, 1.7, 2.4].map(q => trBeast.at + q)
  let packV = !isDruid ? [] : mode == "adventure" ? pack : trBA == null ? [] : [{id: trBA.id, el: trBA.el, slot: 0, left: dumCX < trBeast.x, hitAt: max(trHits.map(q => q <= T ? q : -100)), big: trBeast.big}]
  let packVPos = !isDruid ? [] : mode == "adventure" ? packPos : trBA == null ? [] : [{x: lerp(trBeast.x, dumCX + (dumCX < trBeast.x ? 17 : -17) * mpx, clamp((trBT - 0.35) / 0.6, 0, 1)), y: lerp(trBeast.y, dumY + 31 * mpx, clamp((trBT - 0.35) / 0.6, 0, 1))}]
  // times from before a reload can lie ahead of T
  when D.T == null && trn.at > T + 1 { trn = merge(trn, {at: -100}) }
  when D.T == null && trBeast.at > T + 1 { trBeast = merge(trBeast, {at: -100}) }
''')
rep('(mode == "adventure" || kTrain) && pnT >= 0','(mode == "adventure" || kTrain || cTrain) && pnT >= 0')
rep('  when coAsk {\n','''  when trAsk != "" {
    let ask = trAsk
    trAsk = ""
    let it = trList.find(q => q.id == ask)
    if it == null || T - sv.at < 0.8 && T >= sv.at || trT >= 0 && trT < 0.9 {
    } else if ask == "co" && !pnReady {
      say = {at: T, text: str.coWait, color: #c4ccf4}
    } else if trUp == ask {
      say = {at: T, text: ask == "howl" ? str.howlOn : str.skillOnce, color: #c4ccf4}
    } else if mpNow < it.cost {
      say = {at: T, text: needText, color: #ff8a7a}
    } else {
      // what it costs out there, the dummy's XP (twenty a day), and no arrows spent
      let trained = daily.d == today ? get(stats, "train", 0) - get(daily.base ?? {}, "train", 0) : 0
      mp = mpNow - it.cost
      room = merge(room, {until: T + 300})
      rw = {at: T, fx: roomPX, fy: roomPY, tx: roomPX, ty: roomPY}
      if ask == "co" {
        pnCd = T
        pounce = {at: T, tx: dumCX, ty: dumY + 30 * mpx, dmg: 0, boss: false, done: true, big: true}
      } else {
        trn = {id: ask, at: T, el: shotEl == "none" ? "plain" : shotEl}
        if ask == "aim" || ask == "howl" { trUp = ask }
        if it.art != null {
          trBeast = {id: ask, at: T, x: roomPX + sprW / 2 + (dumCX < roomPX ? -16 : 16) * mpx, y: roomPY + sprH, big: trUp == "howl"}
          trUp = ""
        }
      }
      stats = set(stats, "train", get(stats, "train", 0) + 1)
      if trained < 20 { xp = xp + 1 }
      say = {at: T + 0.7, text: trained < 20 ? str.trainXp : str.trainDone, color: trained < 20 ? #ffe070 : #c4ccf4}
      haptic()
    }
  }
  when !cTrain { trUp = "" }
  when coAsk {
''')
rep('      } else if mode == "room" && y < sceneH {\n','''      } else if cTrain && len(trList) > 0 && x >= trX - trStep / 2 && x < trX + trStep * (len(trList) - 0.5) && y >= trY - 16 && y <= trY + 16 {
        trAsk = trList[clamp(floor((x - trX + trStep / 2) / trStep), 0, len(trList) - 1)].id
      } else if mode == "room" && y < sceneH {
''')
# an aimed arrow at the dummy
rep('shot = {at: T, tx: dumCX, ty: dumCY, crit: random() < 0.15, el: isArcher ? (shotEl == "none" ? "plain" : shotEl) : ""} }','''
                shot = {at: T, tx: dumCX, ty: dumCY, crit: trUp == "aim" || random() < 0.15, el: isArcher ? (shotEl == "none" ? "plain" : shotEl) : ""}
                if trUp == "aim" { trUp = "" }
              }''')
# the dummy rocks at whatever hit it last, whoever he is
i=t.index('          let dHit = max('); e=t.index('\n',t.index('let dk2 = ',i))
t=t[:i]+'''          let dHit = max((isKnight ? [swg.at + 0.15, bashAt + 0.15, pn.at + 0.35] : [sv.at + 0.6, pn.at + 0.35, indexOf(["volley", "rain", "starfall"], trn.id) >= 0 ? trn.at + 0.85 : -100] + trHits).map(q => q <= T ? q : -100))
          let dk2 = T - dHit < 1 ? sin((T - dHit) * 14) * (1 - (T - dHit)) * 10 : 0'''+t[e:]
# the buttons
rep("      // the Knight's skills: out there, and",'''      for k, i in trList {
        let kx = trX + i * trStep
        let r6 = min(13, trStep / 2 - 1)
        let kc = mpNow >= k.cost && (k.id != "co" || pnReady) ? k.c : #5a6078
        circle(kx, trY, r6, fill: alpha(#000020, 0.65), stroke: trUp == k.id ? #ffffff : kc, width: 1.5)
        if trUp == k.id { circle(kx, trY, r6 + 3 + sin(T * 6) * 1.5, stroke: alpha(#ffe070, 0.7), width: 1) }
        if k.art != null {
          sprite(k.art, kx - len(k.art[0]) * 0.5 * r6 / 12, trY - len(k.art) * 0.5 * r6 / 12, r6 / 12, palette: k.pal)
        } else if k.id == "co" {
          layer(pnReady ? 1 : 0.4) { sprite(wild ? coArt.birdB : coArt.pomB, kx - 25 * r6 / 31, trY - 24 * r6 / 31, r6 / 31, palette: isDruid ? coEagle : isArcher ? coFalcon : coPom) }
          if !pnReady { rect(kx - 9, trY + r6 + 2, 18 * clamp((T - pnCd) / 10, 0, 1), 2, fill: #ffd23a) }
        } else if k.id == "aim" {
          circle(kx, trY, 5, stroke: kc, width: 1.5)
          line(kx - 8, trY, kx + 8, trY, stroke: kc, width: 1)
          line(kx, trY - 8, kx, trY + 8, stroke: kc, width: 1)
        } else if k.id == "volley" {
          for a in [-4, 0, 4] { line(kx - 6, trY + 4 + a * 0.3, kx + 6, trY - 4 + a, stroke: kc, width: 1.5) }
        } else if k.id == "snare" {
          circle(kx, trY, 4, stroke: kc, width: 2)
          line(kx - 7, trY + 6, kx + 7, trY - 6, stroke: kc, width: 1.5)
        } else if k.id == "rain" {
          path([[kx, trY - 7], [kx + 5, trY], [kx, trY + 7], [kx - 5, trY]], closed: true, fill: kc)
        } else if k.id == "howl" {
          for a in range(3) { line(kx - 4 + a * 4, trY - 3 - a * 1.8, kx - 4 + a * 4, trY + 3 + a * 1.8, stroke: kc, width: 1.8) }
        } else if k.id == "cure" {
          rect(kx - 2, trY - 7, 4, 14, radius: 1, fill: kc)
          rect(kx - 7, trY - 2, 14, 4, radius: 1, fill: kc)
        } else if k.id == "shield" {
          path([[kx - 5, trY - 5], [kx, trY - 7], [kx + 5, trY - 5], [kx + 4.5, trY + 1], [kx, trY + 7], [kx - 4.5, trY + 1]], closed: true, fill: alpha(kc, 0.35), stroke: kc, width: 1.5)
        } else {
          path([[kx, trY - 8], [kx + 2.2, trY - 2.2], [kx + 8, trY], [kx + 2.2, trY + 2.2], [kx, trY + 8], [kx - 2.2, trY + 2.2], [kx - 8, trY], [kx - 2.2, trY - 2.2]], closed: true, fill: kc)
        }
      }
      // the Knight's skills: out there, and''')
# ================================================================ the attacks
# ---- when: 0 he winds up, 0.24 lets go, 0.6 it lands (as it always has)
rep('  let casting = crystalCast || T >= sv.at && T - sv.at < 0.8\n','''  let vlAt = !isArcher ? -100 : cTrain ? (trn.id == "volley" ? trn.at : -100) : av.vAt ?? -100
  let vlOn = T >= vlAt && T - vlAt < 0.8 && vlAt > sv.at
  let atkT = isKnight ? -1 : vlOn ? T - vlAt : T >= sv.at && T - sv.at < 0.8 ? T - sv.at : -1
  let atkX = vlOn ? (cTrain ? dumCX : av.vX ?? mageX + 90) : sv.tx
  let atkY = vlOn ? (cTrain ? dumCY : av.vY ?? mageY + 40) : sv.ty
  let atkL = atkX < mageX + sprW / 2
  let atkD = atkL ? -1 : 1
  // his bow's tilt, in degrees down
  let atkS = clamp((atkY - mageY - 19.6 * mpx) / max(abs(atkX - mageX - sprW / 2), 1), -0.5, 0.6)
  let atkA = atkS * 57.3 / (1 + 0.28 * atkS * atkS)
  let casting = crystalCast || atkT >= 0 || cTrain && trT >= 0 && trT < 0.8
''')
rep('    let chSide = poseKey == "sideA" || poseKey == "sideB"\n','''    let chSide = atkT >= 0 || poseKey == "sideA" || poseKey == "sideB"
    // his weight goes back, then into it; a bow kicks him back a little
    let atkP = atkT < 0 ? 0 : isArcher ? (atkT < 0.26 ? 0 : -2 * max(0, 1 - (atkT - 0.26) / 0.2)) : atkT < 0.22 ? -2.4 * atkT / 0.22 : atkT < 0.32 ? lerp(-2.4, 3.4, (atkT - 0.22) / 0.1) : 3.4 * max(0, 1 - (atkT - 0.32) / 0.4)
    let atkPull = atkT < 0 ? 0 : atkT < 0.26 ? sin(min(1, atkT / 0.2) * 1.5708) : 0
''')
rep('    let chB = chSide ?','    let chB = atkT >= 0 ? (atkT < (isArcher ? 0.26 : 0.22) ? "A0" : "A1") : chSide ?')
rep('    let flip = kS >= 0 ?','    let flip = atkT >= 0 ? atkL : kS >= 0 ?')
rep("sprite(get(chSet, chB), 0 - 2 * mpx,","sprite(get(chSet, chB), (atkP - 2) * mpx,",2)
rep("sprite(chHd, 0 - 2 * mpx,","sprite(chHd, (atkP * 1.2 - 2) * mpx,",2)
# ---- a circle of runes at his feet, under him
m=re.compile(r'(?<=translate\(mx \+ sprW / 2, my \+ sprH - mpx\) \{\n)( +)scale\(1, 0\.3, 0, 0\) \{\n +circle\(0, 0, sprW \* (\(sitting \? 0\.44 : 0\.34\)|0\.34), fill: alpha\(#000000, 0\.4\d?\)\)\n')
t=m.sub(lambda q:q[0]+'''                if !isArcher && (atkT >= 0 || cTrain && trT >= 0 && trT < 0.8) {
                  let rk = atkT >= 0 ? atkT : trT
                  let ra = min(1, rk / 0.15) * clamp((0.8 - rk) / 0.3, 0, 1)
                  let rc = isDruid ? #8af0a0 : isSage ? #c8f4ff : #ff9a3a
                  circle(0, 0, sprW * 0.62, fill: radial(0, 0, sprW * 0.62, [alpha(rc, 0.1 * ra), alpha(rc, 0.4 * ra), alpha(rc, 0)]))
                  circle(0, 0, sprW * 0.55, stroke: alpha(rc, ra), width: 1.6)
                  circle(0, 0, sprW * 0.4, stroke: alpha(rc, 0.7 * ra), width: 1)
                  for k in range(2) {
                    path(range(3).map(c => [cos(rad(k * 60 + c * 120 + T * 160)) * sprW * 0.55, sin(rad(k * 60 + c * 120 + T * 160)) * sprW * 0.55]), closed: true, stroke: alpha(rc, 0.8 * ra), width: 1)
                  }
                }
''',t)
# ---- the staff: swung back, then thrust at it
sw=lambda wood,tip:'''if atkT >= 0 {
                let sa5 = atkT < 0.22 ? -38 : lerp(-10, 64, clamp((atkT - 0.22) / 0.09, 0, 1))
                let sx5 = (atkT < 0.22 ? 5.4 : 19.6) * mpx + atkP * mpx
                let sy5 = (atkT < 0.22 ? 19 : 19.4) * mpx
                if atkT >= 0.22 && atkT < 0.42 {
                  // the sweep of it
                  path(range(6).map(k => [sx5 + sin(rad(sa5 - k * 15)) * 15 * mpx, sy5 - cos(rad(sa5 - k * 15)) * 15 * mpx]), stroke: alpha(%s, 0.6 * (1 - (atkT - 0.22) / 0.2)), width: 2.4 * mpx)
                }
                rotate(sa5, sx5, sy5) {
                  line(sx5, sy5 + 9 * mpx, sx5, sy5 - 13 * mpx, stroke: #0a0812, width: mpx * 2)
                  line(sx5, sy5 + 8.6 * mpx, sx5, sy5 - 13 * mpx, stroke: %s, width: mpx * 1.2)
                  circle(sx5, sy5 - 15 * mpx, (4 + atkPull * 3) * mpx, fill: radial(sx5, sy5 - 15 * mpx, (4 + atkPull * 3) * mpx, [alpha(%s, 0.8), alpha(%s, 0)]))
                  circle(sx5, sy5 - 15 * mpx, (1.8 + atkPull * 0.6) * mpx, fill: %s)
                }
              } else {
'''%(tip,wood,tip,tip,tip)
a=re.compile(r'            if hasStaff && !isKnight \{\n((?:              .*\n)+?)            \}\n')
assert len(a.findall(t))==2,len(a.findall(t))
t=a.sub(lambda q:'            if hasStaff && !isKnight {\n              '+sw('#7a5030','#ff9a3a')+''.join('  '+l+'\n' for l in q[1].splitlines())+'              }\n            }\n',t)
d=re.compile(r'( +)line\(18 \* mpx, bodyY \+ 15 \* mpx, 22 \* mpx, headY \+ 5 \* mpx, stroke: #0a0812, width: mpx \* 2\)\n +line\(.*#7a5a34.*\n(?: +circle\(.*\n){3}')
assert len(d.findall(t))==2,len(d.findall(t))
t=d.sub(lambda q:q[1]+sw('#7a5a34','#7ae0a8')+q[0]+q[1]+'}\n',t)
# ---- the bow: out ahead, drawn, let go
b=re.compile(r'( +)translate\(-3\.6 \* mpx, 2 \* mpx\) \{\n(?: +(?:path|line)\(.*\n){3} +\}\n')
L=[q for q in b.finditer(t)]; assert len(L)==2
wood=re.search(r'stroke: (indexOf\(owned, "elven"\) >= 0 \? .*?), width:',L[0][0])[1]
t=b.sub(lambda q:q[1]+'''if atkT >= 0 {
                let bx5 = (19.6 + atkP) * mpx
                let by5 = 19.6 * mpx
                let bk5 = atkPull > 0 ? atkPull : atkT < 0.5 ? sin(atkT * 120) * 0.14 * (0.5 - atkT) / 0.24 : 0
                let bt5 = (2.4 + atkPull * 1.6) * mpx
                rotate(atkA, bx5, by5) {
                  for w5 in [0, 1] {
                    path([[bx5 - bt5, by5 - 10.5 * mpx], [bx5 + 0.4 * mpx, by5 - 8 * mpx], [bx5 + 1.8 * mpx, by5 - 3.5 * mpx], [bx5 + 1.2 * mpx, by5], [bx5 + 1.8 * mpx, by5 + 3.5 * mpx], [bx5 + 0.4 * mpx, by5 + 8 * mpx], [bx5 - bt5, by5 + 10.5 * mpx]], stroke: w5 == 0 ? #0a0812 : '''+wood+''', width: w5 == 0 ? 2.8 * mpx : 1.5 * mpx)
                  }
                  path([[bx5 - bt5, by5 - 10.5 * mpx], [bx5 - bt5 - bk5 * 7 * mpx, by5], [bx5 - bt5, by5 + 10.5 * mpx]], stroke: #f4f0e0, width: 1)
                  if atkT < 0.26 {
                    // nocked; its element gathers at the point
                    let bc5 = elCol[vlOn ? (cTrain ? trn.el : av.vEl ?? "plain") : sv.el ?? "plain"] ?? #d8c8a0
                    let bn5 = bx5 - bt5 - bk5 * 7 * mpx
                    for v5 in vlOn ? [-14, 0, 14] : [0] {
                      rotate(v5, bn5, by5) {
                        line(bn5, by5, bn5 + 13 * mpx, by5, stroke: #8a5a2a, width: 1.1 * mpx)
                        path([[bn5 + 15.6 * mpx, by5], [bn5 + 12.6 * mpx, by5 - 1.6 * mpx], [bn5 + 12.6 * mpx, by5 + 1.6 * mpx]], closed: true, fill: bc5)
                      }
                    }
                    circle(bx5 + 4 * mpx, by5, 6 * atkPull * mpx, fill: radial(bx5 + 4 * mpx, by5, max(1, 6 * atkPull * mpx), [alpha(bc5, 0.6), alpha(bc5, 0)]))
                  }
                }
              } else {
'''+q[0]+q[1]+'}\n',t)
# ---- the volley keeps where it's aimed
rep('adv = merge(adv, {vAt: T, vEl: shotEl})','adv = merge(adv, {vAt: T, vEl: shotEl, vX: bossLive ? bossCX : foeLive && fv.adv == true ? foePX + foeW / 2 : advPX + sprW / 2 + 110, vY: bossLive ? bossCY : foeLive && fv.adv == true ? foePY + foeH / 2 : advPY + sprH * 0.6})')
cut('      if isArcher && T >= (av.vAt ?? -100) && T - av.vAt < 0.8 {\n','\n      }\n')
# ---- the Rain and the Starfall, out there or in the cellar
rain=cut('      if isArcher && T >= (av.rAt ?? -100) && T - av.rAt < 1.8 {\n','\n      }\n').replace('if isArcher && T >= (av.rAt ?? -100) && T - av.rAt < 1.8','let rnAt = cTrain ? (trn.id == "rain" ? trn.at : -100) : mode == "adventure" ? av.rAt ?? -100 : -100\n      if isArcher && T >= rnAt && T - rnAt < 1.8').replace('T - av.rAt','T - rnAt')
star=cut('      if T >= (av.sfAt ?? -100) && T - av.sfAt < 1.6 {\n','\n      }\n').replace('if T >= (av.sfAt ?? -100) && T - av.sfAt < 1.6','let sfV = cTrain ? (trn.id == "starfall" ? trn.at : -100) : mode == "adventure" ? av.sfAt ?? -100 : -100\n      if T >= sfV && T - sfV < 1.6').replace('T - av.sfAt','T - sfV')
rep('      for k, i in trList {\n',rain+star+'      for k, i in trList {\n')
# ---- the beasts, in the layer home and dungeons share
pk=cut('        for b, i in pack {\n','\n        }\n')
sm=cut('        if isDruid && T >= (av.smAt ?? -100) && T - av.smAt < 0.6 && len(pack) > 0 {\n','\n        }\n')
pk=pk.replace('for b, i in pack {','for b, i in packV {').replace('let pp = packPos[i]','let pp = packVPos[i]')
x=re.search(r'          let lunge = .*\n',pk)[0]
pk=pk.replace(x,'''          // a leap at it and back, stretched on the way
          let lk = T >= b.hitAt && T - b.hitAt < 0.45 ? sin((T - b.hitAt) / 0.45 * 3.1416) : 0
          let lunge = lk * 13 * mpx * (b.left ? -1 : 1)
          let bGo = mode == "adventure" ? 1 : clamp(min(trBT / 0.35, (3.2 - trBT) / 0.4), 0, 1)
''')
pk=pk.replace('let bsc = mpx * 1.15\n','let bsc = mpx * (b.big == true ? 1.6 : 1.15)\n').replace('translate(pp.x + lunge, pp.y - bob - bh2) {','translate(pp.x + lunge, pp.y - bob - lk * 7 * mpx) {').replace('scale(b.left ? -1 : 1, 1, 0, 0) {','scale((b.left ? -1 : 1) * (1 + lk * 0.16) * bGo, (1 - lk * 0.1) * bGo, 0, 0) {').replace('sprite(art, -bw2 / 2, 0, bsc,','sprite(art, -bw2 / 2, -bh2, bsc,')
i=pk.index('          if T >= b.hitAt && T - b.hitAt < 0.35 {'); j=pk.index('\n          }\n',i)+len('\n          }\n'); pk=pk[:i]+pk[j:]
pk+='''        let smV = mode == "adventure" ? av.smAt ?? -100 : trBA != null ? trBeast.at : -100
        if isDruid && T >= smV && T - smV < 0.8 && len(packV) > 0 {
          // called up out of a circle, in a pillar of its light
          let sm = packVPos[len(packV) - 1]
          let sq = (T - smV) / 0.8
          let sc = elCol[packV[len(packV) - 1].el]
          let sx = mode == "adventure" ? sm.x : trBeast.x
          let sy = mode == "adventure" ? sm.y : trBeast.y
          rect(sx - 9 * mpx * (1 - sq), sy - 46 * mpx, 18 * mpx * (1 - sq), 46 * mpx, fill: linear(0, sy - 46 * mpx, 0, sy, [alpha(sc, 0), alpha(sc, 0.75 * (1 - sq))]))
          translate(sx, sy) {
            scale(1, 0.32, 0, 0) {
              circle(0, 0, (8 + sq * 16) * mpx, stroke: alpha(sc, 1 - sq), width: 3)
              circle(0, 0, 13 * mpx, stroke: alpha(#ffffff, 0.8 * (1 - sq)), width: 1.5)
              for k in range(2) { path(range(3).map(c => [cos(rad(k * 60 + c * 120 + T * 200)) * 13 * mpx, sin(rad(k * 60 + c * 120 + T * 200)) * 13 * mpx]), closed: true, stroke: alpha(sc, 1 - sq), width: 1.5) }
            }
          }
          for k in range(8) {
            let sp = (sq + hash(k, 701)) % 1
            rect(sx + (hash(k, 702) - 0.5) * 18 * mpx, sy - sp * 36 * mpx, 1.4 * mpx, 1.4 * mpx, fill: alpha(k % 2 == 0 ? sc : #ffffff, (1 - sp) * (1 - sq)))
          }
        }
'''
rep('      if hasMoogle && !isKnight && !(mode == "leave"',pk+'      if hasMoogle && !isKnight && !(mode == "leave"')
# ---- what flies, and where it lands
i=t.index('      // the Fire in flight, the burst, the reward\n'); j=t.index('        if sv.crit {\n',i)
t=t[:i]+'''      // what he lets fly: arrows, Fire, the Druid's golem
      let ox = mageX + sprW / 2 + atkD * (isArcher ? 10 : hasStaff || isDruid ? 17 : 10) * mpx
      let oy = mageY + (isArcher ? 19.6 : 15) * mpx
      if isArcher && atkT >= 0.26 && atkT < (vlOn ? 0.85 : 0.6) {
        for k in vlOn ? [-2, -1, 0, 1, 2] : [0] {
          let ap = clamp((atkT - 0.26 - abs(k) * 0.04) / 0.34, 0, 1)
          let ec = elCol[vlOn ? (cTrain ? trn.el : av.vEl ?? "plain") : sv.el ?? "plain"] ?? #d8c8a0
          let ex = atkX + k * 3 * mpx
          let ey = atkY + k * 7 * mpx
          let adx = ex - ox
          let ady = ey - oy - k * 10 * mpx * cos(ap * 3.1416)
          let al = max(sqrt(adx * adx + ady * ady), 1)
          let ux = adx / al
          let uy = ady / al
          let axn = lerp(ox, ex, ap)
          let ayn = lerp(oy, ey, ap) + k * 10 * mpx * sin(ap * 3.1416)
          if ap > 0 && ap < 1 {
            let tl = min(al * ap, 26 * mpx)
            line(axn - ux * tl, ayn - uy * tl, axn, ayn, stroke: alpha(ec, 0.3), width: 3.4 * mpx)
            line(axn - ux * tl * 0.7, ayn - uy * tl * 0.7, axn, ayn, stroke: alpha(#ffffff, 0.45), width: 1.2 * mpx)
            line(axn - ux * 9 * mpx, ayn - uy * 9 * mpx, axn, ayn, stroke: #8a5a2a, width: 1.2 * mpx)
            path([[axn + ux * 3.4 * mpx, ayn + uy * 3.4 * mpx], [axn - uy * 1.8 * mpx, ayn + ux * 1.8 * mpx], [axn + uy * 1.8 * mpx, ayn - ux * 1.8 * mpx]], closed: true, fill: ec)
            for q in [-1, 1] { line(axn - ux * 9 * mpx, ayn - uy * 9 * mpx, axn - (ux * 11.5 - q * uy * 1.8) * mpx, ayn - (uy * 11.5 + q * ux * 1.8) * mpx, stroke: #f4ead0, width: mpx) }
          }
        }
      }
      if !isArcher && atkT >= 0 && atkT < 0.6 {
        let fr = (hasFiraga || isSage ? 10 : hasFira ? 7.5 : 5.5) * mpx
        let fp = clamp((atkT - 0.24) / 0.36, 0, 1)
        if atkT < 0.24 && !isDruid {
          // embers drawn in to the staff behind him
          let gk = 1 - atkT / 0.24
          for k in range(9) {
            let ga = rad(k * 40 + atkT * 500)
            rect(mageX + sprW / 2 - atkD * 14 * mpx + cos(ga) * gk * 20 * mpx, mageY + 6 * mpx + sin(ga) * gk * 20 * mpx, 1.5 * mpx, 1.5 * mpx, fill: alpha(k % 2 == 0 ? #ffd860 : #ff7a30, 1 - gk * 0.7))
          }
        }
        if fp > 0 && isDruid {
          // the golem's spirit: one great bound at it
          let gx5 = lerp(ox, atkX, fp)
          let gy5 = lerp(mageY + sprH, atkY + 12 * mpx, fp) - sin(fp * 3.1416) * 26 * mpx
          for k in [2, 1, 0] {
            let gq = max(0, fp - k * 0.09)
            layer(k == 0 ? 1 : 0.3 / k) {
              translate(lerp(ox, atkX, gq), lerp(mageY + sprH, atkY + 12 * mpx, gq) - sin(gq * 3.1416) * 26 * mpx) {
                scale(atkD * (0.6 + gq * 0.6), 0.6 + gq * 0.6, 0, 0) { sprite(golemS, -8 * mpx * 1.15, -len(golemS) * mpx * 1.15, mpx * 1.15, palette: beasts[0].pal) }
              }
            }
          }
          circle(gx5, gy5 - 9 * mpx, 15 * mpx, fill: radial(gx5, gy5 - 9 * mpx, 15 * mpx, [alpha(#8af0a0, 0.45), alpha(#8af0a0, 0)]))
        } else if fp > 0 {
          // a ball of fire, its flames torn back behind it
          for k in [8, 7, 6, 5, 4, 3, 2, 1] {
            let q = fp - k * 0.05
            if q > 0 {
              let jx = (hash(k, floor(T * 18)) - 0.5) * fr * 0.8
              let tr5 = fr * (1 - k * 0.1)
              circle(lerp(ox, atkX, q), lerp(oy, atkY, q) - sin(q * 3.1416) * 14 + jx, max(0.5, tr5), fill: alpha(k > 5 ? #7a1808 : k > 2 ? #d83a10 : #ff7a20, 0.62 - k * 0.05))
            }
          }
          let fbx = lerp(ox, atkX, fp)
          let fby = lerp(oy, atkY, fp) - sin(fp * 3.1416) * 14
          circle(fbx, fby, fr * 2.6, fill: radial(fbx, fby, fr * 2.6, [alpha(#ffd060, 0.7), alpha(#ff6020, 0.25), alpha(#ff4010, 0)]))
          circle(fbx, fby, fr, fill: #ff6a1a)
          circle(fbx + atkD * fr * 0.12, fby, fr * 0.72, fill: #ffc040)
          circle(fbx + atkD * fr * 0.2, fby, fr * 0.42, fill: #fffbe0)
          if hasFiraga || isSage {
            for k in range(3) {
              let oa = rad(k * 120 + T * 720)
              circle(fbx + cos(oa) * fr * 1.7, fby + sin(oa) * fr * 1.1, fr * 0.3, fill: #ffe080)
            }
          }
        }
      }
      // what it does where it lands, by element: his shots, his volley, his beasts' blows
      let bursts = (!isKnight && T >= sv.at + 0.6 && T < sv.at + 1.35 ? [{x: sv.tx, y: sv.ty, el: isArcher ? sv.el ?? "plain" : isDruid ? "rock" : "fire", q: (T - sv.at - 0.6) / 0.75, s: (isArcher ? 1 : isDruid ? 1.4 : hasFiraga || isSage ? 1.4 : hasFira ? 1.2 : 1) * (sv.crit ? 1.2 : 1)}] : []) + (isArcher && T >= vlAt + 0.6 && T < vlAt + 1.4 && (mode == "adventure" || cTrain) ? [0, 1, 2].map(k => {x: (cTrain ? dumCX : av.vX ?? 0) + (k - 1) * 5 * mpx, y: (cTrain ? dumCY : av.vY ?? 0) + (k - 1) * 9 * mpx, el: cTrain ? trn.el : av.vEl ?? "plain", q: (T - vlAt - 0.6 - k * 0.06) / 0.7, s: 0.9}) : []) + packV.map((b, i) => {x: packVPos[i].x + (b.left ? -15 : 15) * mpx, y: packVPos[i].y - (b.id == "eagle" ? 18 : 11) * mpx, el: b.el, q: (T - b.hitAt - 0.12) / 0.6, s: b.big == true ? 1.5 : 1})
      for b in bursts.filter(b => b.q >= 0 && b.q < 1) {
        let q = b.q
        let f = 1 - q
        let m = mpx * b.s
        let c = elCol[b.el] ?? #d8c8a0
        let o = 1 - f * f
        circle(b.x, b.y, (6 + o * 16) * m, fill: radial(b.x, b.y, (6 + o * 16) * m, [alpha(c, 0.55 * f), alpha(c, 0)]))
        if q < 0.2 { circle(b.x, b.y, (9 - q * 30) * m, fill: alpha(#ffffff, 0.95 - q * 3)) }
        circle(b.x, b.y, (4 + o * 17) * m, stroke: alpha(c, 0.85 * f), width: 1.3 * f * mpx + 0.5)
        if b.el == "fire" {
          // two rings of tongues, the inner ones hotter, licking up as they spread
          for k in range(16) {
            let a = rad(k * 22.5 + hash(k, 713) * 20)
            let fo = k % 2 == 0 ? 1 : 0.55
            let fx5 = b.x + cos(a) * (2 + o * 12 * fo) * m
            let fy5 = b.y + sin(a) * (2 + o * 8 * fo) * m - q * (6 + hash(k, 714) * 10) * m
            let fs = (2.6 - 1.9 * q) * (0.7 + hash(k, 715) * 0.6) * m
            let fl5 = sin(T * 16 + k * 2) * fs * 0.5
            path([[fx5 + fl5, fy5 - fs * 2.6], [fx5 + fs * 0.7, fy5 - fs * 0.6], [fx5 + fs, fy5 + fs * 0.4], [fx5, fy5 + fs * 1.1], [fx5 - fs, fy5 + fs * 0.4], [fx5 - fs * 0.6, fy5 - fs * 0.8]], closed: true, fill: alpha(k % 2 == 1 ? #ffe890 : k % 4 == 0 ? #ff9a2a : #e84a1a, min(1, f * 1.5)))
          }
          for k in range(7) { circle(b.x + (hash(k, 711) - 0.5) * 24 * m, b.y - q * (10 + hash(k, 712) * 22) * m, (1 + q * 3) * m, fill: alpha(#382420, 0.45 * f)) }
        } else if b.el == "ice" {
          for k in range(8) {
            let a = rad(k * 45 + 10)
            let d5 = (4 + o * 14) * m
            path([[b.x + cos(a) * (d5 + 5 * m), b.y + sin(a) * (d5 + 5 * m)], [b.x + cos(a + 0.2) * d5, b.y + sin(a + 0.2) * d5], [b.x + cos(a) * (d5 - 4 * m), b.y + sin(a) * (d5 - 4 * m)], [b.x + cos(a - 0.2) * d5, b.y + sin(a - 0.2) * d5]], closed: true, fill: alpha(k % 2 == 0 ? #ffffff : #8ae0ff, f))
          }
        } else if b.el == "bolt" {
          for k in range(3) {
            let zz = range(6).map(n => [b.x + (k - 1) * 5 * m * n / 5 + (n == 5 ? 0 : (hash(n + k * 7, floor(T * 18)) - 0.5) * 12 * m), b.y - (5 - n) * 10 * m])
            path(zz, stroke: alpha(#ffe040, 0.8 * f), width: 2.2 * mpx)
            path(zz, stroke: alpha(#ffffff, f), width: 0.9 * mpx)
          }
        } else if b.el == "holy" {
          rect(b.x - 5 * m * f, b.y - 44 * m, 10 * m * f, 52 * m, fill: linear(0, b.y - 44 * m, 0, b.y + 8 * m, [alpha(#fff6d0, 0), alpha(#fffbe8, 0.85 * f)]))
          let h5 = (8 + o * 12) * m
          path([[b.x, b.y - h5], [b.x + h5 * 0.14, b.y - h5 * 0.14], [b.x + h5, b.y], [b.x + h5 * 0.14, b.y + h5 * 0.14], [b.x, b.y + h5], [b.x - h5 * 0.14, b.y + h5 * 0.14], [b.x - h5, b.y], [b.x - h5 * 0.14, b.y - h5 * 0.14]], closed: true, fill: alpha(#ffffff, f))
        } else if b.el == "rock" {
          // stone, up out of the ground
          for k in [-2, 2, -1, 1, 0] {
            let sh = (16 - abs(k) * 4) * m * (q < 0.2 ? q / 0.2 : q > 0.65 ? (1 - q) / 0.35 : 1)
            let sx6 = b.x + k * 5 * m
            let sy6 = b.y + (12 - abs(k)) * m
            path([[sx6 - 3 * m, sy6], [sx6 + k * 1.5 * m, sy6 - sh], [sx6 + 3 * m, sy6]], closed: true, fill: #5a5248, stroke: #1a1610, width: 1)
            path([[sx6 - 3 * m, sy6], [sx6 + k * 1.5 * m, sy6 - sh], [sx6 - 0.4 * m, sy6]], closed: true, fill: #a89c88)
          }
          for k in range(9) {
            let vx = (hash(k, 721) - 0.5) * 34 * m
            rect(b.x + vx * q, b.y + 8 * m - sin(q * 3.1416) * (8 + hash(k, 722) * 18) * m, 2.2 * m, 2.2 * m, fill: alpha(k % 2 == 0 ? #a89c88 : #6a5f50, f))
          }
        } else if b.el == "grass" {
          for k in range(10) {
            let a = rad(k * 36 + q * 260)
            let lx5 = b.x + cos(a) * (3 + o * 15) * m
            let ly5 = b.y + sin(a) * (3 + o * 11) * m
            path([[lx5, ly5 - 2.4 * m], [lx5 + 1.4 * m, ly5], [lx5, ly5 + 2.4 * m], [lx5 - 1.4 * m, ly5]], closed: true, fill: alpha(k % 2 == 0 ? #b8f08a : #4ac04a, f))
          }
        } else if b.el == "water" {
          for k in range(12) {
            let vx = (k - 5.5) * 3.6 * m
            circle(b.x + vx * q, b.y + 6 * m - sin(q * 3.1416) * (10 + hash(k, 731) * 14) * m, (2.4 - q) * m, fill: alpha(k % 3 == 0 ? #ffffff : #4a9aff, f))
          }
        } else if b.el == "wind" {
          for k in range(3) {
            path(range(7).map(n => [b.x + cos(rad(n * 24 - 72 + k * 120 + q * 300)) * (5 + k * 3 + o * 9) * m, b.y + sin(rad(n * 24 - 72 + k * 120 + q * 300)) * (5 + k * 3 + o * 9) * m]), stroke: alpha(k == 0 ? #ffffff : #b8f0e0, f), width: 1.6 * mpx)
          }
        } else if b.el == "dark" {
          for k in [-1, 0, 1] {
            let ck6 = min(1, q / 0.25)
            line(b.x + (k * 5 + 6) * m, b.y - 11 * m, b.x + (k * 5 + 6 - 12 * ck6) * m, b.y + (22 * ck6 - 11) * m, stroke: alpha(#a86ae0, f), width: 2.6 * mpx)
            line(b.x + (k * 5 + 6) * m, b.y - 11 * m, b.x + (k * 5 + 6 - 12 * ck6) * m, b.y + (22 * ck6 - 11) * m, stroke: alpha(#f0e0ff, f), width: mpx)
          }
        } else {
          for k in range(8) {
            let a = rad(k * 45 + 20)
            line(b.x + cos(a) * (3 + o * 10) * m, b.y + sin(a) * (3 + o * 10) * m, b.x + cos(a) * (6 + o * 14) * m, b.y + sin(a) * (6 + o * 14) * m, stroke: alpha(k % 2 == 0 ? #fff8e0 : c, f), width: 1.4 * mpx)
          }
        }
      }
      if cTrain && trT >= 0 {
        if trn.id == "shield" && trT < 5 {
          // the Shield, as it'd stand out there
          let shR = sprH * 0.6 * clamp(trT / 0.25, 0.2, 1) + sin(T * 3)
          let sf5 = clamp((5 - trT) / 0.5, 0, 1)
          circle(hx, my + sprH * 0.5, shR, fill: radial(hx, my + sprH * 0.5, shR, [alpha(#8ae0ff, 0.06 * sf5), alpha(#8ae0ff, 0.16 * sf5), alpha(#8ae0ff, 0.4 * sf5)]))
          circle(hx, my + sprH * 0.5, shR, stroke: alpha(#c8f4ff, 0.8 * sf5), width: 2)
        } else if trn.id == "cure" && trT < 1.4 {
          for k in range(12) {
            let cp = (trT / 1.4 + hash(k, 741) * 0.4) % 1
            let cx7 = hx + (hash(k, 742) - 0.5) * sprW * 1.1
            let cy7 = my + sprH - cp * sprH * 1.1
            rect(cx7 - 0.5 * mpx, cy7 - 1.5 * mpx, mpx, 3 * mpx, fill: alpha(#a4f0c4, 1 - cp))
            rect(cx7 - 1.5 * mpx, cy7 - 0.5 * mpx, 3 * mpx, mpx, fill: alpha(#a4f0c4, 1 - cp))
          }
        } else if trn.id == "snare" && trT < 5 {
          // vines, up round the dummy
          let vf = clamp((5 - trT) / 0.5, 0, 1)
          for k in range(4) {
            let vy = dumY + (26 - k * 6) * mpx
            path(range(7).map(n => [dumCX + (n - 3) * 2.8 * mpx * min(1, trT / 0.4), vy + sin(n * 1.05 + k * 2) * 2.4 * mpx]), stroke: alpha(k % 2 == 0 ? #3aa85a : #7ae08a, vf), width: 1.6 * mpx)
          }
        } else if (trn.id == "aim" || trn.id == "howl") && trT < 1 {
          for k in range(3) { circle(hx, my + sprH * 0.5, (6 + ((trT + k * 0.33) % 1) * 24) * mpx, stroke: alpha(#ffe070, (1 - trT) * 0.7), width: 2) }
        }
      }
      if T >= sv.at + 0.7 && T < sv.at + 1.5 {
        let pp = (T - sv.at - 0.7) / 0.8
'''+t[j:]
open('w90.owl','w').write(t)
# ---- he leans whole: hat, antlers, cape and all
t=open('w90.owl').read()
for a,b,n in (('(atkP - 2) * mpx,','0 - 2 * mpx,',2),('(atkP * 1.2 - 2) * mpx,','0 - 2 * mpx,',2),(' * mpx + atkP * mpx\n',' * mpx\n',4),('(19.6 + atkP) * mpx','19.6 * mpx',2),('translate(mx + (flip ? sprW : 0), my - hop) {','translate(mx + atkP * atkD * mpx + (flip ? sprW : 0), my - hop) {',2)):
    assert t.count(a)==n,(t.count(a),a); t=t.replace(a,b)
open('w90.owl','w').write(t)
