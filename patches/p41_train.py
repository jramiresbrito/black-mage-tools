import re
t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]); t=t.replace(a,b)
rep('  state pnCd = -100\n','  state pnCd = -100\n  // a Shield Bash: the shield shoved forward\n  state bashAt = -100\n')
# in the cellar he can practise; where the skill buttons are
rep('  let pnOn = mode == "adventure" && pnT','  let pnOn = (mode == "adventure" || kTrain) && pnT')
rep('  // the panther walks at his heel;','''  let kTrain = isKnight && mode == "room" && roomId == "cellar"
  let kkX = kTrain ? W - wall - 20 - 32 * (len(kSkills) - 1) : fx + 100
  let kkY = kTrain ? sceneH - wall - 24 : 35
  let kkStep = kTrain ? 32 : 28
  // the panther walks at his heel;''')
# ---- the practice itself: the same Stamina, the dummy's XP (twenty a day), no wear on his gear
rep('    } else if mode != "adventure" || adv.fainted {\n','''    } else if kTrain && get(kSkCost, ask, 0) > 0 {
      if mpNow < get(kSkCost, ask, 0) {
        say = {at: T, text: needText, color: #ff8a7a}
      } else if ask == "kn-bash" && kSh == 0 {
        say = {at: T, text: str.kBroke, color: #ff8a7a}
      } else if ask == "kn-pounce" && !(hasMoogle && pnReady) {
        say = {at: T, text: str.pnWait, color: #c4ccf4}
      } else if ask == "kn-pounce" || T >= max(swg.at, bashAt > T + 8 ? -100 : bashAt) + 0.8 {
        let trained = daily.d == today ? get(stats, "train", 0) - get(daily.base ?? {}, "train", 0) : 0
        let dx0 = dumCX - roomPX - sprW / 2
        let dy0 = dumY + 18 * mpx - roomPY - sprH * 0.6
        let dd0 = max(1, sqrt(dx0 * dx0 + dy0 * dy0))
        let stay = ask == "kn-pounce" || dd0 <= 30 * mpx
        let sx1 = stay ? roomPX : clamp(dumCX - dx0 / dd0 * 24 * mpx - sprW / 2, x0, rx1)
        let sy1 = stay ? roomPY : clamp(dumY + 18 * mpx - dy0 / dd0 * 24 * mpx - sprH * 0.6, y0, y1)
        // up to the dummy first; the panther needs no walk
        let hitAt = T + sqrt(pow(sx1 - roomPX, 2) + pow(sy1 - roomPY, 2)) / 70
        room = merge(room, {until: T + 300})
        mp = mpNow - get(kSkCost, ask, 0)
        if !stay { rw = {at: T, fx: roomPX, fy: roomPY, tx: sx1, ty: sy1} }
        if ask == "kn-bash" {
          bashAt = hitAt
        } else if ask == "kn-whirl" {
          swing = {at: hitAt, left: false, ux: 1, uy: 0, all: true}
        } else {
          pnCd = T
          pounce = {at: T, tx: dumCX, ty: dumY + 30 * mpx, dmg: 0, boss: false, done: true, big: true}
        }
        stats = set(stats, "train", get(stats, "train", 0) + 1)
        if trained < 20 { xp = xp + 1 }
        say = {at: hitAt + 0.2, text: trained < 20 ? str.trainXp : str.trainDone, color: trained < 20 ? #ffe070 : #c4ccf4}
        haptic()
      }
    } else if mode != "adventure" || adv.fainted {
''')
rep("      kdur = set(kdur, \"shield\", max(0, kdur.shield - 4 * kWear))\n","      kdur = set(kdur, \"shield\", max(0, kdur.shield - 4 * kWear))\n      bashAt = T\n")
# ---- taps, before the rest of the cellar
rep('      } else if mode == "room" && y < sceneH {\n','''      } else if kTrain && len(kSkills) > 0 && x >= kkX - 16 && x < kkX - 16 + kkStep * len(kSkills) && y >= kkY - 16 && y <= kkY + 16 {
        kAsk = kSkills[clamp(floor((x - kkX + 16) / kkStep), 0, len(kSkills) - 1)]
      } else if mode == "room" && y < sceneH {
''')
# ---- the buttons, drawn once for both
i=t.index('        for k, i in kSkills {\n'); j=t.index('\n        }\n',i)+len('\n        }\n')
b=t[i:j]; t=t[:i]+t[j:]
b=b.replace('let ky = fx + 100 + i * 28','let ky = kkX + i * kkStep')
b=re.sub(r'\b(29|30|35|41|44)\b',lambda m:'kkY' if m[1]=='35' else 'kkY %s %d'%('+' if int(m[1])>35 else '-',abs(int(m[1])-35)),b)
rep('      // the fade through the door, out and back\n','      // the Knight\'s skills: out there, and to practise with in the cellar\n      if isKnight && (mode == "adventure" || kTrain) {\n'+b+'      }\n      // the fade through the door, out and back\n')
# ---- the dummy rocks at whatever hit it last
i=t.index('          let dk2 = isKnight ? '); e=t.index(' : T >= sv.at + 0.6',i)
t=t[:i]+'''          let dHit = max([swg.at + 0.15, bashAt + 0.15, pn.at + 0.35].map(q => q <= T ? q : -100))
          let dk2 = isKnight ? (T - dHit < 1 ? sin((T - dHit) * 14) * (1 - (T - dHit)) * 10 : 0)'''+t[e:]
# ---- the shove
rep('let hdShX = (hdTurned ? 2.4 : 0.8) * mpx','let bsh = T >= bashAt && T - bashAt < 0.45 ? sin((T - bashAt) / 0.45 * 3.1416) : 0\n            let hdShX = ((hdTurned ? 2.4 : 0.8) + bsh * 15) * mpx',2)
a=[m.start() for m in re.finditer(r'// the way he strikes as drawn',t)]; assert len(a)==2
for q in reversed(a):
    t=t[:q]+'''if bsh > 0 {
                circle(hdShX + 5 * mpx, hdShY + 5 * mpx, (4 + (T - bashAt) * 26) * mpx, stroke: alpha(#8ae0ff, bsh), width: 2)
              }
              '''+t[q:]
open('w90.owl','w').write(t)
