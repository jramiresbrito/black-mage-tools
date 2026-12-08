import sys, re
p = sys.argv[1]; s = open(p).read()
def rep(o, n, c=1):
    global s
    assert s.count(o) == c, (s.count(o), o[:110])
    s = s.replace(o, n)

# ---- text
rep('''      rebirthGo: "Be reborn as an Archer"
''', '''      rebirthGo: "Be reborn as an Archer"
      homeFirst: "come home first"
      transTitle: "transfigure"
      transText: "Become any class you've unlocked. Each keeps its own level, look and trophies; Gil, herbs and Ethers are shared."
      transGo: "become"
      transNow: "now"
      classMage: "Mage"
      classArcher: "Archer"
      levelOf: n => "LV ${n}"
      groveTitle: "the grove"
      groveTrees: n => "Trees grown: ${n} of 3"
      groveStock: (a, c, w) => "Arrows ${a}/${c} · wood ${w}"
      groveEl: (e, n, a) => "${e} stones ${n} · arrows ${a}/20"
      groveCut: "cut"
      groveFletch: "+5"
      groveWorld: "touch the World Tree"
''')
rep('itemShield: "Shield: blocks a monster out there, 10 MP"', 'itemShield: "Shield: blocks one hit from monsters, 10 MP"')
m = re.search(r'      n70f: "[^\n]*\n', s)
s = s[:m.end()] + '      n70g: "Transfigure: once the Archer is unlocked, Status switches between him and the mage, at home."\n' + s[m.end():]
rep('str.n70e, str.n70f]', 'str.n70e, str.n70f, str.n70g]')

