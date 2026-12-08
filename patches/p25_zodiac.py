# the twelve signs: a shard a clear night, three shards to a class's star
import sys
p=sys.argv[1]; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:110]); t=t.replace(a,b)
# ---- texts
rep('      n82c: "','''      zNames: ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]
      zBuffs: ["+10 max MP", "+1 heart on trips", "his star: the way to the Astral Sage", "the quiver holds 20 more arrows", "critical hits 10% likelier", "his star: 200 G", "beasts drain 15% less Spirit", "beasts hit harder (+0.5)", "his star: 200 G"]
      zTitle: "The star chart"
      zHint: "Each clear night, the telescope on the roof finds a shard. Three shards make a class's star. A shard helps the class that found it."
      zShard: n => "star shard ${n}/3"
      zWhole: "the star is whole!"
      zUnknown: "???"
      zNext: "next"
      zOpen: "Star chart"
      n82d: "The zodiac: twelve signs to find from the roof. A clear night at the telescope gives a star shard, and three make a class's star. The first two each give that class a lasting boost. The table on the roof opens the star chart."
      n82c: "''')
rep('items: [str.n82a, str.n82b, str.n82c]}','items: [str.n82a, str.n82b, str.n82c, str.n82d]}')
rep('recSage: "Sage\'s chart"','recSage: "Star shards"')
rep("Own everything in the shop and the roof's star chart shows a new constellation: each clear night at the telescope fills a star, and the third falls on the roof. Tap it:","Each clear night, the roof's telescope finds a star shard, a sign of the zodiac: three make a class's star, and the first two each give that class a boost. Own everything in the shop with the mage's star whole, and it falls on the roof. Tap it:")
rep("and the star chart). He also","and the star chart of all twelve signs). He also")
# ---- state, and what he has
rep('  // the Astral Sage: seven clear nights at the telescope once everything\'s bought\n  state sageStars = [] persist\n','''  // the star shards found: the mage's, by night (three are the Sage's star), and the other classes' counts
  state sageStars = [] persist
  state zodiac = {} persist
  // a look through the telescope, when it's over, and the sign it showed
  state gaze = false
  state gazeAt = -100
  state zFound = {at: -100, k: 0}
''')
i=t.index('  let advMaxHp = '); 
t=t[:i]+'''  // the zodiac: three signs to a class, each a shard of its star; lines in a 10 by 10 box
  let zLines = [
    [[[0, 6], [5, 3], [8, 4], [10, 6]]],
    [[[0, 0], [4, 5], [5, 7], [6, 5], [10, 1]], [[5, 7], [5, 10]]],
    [[[2, 0], [2, 5], [0, 10]], [[7, 0], [7, 5], [9, 10]], [[2, 5], [7, 5]]],
    [[[5, 0], [5, 5], [1, 10]], [[5, 5], [9, 9]]],
    [[[10, 1], [8, 0], [6, 2], [7, 5], [1, 6], [0, 9]], [[7, 5], [8, 9]]],
    [[[0, 2], [3, 3], [5, 6], [8, 7], [10, 10]], [[3, 3], [6, 0]], [[5, 6], [3, 10]]],
    [[[1, 9], [2, 4], [5, 0], [9, 4], [8, 9]], [[2, 4], [9, 4]]],
    [[[0, 1], [2, 3], [4, 4], [5, 7], [7, 10], [10, 9], [9, 7]], [[2, 3], [1, 6]]],
    [[[1, 8], [2, 4], [5, 1], [7, 4], [10, 5], [8, 9], [1, 8]], [[2, 4], [7, 4], [8, 9]]],
    [[[0, 2], [5, 4], [10, 1], [7, 7], [4, 9], [0, 2]]],
    [[[0, 3], [3, 1], [5, 4], [8, 2], [10, 4]], [[5, 4], [4, 8], [7, 10]]],
    [[[0, 1], [2, 0], [3, 2], [1, 3], [0, 1]], [[3, 2], [5, 10], [8, 5]], [[8, 5], [10, 4], [10, 7], [8, 5]]]
  ]
  let zCls = ["mage", "archer", "druid", "knight"]
  let zCol = [#8ab8ff, #8ae07a, #7af0e0, #ffb070]
  // a Sage has his star, however few nights it once took
  let zCounts = [indexOf(owned, "sage") >= 0 ? 3 : min(3, len(sageStars)), min(3, get(zodiac, "archer", 0)), min(3, get(zodiac, "druid", 0)), 0]
  let zC = max(0, indexOf(zCls, cls))
  let zN = zCounts[zC]
'''+t[i:]
# ---- the boosts
rep('  let advMaxHp = 3 + ','  let advMaxHp = 3 + (cls == "mage" && zN >= 2 ? 1 : 0) + ')
rep(': 10 + level * 5 + (indexOf(owned, "staff")',': 10 + (zN >= 1 ? 10 : 0) + level * 5 + (indexOf(owned, "staff")')
rep('let quiverCap = indexOf(owned, "quiver") >= 0 ? 80 : 40','let quiverCap = (indexOf(owned, "quiver") >= 0 ? 80 : 40) + (cls == "archer" && zN >= 1 ? 20 : 0)')
rep('let critP = isArcher && indexOf(owned, "hawkeye") >= 0 ? 0.3 : 0.15','let critP = (isArcher && indexOf(owned, "hawkeye") >= 0 ? 0.3 : 0.15) + (isArcher && zN >= 2 ? 0.1 : 0)')
rep('let beastDmg = 1 + ','let beastDmg = 1 + (zN >= 2 ? 0.5 : 0) + ')
rep('let beastDrain = indexOf(owned, "drum") >= 0 ? 0.7 : 1','let beastDrain = (indexOf(owned, "drum") >= 0 ? 0.7 : 1) * (zN >= 1 ? 0.85 : 1)')
# ---- the telescope
i=t.index('            starNight = starKey\n            xp = xp + 15\n'); j=t.index("        } else if roomId == \"roof\" && x >= scX - 6",i)
t=t[:i]+'''            gazeAt = T + sqrt(pow(tsSX - roomPX, 2) + pow(tsSY - roomPY, 2)) / 70 + 1
            gaze = true
            haptic()
          }
'''+t[j:]
rep('          // the star chart: the map\n          tab = "quest"\n','          // the star chart\n          tab = "stars"\n')
rep('  when ammoNext {','''  // through the telescope on a clear night: once a night, the next shard of his class's star
  when gaze {
    gaze = false
    if starNight != starKey {
      let had = zN
      let sign = zC * 3 + zN
      starNight = starKey
      xp = xp + 15
      stats = set(stats, "stars", get(stats, "stars", 0) + 1)
      if had < 3 {
        zFound = {at: gazeAt, k: sign}
        if cls == "mage" {
          sageStars = sageStars + [starKey]
        } else {
          zodiac = set(zodiac, cls, had + 1)
          if had == 2 { gil = gil + 200 }
        }
        if had == 2 && sageQuest { say = {at: gazeAt + 7, text: str.sageFell, color: #c8f4ff} }
      } else {
        say = {at: gazeAt, text: str.newStar, color: #fffbe0}
      }
    }
  }
  when ammoNext {''')
