# every class's skills in one bar, at the bottom left, in a dungeon as in the cellar
import re
t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:150]); t=t.replace(a,b)
def cut(a,b,new=''):
    "from a up to b, replaced"
    global t
    assert t.count(a)==1,(t.count(a),a); i=t.index(a); j=t.index(b,i); t=t[:i]+new+t[j:]
# ---- one list, one place
for l in(r"  let skX = .*\n",r"  let skY = .*\n",r"  let skStep = .*\n",r"  let bbX = .*\n",r"  let bbY = .*\n",r"  let bbN = .*\n",r"  let bbStep = .*\n",r"  let cbX = .*\n",r"  let cbY = .*\n",r"  let kkX = .*\n",r"  let kkY = .*\n",r"  let kkStep = .*\n",r"  let shX = fx \+ .*\n",r"  // their buttons, in a row\n",r"  let trStep = .*\n",r"  let trX = .*\n",r"  let trY = .*\n"):
    t,n=re.subn(l,'',t); assert n==1,(n,l)
rep('let trList = !cTrain ? [] : (isArcher ?','''// his skills' buttons, along the bottom left: in a dungeon, and to practise with in the cellar
  let trList = !(cTrain || kTrain || mode == "adventure") ? [] : (isKnight ? kSkills.map(k => {id: k, c: k == "kn-bash" ? #8ab8ff : #ffe070, cost: get(kSkCost, k, 0)}) : isArcher ?''')
rep('freed.map(b => {id: b.id, c: elCol[b.el], cost: b.cost, ico: b.ico})','freed.map(b => {id: b.id, el: b.el, c: elCol[b.el], cost: b.cost, ico: b.ico})')
rep('  let trT = T - trn.at\n','''  let trX = mode == "adventure" && !hudTall ? fx + 104 : fx + 18
  let trStep = min(31, (W - wall - 16 - trX) / max(len(trList) - 1, 1))
  let trY = mode != "adventure" ? sceneH - wall - 24 : hudTall ? sceneH - wall - 34 : 34
  let trT = T - trn.at
''')
# ---- taps: which button, before anything under it
rep('      let onCrystal = x >= crystalX','      let skHit = len(trList) > 0 && abs(y - trY) <= 16 && x >= trX - 16 && x < trX + trStep * (len(trList) - 0.5) ? trList[clamp(floor((x - trX) / trStep + 0.5), 0, len(trList) - 1)].id : ""\n      let onCrystal = x >= crystalX')
rep('!adv.fainted && abs(y - bbY) <= 13 && x >= bbX - 13 && x < bbX - 13 + bbN * bbStep {','!adv.fainted && (skHit == "howl" || any(freed, b => b.id == skHit)) {')
rep('        let bi = floor((x - bbX + 13) / bbStep)\n        if bi >= len(freed) {','        let bi = indexOf(freed.map(b => b.id), skHit)\n        if bi < 0 {')
rep('} else if isKnight && foeTap &&','} else if skHit == "" && isKnight && foeTap &&')
rep('} else if isDruid && mode == "adventure" && foeTap &&','} else if skHit == "" && isDruid && mode == "adventure" && foeTap &&')
rep('      } else if foeTap && tapX','      } else if skHit == "" && foeTap && tapX')
t,n=re.subn(r'      \} else if kTrain && len\(kSkills\) > 0 && x >= kkX.*\n.*\n      \} else if cTrain && len\(trList\) > 0.*\n.*\n','      } else if mode == "room" && skHit != "" {\n        if isKnight { kAsk = skHit } else { trAsk = skHit }\n',t); assert n==1
rep('if hasCo && mode == "adventure" && pow(x - cbX, 2) + pow(y - cbY, 2) <= 256 {','if mode == "adventure" && skHit == "co" {')
rep('          coAsk = true\n        } else if isKnight && mode == "adventure"','          coAsk = true\n        } else if mode == "adventure" && isKnight && !adv.fainted && skHit != "" {\n          kAsk = skHit\n        } else if isKnight && mode == "adventure"')
t,n=re.subn(r'        \} else if mode == "adventure" && isKnight && !adv\.fainted && x >= fx \+ 86.*\n.*\n','',t); assert n==1
rep('} else if isDruid && bossLive && pow(','} else if skHit == "" && isDruid && bossLive && pow(')
rep('} else if !isKnight && bossLive && pow(','} else if skHit == "" && !isKnight && bossLive && pow(')
rep('!adv.fainted && abs(y - skY) <= 12 && x >= skX - 12 && x < skX - 12 + len(skills) * skStep {\n          let kid = skills[floor((x - skX + 12) / skStep)].id','!adv.fainted && any(skills, k => k.id == skHit) {\n          let kid = skHit')
rep('isSage && !adv.fainted && x >= fx + 50 && x <= fx + 78 && y >= 20 && y <= 46 {','isSage && !adv.fainted && skHit == "starfall" {')
rep('hasShield && !adv.fainted && abs(x - shX) <= 14 && y >= 20 && y <= 46 {','hasShield && !adv.fainted && skHit == "shield" {')
rep('hasCure && !adv.fainted && x >= fx && x <= fx + 6 + heartsW && y >= 2 && y <= 20 {','hasCure && !adv.fainted && (skHit == "cure" || x >= fx && x <= fx + 6 + heartsW && y >= 2 && y <= 20) {')
# ---- the old rows, gone
cut('        for b, i in freed {\n','      if isArcher {\n        // the quiver','      }\n')
t,n=re.subn(r'        // the quiver: what      if isArcher \{\n','',t)
cut('        // the skills, under it\n','      if hasShield {\n','      }\n')
cut('      if hasShield {\n','      // along the bottom wall, clear of the hearts')
cut('      if hasCo && mode == "adventure" {\n','      let rnAt = cTrain')
cut("      // the Knight's skills: out there, and to practise with in the cellar\n",'      // the fade through the door, out and back')
# ---- the bar
rep('''        let kc = mpNow >= k.cost && (k.id != "co" || pnReady) ? k.c : #5a6078
        circle(kx, trY, r6, fill: alpha(#000020, 0.65), stroke: trUp == k.id ? #ffffff : kc, width: 1.5)
''','''        let pet6 = k.id == "co" || k.id == "kn-pounce"
        let far = mode == "adventure"
        // it's on, or it's spent for this trip
        let on6 = far ? (k.id == "aim" && av.aim == true || k.id == "shield" && av.shield == true || k.id == "howl" && av.howl == true || any(pack, q => q.id == k.id)) : trUp == k.id
        let spent = far && (k.id == "rain" && av.rain == true || k.id == "starfall" && av.sf == true)
        let kc = on6 || mpNow >= k.cost && !spent && (!pet6 || pnReady) ? k.c : #5a6078
        circle(kx, trY, r6, fill: on6 ? mix(#0a0a24, k.c, 0.35) : alpha(#000020, 0.7), stroke: on6 ? #ffffff : kc, width: far && bossLive && k.el != null && k.el == dWeak ? 3 : 1.5)
''')
rep('if trUp == k.id { circle(kx, trY, r6 + 3','if on6 { circle(kx, trY, r6 + 3')
rep('''        } else if k.id == "aim" {
          circle(kx, trY, 5''','''        } else if k.id == "kn-bash" {
          path([[kx - 5, trY - 5], [kx + 5, trY - 5], [kx + 5, trY], [kx, trY + 6], [kx - 5, trY]], closed: true, fill: kc)
        } else if k.id == "kn-pounce" {
          for c in [-1, 0, 1] { line(kx + c * 4 + 2.5, trY - 6, kx + c * 4 - 2.5, trY + 6, stroke: kc, width: 2) }
          if !pnReady { rect(kx - 9, trY + r6 + 2, 18 * clamp((T - pnCd) / 10, 0, 1), 2, fill: #ffd23a) }
        } else if k.id == "kn-whirl" {
          circle(kx, trY, 6, stroke: kc, width: 2)
          line(kx - 7, trY + 6, kx + 7, trY - 6, stroke: kc == k.c ? #f8f8ff : kc, width: 2)
        } else if k.id == "aim" {
          circle(kx, trY, 5''')
