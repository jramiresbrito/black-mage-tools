import sys
p = sys.argv[1]; s = open(p).read()
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:90])
    s = s.replace(o, n)
rep('''      cured: "Cure! +1 ♥"
''', '''      cured: "Cure! +1 ♥"
      itemShield: "Shield: blocks a monster out there, 10 MP"
      shieldUp: "Shield!"
      shieldHave: "the shield is up"
      shieldHit: "Blocked!"
''')
rep('''    {id: "cure", kind: "spell", name: str.itemCure, price: 900},
''', '''    {id: "cure", kind: "spell", name: str.itemCure, price: 900},
    {id: "shield", kind: "spell", name: str.itemShield, price: 800},
''')
# a save that had bought the shop out keeps the Sage's quest
rep('''  let shopAll = !any(shop.filter(i => i.kind != "item" && i.kind != "stone"), ''', '''  // the Shield came later: a shop bought out before it still counts
  let shopAll = !any(shop.filter(i => i.kind != "item" && i.kind != "stone" && i.id != "shield"), ''')
rep('''  let hasCure = cls''', '''  let hasShield = cls == "mage" && indexOf(owned, "shield") >= 0
  let hasCure = cls''')
rep('''  let hbY = 6
''', '''  let hbY = 6
  // the Shield's button, by the Ethers; the Sage's Starfall goes before it
  let shX = fx + (job == "sage" ? 94 : 64)
''')
# the block
a = '''  when foeTouch {
    foe = merge(foe, {hp: 0, deadAt: T, reward: 0, x: foePX, y: foePY})
'''
i = s.index(a); j = s.index("\n  // the boss's swell is done", i)
body = s[i + len("  when foeTouch {\n"):j]
assert body.rstrip().endswith("}")
inner = body.rstrip()[:-1].rstrip("\n ")
s = s[:i] + '''  when foeTouch {
    if adv.shield == true && !adv.fainted {
      // the Shield takes it, breaks, and deals 1; what lives is thrown back
      adv = merge(adv, {shield: false, shAt: T})
      say = {at: T, text: str.shieldHit, color: #8ae0ff}
      if fv.hp <= 1 {
        stats = set(stats, "kill", get(stats, "kill", 0) + 1)
        adv = merge(adv, {gil: adv.gil + fv.reward, kills: adv.kills + 1})
        gil = gil + fv.reward
        wins = wins + 1
        xp = xp + 3
        foe = merge(foe, {hp: 0, deadAt: T, x: foePX, y: foePY})
      } else {
        let away = foePX + foeW / 2 >= advPX + sprW / 2 ? 1 : -1
        let nx = advPX + sprW / 2 - foeW / 2 + away * 30 * mpx
        foe = merge(foe, {hp: fv.hp - 1, hitAt: T, sx: nx, sy: foeLY, tx: nx + away * 20 * mpx, ty: foeLY, sat: T})
      }
      haptic()
    } else {
''' + "\n".join(("  " + l if l.strip() else l) for l in inner.split("\n")) + "\n    }\n  }" + s[j:]
# the tap
rep('''        } else if mode == "adventure" && hasCure && !adv.fainted &&''', '''        } else if mode == "adventure" && hasShield && !adv.fainted && abs(x - shX) <= 14 && y >= 20 && y <= 46 {
          // the Shield: up until a monster breaks it
          if adv.shield == true {
            say = {at: T, text: str.shieldHave, color: #c4ccf4}
          } else if mpNow >= 10 {
            mp = mpNow - 10
            adv = merge(adv, {shield: true, shUp: T})
            say = {at: T, text: str.shieldUp, color: #8ae0ff}
            haptic()
          } else {
            say = {at: T, text: str.needMp, color: #ff8a7a}
          }
        } else if mode == "adventure" && hasCure && !adv.fainted &&''')
# around him
rep('''        if T >= av.hurtAt && T - av.hurtAt < 0.8 {
          text(str.ouch''', '''        if av.shield == true {
          // the Shield: a bubble over all of him, motes going round it
          let shY = my + sprH * 0.5
          let shR = sprH * 0.6 * clamp((T - (av.shUp ?? -100)) / 0.25, 0.2, 1) + sin(T * 3)
          circle(hx, shY, shR, fill: radial(hx, shY, shR, [alpha(#8ae0ff, 0.06), alpha(#8ae0ff, 0.16), alpha(#8ae0ff, 0.4)]))
          circle(hx, shY, shR, stroke: alpha(#c8f4ff, 0.75 + 0.2 * sin(T * 4)), width: 2)
          for k in range(6) {
            let sa = rad(k * 60 + T * 50)
            rect(hx + cos(sa) * shR - mpx / 2, shY + sin(sa) * shR - mpx / 2, mpx, mpx, fill: #ffffff)
          }
        } else if T >= (av.shAt ?? -100) && T - (av.shAt ?? -100) < 0.6 {
          // broken: its shards fly out
          let sp = (T - av.shAt) / 0.6
          for k in range(12) {
            let sa = rad(k * 30 + 10)
            let sd = sprH * (0.6 + sp * 0.5)
            rect(hx + cos(sa) * sd, my + sprH * 0.5 + sin(sa) * sd, 2 * mpx, mpx, fill: alpha(#c8f4ff, 1 - sp))
          }
        }
        if T >= av.hurtAt && T - av.hurtAt < 0.8 {
          text(str.ouch''')
# its button
rep('''      if isSage {
        // Starfall, ready once a trip''', '''      if hasShield {
        // the Shield's button: a crest, filled while it's up
        let shC = av.shield == true || mpNow >= 10 ? #8ae0ff : #5a6078
        circle(shX, 33, 11, fill: alpha(#000020, 0.55))
        circle(shX, 33, 11, stroke: shC, width: 1.5)
        path([[shX - 5, 28], [shX, 26], [shX + 5, 28], [shX + 4.5, 34], [shX, 40], [shX - 4.5, 34]], closed: true, fill: alpha(shC, av.shield == true ? 1 : 0.2))
        path([[shX - 5, 28], [shX, 26], [shX + 5, 28], [shX + 4.5, 34], [shX, 40], [shX - 4.5, 34]], closed: true, stroke: shC, width: 1.5)
      }
      if isSage {
        // Starfall, ready once a trip''')
import re
m = re.search(r'      n70e: "[^\n]*\n', s)
s = s[:m.end()] + '      n70f: "A new spell in the shop: Shield. Tap its crest out there (10 MP) and the next monster to touch him hurts itself instead, for 1."\n' + s[m.end():]
rep('str.n70d, str.n70e]', 'str.n70d, str.n70e, str.n70f]')
open(p, 'w').write(s); print("ok")