# ---- the table's chart, and the signs in the night sky
i=t.index('        if sageQuest || hasSage {\n          // the Sage\'s constellation'); j=t.index('        // the telescope on its tripod, aimed at the sky',i)
t=t[:i]+'''        // his class's star on it, a dot filled for each shard
        path(sageSky.map(q => [scX + q[0] * mpx, scY + q[1] * mpx]), stroke: alpha(#3a4a8a, 0.6), width: 1)
        for q, k in sageSky {
          circle(scX + q[0] * mpx, scY + q[1] * mpx, (k < zN ? 1 : 0.7) * mpx, fill: k < zN ? #2a6ad8 : alpha(#2a3a7a, 0.35))
        }
'''+t[j:]
rep('''          circle(W * 0.16, topW * 0.3, 7 * mpx, fill: #f4f0d0)
''','''          // his class's three signs: faint until he's found them
          let zu = min(W * 0.01, topW * 0.045)
          for i in range(3) {
            let zx = W * (0.3 + 0.17 * i)
            for l in zLines[zC * 3 + i] {
              path(l.map(q => [zx + q[0] * zu, topW * 0.08 + q[1] * zu]), stroke: alpha(zCol[zC], i < zN ? 0.7 : 0.15), width: 1)
              for q in l {
                circle(zx + q[0] * zu, topW * 0.08 + q[1] * zu, i < zN ? 1.6 : 0.8, fill: alpha(#ffffff, i < zN ? 1 : 0.35))
              }
            }
          }
          circle(W * 0.16, topW * 0.3, 7 * mpx, fill: #f4f0d0)
''')
# ---- a shard found
a='      if T >= rebirthAt && T - rebirthAt < 5 {\n'
rep(a,'''      if T >= zFound.at && T - zFound.at < 7 {
        // the sign draws itself, star by star
        let zt = T - zFound.at
        let za = clamp(min(zt * 2, (7 - zt) * 1.5), 0, 1)
        let zc = zCol[floor(zFound.k / 3)]
        let zu = min(W, sceneH) * 0.04
        let zx = W / 2 - 5 * zu
        let zy = sceneH * 0.12
        rect(0, 0, width, sceneH, fill: alpha(#050820, 0.88 * za))
        for k in range(30) {
          circle(W * hash(k, 660), sceneH * hash(k, 661), 0.6 + hash(k, 662), fill: alpha(#ffffff, za * (0.35 + 0.3 * sin(Tq * 2 + k))))
        }
        circle(W / 2, zy + 5 * zu, 8 * zu, fill: radial(W / 2, zy + 5 * zu, 8 * zu, [alpha(zc, 0.25 * za), alpha(zc, 0)]))
        for l in zLines[zFound.k] {
          for q, k in l {
            let zp = clamp(zt * 3 - 1 - k, 0, 1)
            if k > 0 && zp > 0 {
              line(zx + l[k - 1][0] * zu, zy + l[k - 1][1] * zu, zx + lerp(l[k - 1][0], q[0], zp) * zu, zy + lerp(l[k - 1][1], q[1], zp) * zu, stroke: alpha(zc, za), width: 1.5)
            }
            if zp >= 1 || k == 0 {
              circle(zx + q[0] * zu, zy + q[1] * zu, 7, fill: radial(zx + q[0] * zu, zy + q[1] * zu, 7, [alpha(#ffffff, 0.6 * za), alpha(#ffffff, 0)]))
              circle(zx + q[0] * zu, zy + q[1] * zu, 2.4, fill: alpha(#ffffff, za))
            }
          }
        }
        let zb = za * clamp(zt - 1.5, 0, 1)
        text(str.zNames[zFound.k], W / 2, sceneH * 0.66, size: 26, color: alpha(#ffffff, zb), align: center, font: pixfont)
        text(zFound.k % 3 == 2 ? str.zWhole : str.zShard(zFound.k % 3 + 1), W / 2, sceneH * 0.66 + 24, size: 14, color: alpha(zc, zb), align: center, font: pixfont)
        text(str.zBuffs[zFound.k] ?? "", W / 2, sceneH * 0.66 + 44, size: 13, color: alpha(#ffe070, zb), align: center, font: pixfont)
      }
'''+a)
# ---- the star chart's screen
rep(''' + (sageQuest ? [[str.recSage, "${min(len(sageStars), len(sageSky))}/${len(sageSky)}"]] : [])''',''' + [[str.recSage, "${zN}/3"]]''')
rep('''          for k in range(3).filter(k => vials[k] > 0) {
            Button {''','''          Button {
            text: str.zOpen
            color: #8ab8ff
            onTap: tab = "stars"
          }
          for k in range(3).filter(k => vials[k] > 0) {
            Button {''')