# ---- each class's own life
rep('''  state mageXp = 0 persist
  state mageJob = "black" persist
  state mageRobe = "default" persist
''', '''  // the classes he isn't now, each as he left it: {mage: {xp, job, robe}, …}
  state lives = {} persist
''')
rep('''  state rebirthAt = -100
''', '''  state rebirthAt = -100
  state transAt = -100
''')
rep('''  let rebirthReady = cls == "mage" && indexOf(trophies, "eclipse") >= 0
''', '''  let rebirthReady = cls == "mage" && indexOf(trophies, "eclipse") >= 0 && indexOf(owned, "archer") < 0
  // he changes class only at home
  let outThere = adv.on || advPhase != ""
  let classList = [{id: "mage", name: str.classMage, job: "black"}] + (indexOf(owned, "archer") >= 0 ? [{id: "archer", name: str.classArcher, job: "archer"}] : [])
''')
rep('''  on level { if value > old { lvlUpAt = T } }
''', '''  // another class's level isn't a level gained
  on level { if value > old && (T - transAt > 1 || transAt > T) { lvlUpAt = T } }
  on cls { mp = min(mp, maxMp) }
''')
rep('''                mageXp = xp
                mageJob = job
                mageRobe = robe
''', '''                lives = set(lives, "mage", {xp: xp, job: job, robe: robe})
''')
rep('''            text: T - rebirthAsk < 6 && rebirthAsk <= T ?''', '''            text: outThere ? str.homeFirst : T - rebirthAsk < 6 && rebirthAsk <= T ?''')
rep('''              if T - rebirthAsk < 6 && rebirthAsk <= T {
''', '''              if outThere {
              } else if T - rebirthAsk < 6 && rebirthAsk <= T {
''')
rep('''      if tab == "status" && isArcher && indexOf(atro, "blight") >= 0 {''', '''      if tab == "status" && len(classList) > 1 {
        Column {
          gap: 8
          padding: 14
          background: linear(0, 0, 0, 1, [#6a4ad0, #3a2490, #1a1048])
          border: 2
          borderColor: #d8c8ff
          radius: 6
          Text { text: str.transTitle; font: pixfont; fontSize: 14; color: #f0e8ff }
          Text { text: str.transText; font: pixfont; fontSize: 11; color: #d8c8ff }
          for c in classList {
            Row {
              gap: 8
              align: center
              Text { text: c.name; font: pixfont; fontSize: 14; color: c.id == cls ? #ffe070 : #f8f8ff; weight: 1 }
              Text { text: str.levelOf(c.id == cls ? level : floor(sqrt(get(get(lives, c.id, {}), "xp", 0) / 15)) + 1); font: pixfont; fontSize: 13; color: #d8c8ff }
              if c.id == cls {
                Text { text: str.transNow; font: pixfont; fontSize: 13; color: #ffe070 }
              } else {
                Button {
                  text: outThere ? str.homeFirst : str.transGo
                  color: outThere ? #8a90b8 : #ffe070
                  onTap: {
                    if !outThere {
                      // he puts this life away as it is, and takes the other up where it was
                      let to = merge({xp: 0, job: c.job, robe: "default"}, get(lives, c.id, {}))
                      transAt = T
                      lives = set(lives, cls, {xp: xp, job: job, robe: robe})
                      xp = to.xp
                      job = to.job
                      robe = to.robe
                      cls = c.id
                      dgPick = ""
                      room = {id: "", at: T, until: -100}
                      say = {at: T + 1, text: c.name, color: #ffe070}
                      close()
                      haptic()
                    }
                  }
                }
              }
            }
          }
        }
      }
      if tab == "status" && isArcher && !outThere {
        // the grove's work from here too: a short tile has no room for the trees and the bench
        Column {
          gap: 8
          padding: 14
          background: linear(0, 0, 0, 1, [#3a7a3a, #1e4a24, #102814])
          border: 2
          borderColor: #c8f0b0
          radius: 6
          Text { text: str.groveTitle; font: pixfont; fontSize: 14; color: #e8ffd8 }
          Row {
            gap: 8
            align: center
            Text { text: str.groveTrees(count(treeG, g => g >= 1)); font: pixfont; fontSize: 13; color: #e8ffd8; weight: 1 }
            Button {
              text: str.groveCut
              color: any(treeG, g => g >= 1) ? #ffe070 : #8ab08a
              onTap: {
                let grownN = count(treeG, g => g >= 1)
                if len(grove) < 3 {
                  grove = [nowS, nowS, nowS]
                } else if grownN > 0 {
                  let was = treeG
                  wood = wood + 2 * grownN
                  stats = set(stats, "wood", get(stats, "wood", 0) + grownN)
                  grove = range(3).map(j => was[j] >= 1 ? nowS : grove[j])
                  haptic()
                }
              }
            }
          }
          Row {
            gap: 8
            align: center
            Text { text: str.groveStock(arrows, quiverCap, wood); font: pixfont; fontSize: 13; color: #e8ffd8; weight: 1 }
            Button {
              text: str.groveFletch
              color: wood > 0 && arrows + 5 <= quiverCap ? #ffe070 : #8ab08a
              onTap: {
                if wood > 0 && arrows + 5 <= quiverCap {
                  wood = wood - 1
                  arrows = arrows + 5
                  stats = set(stats, "fletch", get(stats, "fletch", 0) + 5)
                  haptic()
                }
              }
            }
          }
          for el in elIds {
            if get(stones, el, 0) > 0 {
              Row {
                gap: 8
                align: center
                Text { text: str.groveEl(elName[el], get(stones, el, 0), get(earr, el, 0)); font: pixfont; fontSize: 13; color: elCol[el]; weight: 1 }
                Button {
                  text: str.groveFletch
                  color: wood > 0 && get(earr, el, 0) <= 15 ? #ffe070 : #8ab08a
                  onTap: {
                    if wood > 0 && get(stones, el, 0) > 0 && get(earr, el, 0) <= 15 {
                      stones = set(stones, el, get(stones, el, 0) - 1)
                      wood = wood - 1
                      earr = set(earr, el, get(earr, el, 0) + 5)
                      stats = set(stats, "fletch", get(stats, "fletch", 0) + 5)
                      haptic()
                    }
                  }
                }
              }
            }
          }
          if wardenReady {
            Button {
              text: str.groveWorld
              color: #ffe070
              onTap: {
                if wardenReady {
                  owned = owned + ["warden"]
                  job = "warden"
                  if indexOf(atro, "warden") < 0 { atro = atro + ["warden"] }
                  castAt = T
                  say = {at: T, text: str.wardenWon, color: #b8ffcf}
                  close()
                  haptic()
                }
              }
            }
          }
        }
      }
      if tab == "status" && isArcher && indexOf(atro, "blight") >= 0 {''')
