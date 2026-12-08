from panther import A
t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:110]); t=t.replace(a,b)
# ---- strings, shop
rep('"Black Panther", "Whetstone"]','"Black Panther", "Whetstone", "Panther Strike"]')
rep('      plusRep: "hup!"\n','''      plusRep: "hup!"
      pnStrike: "Panther Strike!"
      pnNone: "nothing to pounce on"
      pnWait: "she's catching her breath"
      pnPurr: "prrr…"
      pnRoar: "ROAR!"
''')
rep('    {id: "kn-panther", kind: "pet", name: str.kShop[14], price: 900},\n','''    {id: "kn-panther", kind: "pet", name: str.kShop[14], price: 900},
    {id: "kn-pounce", kind: "spell", after: "kn-panther", name: str.kShop[16], price: 1000},
''')
# ---- state
rep('  // asked for at the tile or in Status\n  state kAsk = ""\n','''  // the panther's leap: when, where to, what it does; when he last asked for it; and her being petted
  state pounce = {at: -100, tx: 0, ty: 0, dmg: 0, boss: false, done: true}
  state pnCd = -100
  state pnPet = {at: -100, n: 0}
  // asked for at the tile or in Status
  state kAsk = ""
''')
rep('  let kSkills = ["kn-bash", "kn-whirl"]','  let kSkCost = {"kn-bash": 3, "kn-whirl": 5, "kn-pounce": 6}\n  let kSkills = ["kn-bash", "kn-whirl", "kn-pounce"]')
rep('mpNow < get({"kn-bash": 3, "kn-whirl": 5}, ask, 0)','mpNow < get(kSkCost, ask, 0)')
rep('let kok = mpNow >= (k == "kn-bash" ? 3 : 5)','let kok = mpNow >= get(kSkCost, k, 0) && (k != "kn-pounce" || pnReady)')
# ---- where she is
rep("  // the town crier: he brings the mail, for either class.",'''  // the panther walks at his heel; by the west wall she comes round to his other side
  let pnS = 0.95 * mpx
  let pnK = clamp((mageX - fx - 14 * mpx) / (24 * mpx), 0, 1)
  let pnHX = mageX + lerp(20, -30, pnK * pnK * (3 - 2 * pnK)) * mpx
  let pnHY = mageY + sprH + 2 * mpx - 20 * pnS
  let pn = merge({at: -100, tx: 0, ty: 0, dmg: 0, boss: false, done: true}, pounce)
  let pnT = T - pn.at
  let pnOn = mode == "adventure" && pnT >= 0 && pnT < 1.1
  let pnReady = T - pnCd >= 10 || pnCd > T
  let pnP = T - pnPet.at
  let pnDo = mode == "adventure" || pnP < 0 || pnP >= 3 ? "" : ["nuzzle", "roar", "leap"][pnPet.n % 3]
  let pnHit = isKnight && hasMoogle && pnOn && pnT >= 0.35 && pn.done != true
  // the town crier: he brings the mail, for either class.''')
# ---- the skill, and the claws landing
rep('    } else if ask == "kn-whirl" {\n','''    } else if ask == "kn-pounce" {
      let prey = foeLive && fv.adv == true && fv.kind != "gold"
      if !hasMoogle || !prey && !bossLive {
        say = {at: T, text: str.pnNone, color: #c4ccf4}
      } else if !pnReady {
        say = {at: T, text: str.pnWait, color: #c4ccf4}
      } else {
        mp = mpNow - 6
        pnCd = T
        pounce = {at: T, tx: prey ? foePX + foeW / 2 : bossCX, ty: prey ? foePY + foeH : bossCY + 10 * mpx, dmg: prey ? 3 : kDmg * 2, boss: !prey, done: false, big: true}
        say = {at: T, text: str.pnStrike, color: #ffd23a}
        haptic()
      }
    } else if ask == "kn-whirl" {
''')
i=t.index('  // the panther pounces on a monster near him, never on a boss\n'); j=t.index('  // ---- another class: this life put away',i)
t=t[:i]+'''  // of her own accord she goes for a monster near him, never a boss
  every 4s {
    if isKnight && hasMoogle && mode == "adventure" && !adv.fainted && !pnOn && foeLive && fv.adv == true && fv.kind != "gold" && kDist < 70 * mpx && random() < 0.5 {
      pounce = {at: T, tx: foePX + foeW / 2, ty: foePY + foeH, dmg: 1, boss: false, done: false, big: false}
    }
  }
  when pnHit {
    pounce = merge(pn, {done: true})
    if pn.boss {
      if bossLive && bGuard {
        say = {at: T, text: str.kMiss, color: #8a90b8}
      } else if bossLive {
        adv = merge(adv, {bHp: max(0, adv.bHp - pn.dmg), bHitAt: T})
      }
    } else if foeLive && fv.adv == true && fv.kind != "gold" {
      if fv.hp <= pn.dmg { foe = merge(foe, {hp: 0, slain: true, deadAt: T + 0.1, x: foePX, y: foePY}) } else { foe = merge(foe, {hp: fv.hp - pn.dmg, hitAt: T}) }
    }
  }
'''+t[j:]
# ---- petting her: after everything else at home, before the rest in the rooms
pet='''isKnight && hasMoogle && %s && pnDo == "" && x >= pnHX && x <= pnHX + 36 * pnS && y >= pnHY && y <= pnHY + 21 * pnS {
        pnPet = {at: T, n: pnPet.n + 1}
        haptic()
      } else if '''