# the cellar's old chest makes room: to the right
rep('  let ochX = fx + 6 * mpx\n','  let ochX = W - wall - 28 - 6 * mpx\n'); rep('  let ochY = sceneH - wall - 24\n','  let ochY = sceneH - wall - 64\n'); rep('  let ochSX = clamp(ochX + 30, x0, rx1)\n','  let ochSX = clamp(ochX - sprW, x0, rx1)\n')
# ---- the zodiac's end: no level bar over it, and the crown clear of what he says
rep('      if roomy && (hudTall || !xpOut) {','      if roomy && (hudTall || !xpOut) && !(zEnding && !outThere) {')
rep('        text(yv.text, hx + 1, my - 14 - sp * 10 + 1,','        let sayY = my - 14 - sp * 10 - (zodDone && zCrown ? 6 * mpx : 0)\n        text(yv.text, hx + 1, sayY + 1,'); rep('        text(yv.text, hx, my - 14 - sp * 10,','        text(yv.text, hx, sayY,')
# an elemental blade's glow: soft, not a box
rep('if kEl != "" { line(hdx, hdy, hdx + bvx * bl, hdy + bvy * bl, stroke: alpha(bc, 0.28 + 0.1 * sin(T * 6)), width: 4.6 * m) }','for g in range(kEl != "" ? 6 : 0) { circle(hdx + bvx * bl * (0.2 + g * 0.16), hdy + bvy * bl * (0.2 + g * 0.16), 4.4 * m, fill: radial(hdx + bvx * bl * (0.2 + g * 0.16), hdy + bvy * bl * (0.2 + g * 0.16), 4.4 * m, [alpha(bc, 0.34 + 0.1 * sin(T * 6)), alpha(bc, 0)])) }',2)
open('w90.owl','w').write(t)