# the change, seen at home
rep('''      if T >= rebirthAt && T - rebirthAt < 5 {
        let rbt''', '''      if T >= transAt && T - transAt < 2 {
        // transfigured: a flash, a ring going out, sparks in both classes' colors
        let tt = (T - transAt) / 2
        rect(0, 0, width, sceneH, fill: alpha(#f0e8ff, max(0, 1 - tt * 1.6)))
        circle(hx, my + sprH / 2, tt * W * 0.6, stroke: alpha(#b89aff, 1 - tt), width: 3)
        for k in range(20) {
          let ta = rad(k * 18)
          let td = tt * W * (0.2 + 0.3 * hash(k, 640))
          rect(hx + cos(ta) * td, my + sprH / 2 + sin(ta) * td, mpx * 1.5, mpx * 1.5, fill: alpha(k % 2 == 0 ? #8a6aff : #5ad88a, 1 - tt))
        }
      }
      if T >= rebirthAt && T - rebirthAt < 5 {
        let rbt''')

# ---- one payout for every way a boss falls
starts = [m.start() for m in re.finditer(r' *let reward = floor\(\(50 \+ 4 \* level', s)]
assert len(starts) == 4
for st in reversed(starts):
    e = re.compile(r'( *)adv = merge\(adv, \{bHp: 0, bDeadAt: T \+ (0\.\d), bReward: reward[^\n]*\n').search(s, st)
    star = 'starKill' in s[st:e.start()]
    new = (e.group(1) + 'stats = set(stats, "starKill", get(stats, "starKill", 0) + 1)\n' if star else '') + e.group(1) + 'adv = merge(adv, {bHp: 0, bDeadAt: T + ' + e.group(2) + '})\n'
    s = s[:st] + new + s[e.end():]
rep('''  // a monster that reaches him hurts''', '''  // the boss has fallen, however it was: the pay, the trophy, the tally
  when mode == "adventure" && (adv.bMax ?? 0) > 0 && adv.bHp <= 0 && adv.bPaid != true {
    let reward = floor((50 + 4 * level + floor(random() * 25)) * (1 + 0.3 * tier) * (adv.bonus ?? 1))
    adv = merge(adv, {bPaid: true, bReward: reward, gil: adv.gil + reward, kills: adv.kills + 1})
    stats = merge(stats, {boss: get(stats, "boss", 0) + 1, flawless: get(stats, "flawless", 0) + (adv.hurtAt < adv.at ? 1 : 0), chaos: get(stats, "chaos", 0) + (bossKind == "chaos" ? 1 : 0), blight: get(stats, "blight", 0) + (bossKind == "blight" ? 1 : 0)})
    if isArcher {
      if indexOf(atro, dg.id) < 0 { atro = atro + [dg.id] }
      let dropEl = dg.res == "*" || (dg.res ?? "") == "" ? "holy" : dg.res
      stones = set(stones, dropEl, min(9, get(stones, dropEl, 0) + 1))
    } else if indexOf(trophies, dg.id) < 0 {
      trophies = trophies + [dg.id]
    }
    if bossKind == "eclipse" {
      say = {at: T + 1.2, text: str.eclipseFall, color: #ffe08a}
    } else if bossKind == "blight" {
      say = {at: T + 1.2, text: str.blightFall, color: #c8ff8a}
    } else if bossKind == "chaos" {
      say = {at: T + 1.2, text: str.crystalWhole, color: #b8ffe4}
    }
    gil = gil + reward
    wins = wins + 1
    xp = xp + 30
  }
  // a monster that reaches him hurts''')
rep('''              if bossLive && !bGuard {
''', '''              if bossLive && !bGuard {
              if elMul > 1 { stats = set(stats, "weak", get(stats, "weak", 0) + 1) }
''')
rep('''            if bossLive {
              if adv.bHp - arrowDmg * 5''', '''            if bossLive {
              if elMul > 1 { stats = set(stats, "weak", get(stats, "weak", 0) + 1) }
              if adv.bHp - arrowDmg * 5''')
# ---- a guarded arrow comes back, and Aim waits for one that lands
i = s.index('''        if bossLive && pow(tapX - bossCX, 2)'''); j = s.index('} else if mode == "adventure" && x >= hbX', i); b = s[i:j]
def r2(o, n):
    global b
    assert b.count(o) == 1, o
    b = b.replace(o, n)