rep('      } else if mode == "room" && y < sceneH {\n','      } else if '+pet%'mode == "room"'+'mode == "room" && y < sceneH {\n')
a='      } else if visShown && !vis.done && vIn >= 1 && T < vis.until && x >= visX - 4'
rep(a,'      } else if '+pet%'!outThere'+a[len('      } else if '):])
# ---- the button: claws, filling up again as she rests
rep('''          } else {
            circle(ky, 35, 6, stroke: kok''','''          } else if k == "kn-pounce" {
            for c in [-1, 0, 1] { line(ky + c * 4 + 2.5, 29, ky + c * 4 - 2.5, 41, stroke: kok ? #ffd23a : #5a6078, width: 2) }
            if !pnReady { rect(ky - 8, 44, 16 * clamp((T - pnCd) / 10, 0, 1), 2, fill: #ffd23a) }
          } else {
            circle(ky, 35, 6, stroke: kok''')
# ---- drawn
lie=A[:14]+['.......okkkkkkooookkkkkkkoo.........','........oooooo....ooooooo...........']
lie=[r[:36].ljust(36,'.') for r in lie]
i=t.index('  let pantherB = ['); t=t[:i]+'  let pantherLie = [\n'+',\n'.join('    "%s"'%r for r in lie)+'\n  ]\n'+t[i:]
i=t.index('          // the panther, at his heel, on the ground\n'); j=t.index('        } else {\n',i)
t=t[:i]+'''          // the panther: at his heel, in the air at her prey, or having a moment with him
          let pnW = 36 * pnS
          let gk = !pnOn ? 0 : pnT < 0.35 ? pnT / 0.35 : pnT < 0.65 ? 1 : 1 - (pnT - 0.65) / 0.45
          let lk = pnDo != "leap" ? 0 : pnP < 0.8 ? pnP / 0.8 : pnP < 2 ? 1 : max(0, 1 - (pnP - 2) / 0.8)
          let near = pnDo == "nuzzle" ? sin(clamp(pnP / 3, 0, 1) * 3.1416) : 0
          let awayX = pnHX < mageX ? 1 : -1
          let pnX = lerp(pnHX, pn.tx - pnW / 2, gk) + awayX * (lk * 50 + near * 9 + near * sin(T * 5) * 1.5) * mpx
          let air = sin(gk * 3.1416) * 14 * mpx + sin(lk * 3.1416) * 30 * mpx
          let pnF = lerp(pnHY, pn.ty - 20 * pnS, gk)
          let pnY = pnF - air
          let aloft = air > mpx
          let pnLie = pnDo == "" && !walking && (mode == "sleep" || mode == "meditate")
          let pnL = pnOn ? (pnT < 0.65 ? pn.tx < pnHX + pnW / 2 : pn.tx > pnHX + pnW / 2) : pnDo == "leap" ? (pnP < 1.4 ? awayX < 0 : awayX > 0) : walking ? walkDX < 0 : awayX < 0
          let tilt = aloft ? (gk > 0 && pnT < 0.35 || lk > 0 && pnP < 0.4 ? -14 : 8) : pnDo == "roar" && pnP < 1.6 ? -7 : 0
          let eye = pnDo == "nuzzle" || pnLie || T % 5 < 0.15 ? #0b0916 : #ffd23a
          translate(pnX + pnW / 2, pnF + 19.6 * pnS) {
            scale(1, 0.22, 0, 0) { circle(0, 0, (aloft ? 10 : 14) * pnS, fill: alpha(#000000, aloft ? 0.3 : 0.45)) }
          }
          translate(pnX + (pnL ? pnW : 0), pnY + (pnLie ? 5 * pnS : 0)) {
            scale(pnL ? -1 : 1, 1, 0, 0) {
              rotate(tilt, 10 * pnS, 18 * pnS) {
                sprite(pnLie ? pantherLie : aloft || walking && floor(T * 6) % 2 == 0 ? pantherB : pantherA, 0, 0, pnS, palette: {S: #6a62a8, L: #3a3564, D: #1d1a30, k: #0b0916, o: #05040a, y: eye, n: #8a6478, c: #e8b840, R: #e03048})
              }
            }
          }
          let mouX = pnX + (pnL ? 3 : 33) * pnS
          if pnDo == "nuzzle" {
            for k in range(3) {
              let hp5 = (pnP * 0.6 + k / 3) % 1
              sprite(heart, mouX + (k * 6 - 10) * mpx, pnY - (2 + hp5 * 14) * mpx, mpx * 0.7, palette: {k: alpha(#4a0a1a, 1 - hp5), H: alpha(#ffd0dc, 1 - hp5), h: alpha(#ff4a7a, 1 - hp5)})
            }
            text(str.pnPurr, pnX + pnW / 2, pnY - 5 * mpx, size: 11, color: #ffe0f0, align: center, font: pixfont)
          } else if pnDo == "roar" && pnP < 1.6 {
            for k in range(3) {
              let rp = clamp((pnP - 0.2 - k * 0.25) / 0.8, 0, 1)
              if rp > 0 && rp < 1 { circle(mouX, pnY + 7 * pnS, (3 + rp * 20) * mpx, stroke: alpha(#ffe8a0, 0.8 * (1 - rp)), width: 2) }
            }
            text(str.pnRoar, pnX + pnW / 2 + sin(T * 40) * 1.5, pnY - 6 * mpx, size: 15, color: #ffd23a, align: center, font: pixfont)
          }
          // her claws
          if pnOn && pnT >= 0.33 && pnT < 0.75 {
            let ck5 = clamp((pnT - 0.33) / 0.14, 0, 1)
            let cf = 1 - clamp((pnT - 0.5) / 0.25, 0, 1)
            let cl = (pn.big == true ? 15 : 9) * mpx
            for c in [-1, 0, 1] {
              let cx6 = pn.tx + c * cl * 0.45
              let cy6 = pn.ty - 10 * mpx
              line(cx6 + cl * 0.5, cy6 - cl * 0.7, cx6 + cl * (0.5 - ck5), cy6 + cl * (1.4 * ck5 - 0.7), stroke: alpha(#e03048, 0.8 * cf), width: 2.4 * mpx)
              line(cx6 + cl * 0.5, cy6 - cl * 0.7, cx6 + cl * (0.5 - ck5), cy6 + cl * (1.4 * ck5 - 0.7), stroke: alpha(#ffffff, cf), width: mpx)
            }
          }
'''+t[j:]
# she's drawn in the layer home and dungeons share, over the monsters
i=t.index('        if isKnight {\n          // the panther: at his heel'); j=t.index('        } else {\n',i)
body=t[i+len('        if isKnight {\n'):j]
k=t.index('\n        }\n',j+len('        } else {\n'))
t=t[:i]+t[j+len('        } else {\n'):k+1].replace('          sprite(wild','        sprite(wild',1)+t[k+len('\n        }\n'):]
rep('      if hasMoogle {\n','      if hasMoogle && !isKnight {\n')
a=t.index("      translate(mode == \"adventure\" ? -camX : 0, 0) {\n      if foeShown {\n"); e=t.index('\n      }\n',a)+len('\n      }\n')
t=t[:e]+'      if isKnight && hasMoogle && !(mode == "leave" && T > av.at - 0.45 || mode == "return" && T < av.endAt + 0.5) {\n'+'\n'.join(l[2:] if l.startswith('  ') else l for l in body.split('\n'))+'      }\n'+t[e:]
open('w90.owl','w').write(t)
