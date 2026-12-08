import sys
p = sys.argv[1]; s = open(p).read()
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:80])
    s = s.replace(o, n)

rep('''  let hbY = 6
''', '''  let hbY = 6
  // his hearts have the top row up to "go home": they close up when there are
  // many, and become one heart and a number when even that doesn't fit
  let heartN = av.maxHp ?? 0
  let heartRoom = hbX - 8 - (fx + 2)
  let heartStep = min(12, (heartRoom - 10.5) / max(heartN - 1, 1))
  let heartsFit = heartStep >= 11
  let heartsW = heartsFit ? (heartN - 1) * heartStep + 10.5 : 56
''')
rep('''      for i in range(av.maxHp) {
        sprite(heart, fx + 2 + i * 12, 8, 1.5, palette''', '''      if !heartsFit {
        sprite(heart, fx + 2, 8, 1.5, palette: {k: #2a0a10, H: #ffd0dc, h: #ff4a6a})
        text("${av.hp}/${av.maxHp}", fx + 17, 13, size: 11, color: av.hp <= 2 ? #ff8a7a : #f8f8ff, align: start, font: pixfont)
      }
      for i in range(heartsFit ? av.maxHp : 0) {
        sprite(heart, fx + 2 + i * heartStep, 8, 1.5, palette''')
rep('x <= fx + 6 + av.maxHp * 12 && y >= 2', 'x <= fx + 6 + heartsW && y >= 2')

a = s.index("      let px0 = W * 0.3\n"); b = s.index("      rect(hbX, hbY, 50, 18, radius: 4, fill: alpha(#000020, 0.6))")
s = s[:a] + '''      // along the bottom wall, clear of the hearts: the way to the boss, then the boss's HP
      let barY = sceneH - 8
      let bossUp = bossShown && av.bHp > 0
      let px0 = fx + 2
      let px1 = W - wall - (bossUp ? 2 : 16)
      rect(px0, barY, px1 - px0, 5, radius: 2, fill: #2a2a48)
      if bossUp {
        rect(px0, barY, (px1 - px0) * clamp(av.bHp / av.bMax, 0, 1), 5, radius: 2, fill: #ff5a5a)
        rect(fx, sceneH - wall - 17, floorW, 17, fill: linear(0, sceneH - wall - 17, 0, sceneH - wall, [alpha(#04040c, 0), alpha(#04040c, 0.8)]))
        text(bossName, px0 + 1, sceneH - wall - 7, size: 11, color: #10080c, align: start, font: pixfont)
        text(bossName, px0, sceneH - wall - 8, size: 11, color: #ffb0a4, align: start, font: pixfont)
        if isArcher && bWeak != "" {
          let weakT = str.weakTo(elName[bWeak])
          text(weakT, px1, sceneH - wall - 8, size: 10, color: elCol[bWeak], align: end, font: pixfont)
          circle(px1 - len(weakT) * 5.4 - 7, sceneH - wall - 8, 3.5, fill: elCol[bWeak])
        }
      } else {
        let pk = clamp((advPX - startX) / (bossGateX - startX), 0, 1)
        rect(px0, barY, (px1 - px0) * pk, 5, radius: 2, fill: #ffe070)
        circle(px0 + (px1 - px0) * pk, barY + 2.5, 4, fill: #f8f8ff)
        circle(px1 + 9, barY + 2.5, 5, fill: #d84a4a)
        rect(px1 + 7, barY + 0.5, 1.5, 1.5, fill: #10080c)
        rect(px1 + 10, barY + 0.5, 1.5, 1.5, fill: #10080c)
      }
''' + s[b:]
a = s.index("      if bossShown && av.bHp > 0 {\n        text(bossName, px0, 30"); b = s.index("      if (av.bDeadAt ?? -100) > -50 && T >= av.bDeadAt && T - av.bDeadAt < 2.6 {", a)
s = s[:a] + s[b:]

# a short tile has no row for the skills under the quiver: they go beside it
rep('''  let heartN = av.maxHp ?? 0
''', '''  let hudTall = sceneH >= 100
  let skX = hudTall ? fx + 12 : fx + 98
  let skY = hudTall ? 58 : 36
  let skStep = hudTall ? 28 : 25
  let heartN = av.maxHp ?? 0
''')
rep('''          let kx = fx + 12 + i * 28
          let ky = 58
''', '''          let kx = skX + i * skStep
          let ky = skY
''')
rep('!adv.fainted && y >= 46 && y <= 70 && x >= fx && x <= fx + 12 + 4 * 28 {', '!adv.fainted && abs(y - skY) <= 12 && x >= skX - 12 && x < skX - 12 + 4 * skStep {')
rep('let si = floor((x - fx) / 28)', 'let si = floor((x - skX + 12) / skStep)')
rep('x >= fx + 46 && x <= fx + 86 && y >= 18 && y <= 44', 'x >= fx + 46 && x < fx + 86 && y >= 18 && y <= 44')
rep('''      text(str.plusG(av.gil), hbX + 50, hbY + 32, size: 12, color: #ffe070, align: end, font: pixfont)
      if (av.bonus ?? 1) > 1 {''', '''      if hudTall || !isArcher || W >= 280 {
        text(str.plusG(av.gil), hbX + 50, hbY + 32, size: 12, color: #ffe070, align: end, font: pixfont)
      }
      if (av.bonus ?? 1) > 1 && (hudTall || !bossUp) {''')
open(p, 'w').write(s); print("ok")