r2('''              let crit = random() < critP
''', '''              let blocked = bGuard
              let crit = random() < critP
''')
r2('''              if isArcher {
                // an arrow''', '''              if isArcher && blocked {
                // it glances off the guard, to be picked up again
              } else if isArcher {
                // an arrow''')
r2('if bGuard {', 'if blocked {')
s = s[:i] + b + s[j:]
# ---- the skills' taps end where the skills do
rep('x < skX - 12 + 4 * skStep {', 'x < skX - 12 + skN * skStep {')
rep('''  let skStep = hudTall ? 28 : 25
''', '''  let skStep = hudTall ? 28 : 25
  let skN = count(["aim", "volley", "snare", "warden"], k => indexOf(owned, k) >= 0)
''')
# ---- trees: rain adds growth, and none is lost when it stops
rep('clamp((nowS - grove[k]) / 2700 * (rainy ? 1.5 : 1), 0, 1)', 'clamp((nowS - grove[k]) / 2700, 0, 1)')
rep('''      if mpAt > 0 && now > mpAt {''', '''      // rain brings the trees on half as fast again: they were planted that much sooner
      if rainy && dt > 0 && len(grove) == 3 && any(treeG, g => g < 1) { grove = grove.map(g => g - dt / 2) }
      if mpAt > 0 && now > mpAt {''')
# ---- fletch five or none
rep('''        } else if arrows >= quiverCap {''', '''        } else if arrows + 5 > quiverCap {''')
rep('''          let nA = min(5, quiverCap - arrows)
          wood = wood - 1
          arrows = arrows + nA
          stats = set(stats, "fletch", get(stats, "fletch", 0) + nA)
          say = {at: T + 1.5, text: str.fletched(nA), color: #e8c060}''', '''          wood = wood - 1
          arrows = arrows + 5
          stats = set(stats, "fletch", get(stats, "fletch", 0) + 5)
          say = {at: T + 1.5, text: str.fletched(5), color: #e8c060}''')
rep('} else if get(earr, el, 0) >= 20 {', '} else if get(earr, el, 0) > 15 {')
rep('earr = set(earr, el, min(20, get(earr, el, 0) + 5))', 'earr = set(earr, el, get(earr, el, 0) + 5)')
# ---- the fox before the trees it sits under
rep('''&& any(range(3), k => abs(x - treeXs[k]) < 9 * mpx''', '''&& !(x >= catX - 6 && x <= catX + 13 * cs + 6 && y >= catY - 6 && y <= catY + 11 * cs + 6) && any(range(3), k => abs(x - treeXs[k]) < 9 * mpx''')
# ---- the glows, still, in the still Canvas
rep('''          if n > 0 {
            circle(sx4, stoneY, 6 * mpx, fill: radial(sx4, stoneY, 6 * mpx, [alpha(ec, 0.35 + 0.15 * sin(Tq * 2 + k)), alpha(ec, 0)]))
          }
''', '')
rep('''        if wardenReady {
          circle(rugCX, treeBase - 30 * mpx, 22 * mpx, fill: radial(rugCX, treeBase - 30 * mpx, 22 * mpx, [alpha(#fff8a0, 0.3 + 0.15 * sin(Tq * 2)), alpha(#fff8a0, 0)]))
        }
''', '')
rep('''        // ripe trees glint, and the World Tree glows when it's time
''', '''        // ripe trees glint
''')
rep('''          if wardenReady {
            // the World Tree, sprung''', '''          for k in range(4) {
            if get(stones, elIds[k], 0) > 0 {
              circle(stoneXs[k], stoneY, 5.5 * mpx, fill: alpha(elCol[elIds[k]], 0.14))
              circle(stoneXs[k], stoneY, 3.8 * mpx, fill: alpha(elCol[elIds[k]], 0.18))
            }
          }
          if wardenReady {
            circle(rugCX, treeBase - 30 * mpx, 22 * mpx, fill: alpha(#fff8a0, 0.1))
            circle(rugCX, treeBase - 30 * mpx, 17 * mpx, fill: alpha(#fff8a0, 0.14))
            // the World Tree, sprung''')
open(p, 'w').write(s); print("ok")