i=t.index('      if tab == "quest" {\n        // today\'s three quests')
t=t[:i]+'''      if tab == "stars" {
        Column {
          gap: 8
          padding: 14
          background: linear(0, 0, 0, 1, [#1a2460, #0a0e30, #05071c])
          border: 2
          borderColor: #f4f4fc
          radius: 6
          Text { text: str.zTitle; font: pixfont; fontSize: 15; color: #ffe070 }
          Text { text: str.zHint; font: pixfont; fontSize: 11; color: #c4ccf4 }
          // the twelve signs in a ring, the four stars within
          Canvas {
            height: 330
            let cx = width / 2
            let cy = 165
            let R = min(width / 2 - 34, 128)
            for k in range(50) {
              circle(hash(k, 670) * width, hash(k, 671) * 330, 0.5 + 0.6 * hash(k, 672), fill: alpha(#ffffff, 0.15 + 0.35 * hash(k, 673)))
            }
            circle(cx, cy, R + 26, stroke: alpha(#c8a040, 0.35), width: 1)
            circle(cx, cy, R - 34, stroke: alpha(#c8a040, 0.35), width: 1)
            for k in range(12) {
              let ci = floor(k / 3)
              let lit = k % 3 < zCounts[ci]
              let nxt = ci == zC && k % 3 == zN
              let zx = cx + cos(rad(k * 30 - 120)) * R
              let zy = cy + sin(rad(k * 30 - 120)) * R
              if lit || nxt {
                circle(zx, zy, 28, fill: radial(zx, zy, 28, [alpha(zCol[ci], lit ? 0.35 : 0.12 + 0.1 * sin(time * 3)), alpha(zCol[ci], 0)]))
              }
              for l in zLines[k] {
                path(l.map(q => [zx + (q[0] - 5) * 3, zy + (q[1] - 5) * 3 - 5]), stroke: alpha(zCol[ci], lit ? 0.9 : nxt ? 0.5 : 0.25), width: 1)
                for q in l {
                  circle(zx + (q[0] - 5) * 3, zy + (q[1] - 5) * 3 - 5, lit ? 1.8 : 1.1, fill: alpha(#ffffff, lit ? 1 : 0.4))
                }
              }
              text(str.zNames[k], zx, zy + 19, size: 9, color: lit ? #ffffff : nxt ? #ffe070 : #7a84b8, align: center, font: pixfont)
            }
            // each class's star, of three shards
            for ci in range(4) {
              let sx = cx + cos(rad(ci * 90 - 90)) * 40
              let sy = cy + sin(rad(ci * 90 - 90)) * 40
              if zCounts[ci] == 3 {
                circle(sx, sy, 30, fill: radial(sx, sy, 30, [alpha(zCol[ci], 0.45 + 0.15 * sin(time * 2)), alpha(zCol[ci], 0)]))
              }
              for s in range(3) {
                let a = s * 120 - 90
                path([[sx, sy], [sx + cos(rad(a - 50)) * 9, sy + sin(rad(a - 50)) * 9], [sx + cos(rad(a)) * 21, sy + sin(rad(a)) * 21], [sx + cos(rad(a + 50)) * 9, sy + sin(rad(a + 50)) * 9]], closed: true, fill: s < zCounts[ci] ? mix(zCol[ci], #ffffff, 0.2 * s) : alpha(zCol[ci], 0.1), stroke: alpha(zCol[ci], 0.6), width: 1)
              }
            }
          }
          for ci in range(4) {
            let known = any(classList, c => c.id == zCls[ci])
            Row {
              Text { text: known ? classList.find(c => c.id == zCls[ci]).name : str.zUnknown; font: pixfont; fontSize: 14; color: known ? zCol[ci] : #6a74a8; weight: 1 }
              Text { text: "${zCounts[ci]}/3"; font: pixfont; fontSize: 13; color: known ? #f8f8ff : #6a74a8 }
            }
            for k in range(3) {
              let lit = k < zCounts[ci]
              Row {
                gap: 8
                Text { text: str.zNames[ci * 3 + k]; font: pixfont; fontSize: 12; color: lit ? #ffffff : ci == zC && k == zN ? #ffe070 : #7a84b8; width: 96 }
                Text { text: known ? str.zBuffs[ci * 3 + k] ?? str.zUnknown : str.zUnknown; font: pixfont; fontSize: 12; color: lit ? #8ae0ff : #7a84b8; weight: 1 }
                if ci == zC && k == zN { Text { text: str.zNext; font: pixfont; fontSize: 11; color: #ffe070 } }
              }
            }
          }
        }
      }
'''+t[i:]
open(p,'w').write(t)
