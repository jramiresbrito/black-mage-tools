import sys, re
p = sys.argv[1]; s = open(p).read()
def rep(o, n, c=1):
    global s
    assert s.count(o) == c, (s.count(o), o[:140])
    s = s.replace(o, n)
def cut(start, end, n, frm=0):
    """Replace from start up to (not including) end, both found after frm."""
    global s
    i = s.index(start, frm); j = s.index(end, i + len(start)); s = s[:i] + n + s[j:]

# ---- balance, in one place
rep('''  let level = floor(sqrt(xp / 15)) + 1
  let prevXp = pow(level - 1, 2) * 15
  let nextXp = pow(level, 2) * 15
''', '''  // ---- balance: the numbers more than one rule or button reads ------------------
  // level n begins at (n - 1)² of these XP
  let levelXp = 15
  let mpCost = {cure: 8, shield: 10, starfall: 30, aim: 8, volley: 14, snare: 12, rain: 25}
  // fletching: the arrows a piece of wood makes, the most of an element's, and a tree's growing in seconds
  let fletchN = 5
  let elCap = 20
  let treeSecs = 2700
  let level = floor(sqrt(xp / levelXp)) + 1
  let prevXp = pow(level - 1, 2) * levelXp
  let nextXp = pow(level, 2) * levelXp
''')
rep('clamp((nowS - grove[k]) / 2700, 0, 1)', 'clamp((nowS - grove[k]) / treeSecs, 0, 1)')
rep('} else if mpNow < 30 {', '} else if mpNow < mpCost.starfall {')
rep('mp = mpNow - 30\n', 'mp = mpNow - mpCost.starfall\n')
rep('av.sf != true && mpNow >= 30', 'av.sf != true && mpNow >= mpCost.starfall')
rep('} else if mpNow >= 10 {\n            mp = mpNow - 10\n', '} else if mpNow >= mpCost.shield {\n            mp = mpNow - mpCost.shield\n')
rep('av.shield == true || mpNow >= 10 ?', 'av.shield == true || mpNow >= mpCost.shield ?')
rep('} else if mpNow >= 8 {\n            mp = mpNow - 8\n', '} else if mpNow >= mpCost.cure {\n            mp = mpNow - mpCost.cure\n')

# ---- tables: what each class and dungeon is, instead of a test for each
m = re.search(r'  let classDg = [^\n]*\n', s)
s = s[:m.start()] + '  let classDg = dungeons.filter(d => (d.who ?? cls) == cls && (d.needs == null || indexOf(owned, d.needs) >= 0))\n' + s[m.end():]
for i, need in (('eclipse', 'sage'), ('blight', 'warden')):
    a = s.index('  let dungeons = ['); k = s.index('{id: "%s", ' % i, a) + len('{id: "%s", ' % i); s = s[:k] + 'needs: "%s", ' % need + s[k:]
m = re.search(r'  let trophyIds = [^\n]*\n', s)
s = s[:m.start()] + '''  // the classes: the job each begins with, what unlocks it, and its own two trophies
  let classes = [
    {id: "mage", name: str.classMage, job: "black", needs: "black", trophies: ["sage", "eclipse"]},
    {id: "archer", name: str.classArcher, job: "archer", needs: "archer", trophies: ["warden", "blight"]}
  ]
  let classList = classes.filter(c => c.id == "mage" || indexOf(owned, c.needs) >= 0)
  let trophyIds = ["ruins", "caves", "keep", "shrine", "gold", "tower", "rift", "throne"] + classes.find(c => c.id == cls).trophies
''' + s[m.end():]
m = re.search(r'  let classList = \[\{id: "mage"[^\n]*\n', s); s = s[:m.start()] + s[m.end():]
s = s.replace('job: "black", needs: "black", trophies', 'job: "black", trophies')
rep('classes.filter(c => c.id == "mage" || indexOf(owned, c.needs) >= 0)', 'classes.filter(c => c.needs == null || indexOf(owned, c.needs) >= 0)')
m = re.search(r'  let jobName = [^\n]*\n', s)
s = s[:m.start()] + '  let jobName = {black: str.jobBlack, white: str.jobWhite, red: str.jobRed, sage: str.jobSage, archer: str.jobArcher, ranger: str.jobRanger, scout: str.jobScout, warden: str.jobWarden}[job] ?? str.jobBlack\n' + s[m.end():]
rep('''floor(sqrt(get(get(lives, c.id, {}), "xp", 0) / 15)) + 1''', '''floor(sqrt(get(get(lives, c.id, {}), "xp", 0) / levelXp)) + 1''')
# the skills: the buttons and their taps read the same list
rep('''  let skN = count(["aim", "volley", "snare", "warden"], k => indexOf(owned, k) >= 0)
''', '''  let skills = [{id: "aim", needs: "aim", c: #ffe070}, {id: "volley", needs: "volley", c: #d8c8a0}, {id: "snare", needs: "snare", c: #7ae08a}, {id: "rain", needs: "warden", c: RAINC}].filter(k => indexOf(owned, k.needs) >= 0)
''')
m = re.search(r'        let sk = \[\{id: "aim", on:[^\n]*\n', s); line = m.group(0); print(line.strip()[-150:])
rc = re.search(r'\{id: "rain", on: [^,]*, c: (#\w+)\}', line).group(1)
s = s[:m.start()] + s[m.end():]; rep('RAINC', rc)
rep('        for k, i in sk {\n', '        for k, i in skills {\n')
rep('''          let cost = k.id == "aim" ? 8 : k.id == "volley" ? 14 : k.id == "snare" ? 12 : 25
''', '''          let cost = get(mpCost, k.id, 0)
''')
rep('x < skX - 12 + skN * skStep {', 'x < skX - 12 + len(skills) * skStep {')
cut('''          let sk = ["aim", "volley", "snare", "rain"]''', '''          } else if kid == "rain" && adv.rain''', '''          let kid = skills[floor((x - skX + 12) / skStep)].id
          let cost = get(mpCost, kid, 0)
          if kid == "rain" && adv.rain == true {
            say = {at: T, text: str.rainSpent, color: #c4ccf4}
''')
rep('''          } else if kid == "rain" && adv.rain == true {
            say = {at: T, text: str.rainSpent, color: #c4ccf4}
''', '')

# ---- out of hearts: one rule, whatever hurt him
blk = re.compile(r'\n( +)if adv\.hp <= 0 && !adv\.fainted && phoenix > 0 \{\n.*?\n\1\} else if adv\.hp <= 0 && !adv\.fainted \{\n.*?\n\1\}(?=\n)', re.S)
assert len(blk.findall(s)) == 3
s = blk.sub('', s)
# ---- a monster beaten, the boss hit: the blow says so, and one rule pays
rep('''  // the boss has fallen, however it was: the pay, the trophy, the tally
  when mode == "adventure" && (adv.bMax ?? 0) > 0 && adv.bHp <= 0 && adv.bPaid != true {
''', '''  // out of hearts, whatever hurt him: a Phoenix Down, or he faints and drops the trip's Gil
  when adv.on && adv.hp <= 0 && !adv.fainted {
    if phoenix > 0 {
      phoenix = phoenix - 1
      adv = merge(adv, {hp: 2})
      say = {at: T, text: str.phoenixUp, color: #ffb060}
    } else {
      gil = max(0, gil - adv.gil)
      say = {at: T + 3.3, text: str.lostGil(adv.gil), color: #ff8a7a}
      adv = merge(adv, {fainted: true, endAt: T + 2.5})
    }
  }
  // a monster beaten, however it was: the blow marks it slain, and this pays
  when foe.slain == true {
    let gold = foe.kind == "gold"
    foe = merge(foe, {slain: false})
    stats = merge(stats, {kill: get(stats, "kill", 0) + 1, golds: get(stats, "golds", 0) + (gold ? 1 : 0)})
    if gold && isArcher && indexOf(atro, "gold") < 0 { atro = atro + ["gold"] }
    if gold && !isArcher && indexOf(trophies, "gold") < 0 { trophies = trophies + ["gold"] }
    if foe.adv == true { adv = merge(adv, {gil: adv.gil + foe.reward, kills: adv.kills + 1}) }
    gil = gil + foe.reward
    wins = wins + 1
    xp = xp + (gold ? 10 : 3)
  }
  // the boss has fallen, however it was: the pay, the trophy, the tally
  when mode == "adventure" && (adv.bMax ?? 0) > 0 && adv.bHp <= 0 && adv.bPaid != true {
''')
rep('adv = merge(adv, {bPaid: true, bReward', 'adv = merge(adv, {bPaid: true, bDeadAt: adv.bHitAt, bReward')
# Shield
rep('''        stats = set(stats, "kill", get(stats, "kill", 0) + 1)
        adv = merge(adv, {gil: adv.gil + fv.reward, kills: adv.kills + 1})
        gil = gil + fv.reward
        wins = wins + 1
        xp = xp + 3
        foe = merge(foe, {hp: 0, deadAt: T, x: foePX, y: foePY})
''', '''        foe = merge(foe, {hp: 0, slain: true, deadAt: T, x: foePX, y: foePY})
''')
# a tap's Fire or arrow
rep('''            if fv.kind == "gold" && !isArcher && indexOf(trophies, "gold") < 0 { trophies = trophies + ["gold"] }
            if fv.kind == "gold" && isArcher && indexOf(atro, "gold") < 0 { atro = atro + ["gold"] }
            stats = merge(stats, {kill: get(stats, "kill", 0) + 1, golds: get(stats, "golds", 0) + (fv.kind == "gold" ? 1 : 0)})
            if fv.adv { adv = merge(adv, {gil: adv.gil + fv.reward, kills: adv.kills + 1}) }
            gil = gil + fv.reward
            wins = wins + 1
            xp = xp + (fv.kind == "gold" ? 10 : 3)
            foe = merge(foe, {hp: 0, deadAt: T + 0.6, x: foePX, y: foePY})
''', '''            foe = merge(foe, {hp: 0, slain: true, deadAt: T + 0.6, x: foePX, y: foePY})
''')
cut('''              } else if adv.bHp - dmg * (isArcher ? elMul : 1) <= 0 {''', '''              haptic()
            } else {
              say = {at: T, text: isArcher ?''', '''              } else {
                adv = merge(adv, {bHp: max(0, adv.bHp - dmg * (isArcher ? elMul : 1)), bHitAt: T + 0.6})
                if isArcher && elMul > 1 {
                  stats = set(stats, "weak", get(stats, "weak", 0) + 1)
                  say = {at: T + 0.6, text: str.weakHit, color: elCol[shotEl]}
                } else if isArcher && elMul < 1 {
                  say = {at: T + 0.6, text: str.resisted, color: #8a90b8}
                }
              }
''')
# Volley, Verdant Rain, Starfall
SLAY = '''if foeLive && fv.adv == true { foe = merge(foe, {hp: 0, slain: true, deadAt: T + 0.9, x: foePX, y: foePY}) }
'''
i = s.index('say = {at: T, text: str.volleyGo'); cut('            if foeLive && fv.adv == true {', '              haptic()\n            }\n          } else if kid == "rain"', '              ' + SLAY + '''              if bossLive && !bGuard {
                if elMul > 1 { stats = set(stats, "weak", get(stats, "weak", 0) + 1) }
                adv = merge(adv, {bHp: max(0, adv.bHp - arrowDmg * 3 * elMul), bHitAt: T + 0.9})
              }
''', i)
i = s.index('say = {at: T, text: str.rainGo'); cut('            if foeLive && fv.adv == true {', '            haptic()', '            ' + SLAY + '''            if bossLive {
              if elMul > 1 { stats = set(stats, "weak", get(stats, "weak", 0) + 1) }
              adv = merge(adv, {bHp: max(0, adv.bHp - arrowDmg * 5 * max(elMul, 1)), bHitAt: T + 0.9})
            }
''', i)
i = s.index('say = {at: T, text: str.starfall, color'); cut('            if foeLive && fv.adv == true {', '            haptic()', '            ' + SLAY + '''            if bossLive {
              adv = merge(adv, {bHp: max(0, adv.bHp - fireDmg * 3), bHitAt: T + 0.9})
              if adv.bHp <= 0 { stats = set(stats, "starKill", get(stats, "starKill", 0) + 1) }
            }
''', i)

# ---- the grove's work: the trees, the bench, the shrine and Status all ask, one rule does it
rep('''  // which arrows he shoots:''', '''  // the grove's work asked for: the trees to cut, the arrows to fletch ("plain"
  // or an element), the World Tree touched
  state cutTrees = []
  state fletch = ""
  state worldTouch = false
  // which arrows he shoots:''')
rep('''  // a finished brew bottles an Ether, up to three
''', '''  // ---- the grove's work, asked for at the tile or in Status
  when isArcher && nowS > 0 && len(grove) < 3 {
    grove = [nowS, nowS, nowS]
  }
  when len(cutTrees) > 0 {
    let got = 2 * len(cutTrees)
    wood = wood + got
    stats = set(stats, "wood", get(stats, "wood", 0) + len(cutTrees))
    grove = range(3).map(k => indexOf(cutTrees, k) >= 0 ? nowS : grove[k])
    cutTrees = []
    say = {at: T + 1, text: str.woodGot(got), color: #e8c060}
    haptic()
  }
  when fletch != "" {
    let plain = fletch == "plain"
    if !plain && get(stones, fletch, 0) <= 0 {
      say = {at: T, text: str.needStone(elName[fletch]), color: #c4ccf4}
    } else if wood <= 0 {
      say = {at: T, text: str.noWood, color: #c4ccf4}
    } else if (plain ? arrows : get(earr, fletch, 0)) + fletchN > (plain ? quiverCap : elCap) {
      say = {at: T, text: str.quiverFull, color: #c4ccf4}
    } else {
      wood = wood - 1
      stats = set(stats, "fletch", get(stats, "fletch", 0) + fletchN)
      if plain {
        arrows = arrows + fletchN
        say = {at: T + 1.5, text: str.fletched(fletchN), color: #e8c060}
      } else {
        stones = set(stones, fletch, get(stones, fletch, 0) - 1)
        earr = set(earr, fletch, get(earr, fletch, 0) + fletchN)
        castAt = T
        say = {at: T, text: str.elFletched(elName[fletch]), color: elCol[fletch]}
      }
      haptic()
    }
    fletch = ""
  }
  // the World Tree: he becomes its Warden
  when worldTouch {
    worldTouch = false
    if wardenReady {
      owned = owned + ["warden"]
      job = "warden"
      if indexOf(atro, "warden") < 0 { atro = atro + ["warden"] }
      castAt = T
      say = {at: T, text: str.wardenWon, color: #b8ffcf}
      haptic()
    }
  }
  // a finished brew bottles an Ether, up to three
''')
tap = s.index('  Canvas {\n    // The window and the crystal open the screen')
cut('''        // the World Tree: he becomes its Warden
        owned =''', '''      } else if roomy && isArcher''', '''        // the World Tree
        worldTouch = true
''', tap)
cut('''        if len(grove) < 3 {
          grove =''', '''        } else {
          say = {at: T, text: str.treeGrowing''', '''        if treeG[tk] >= 1 {
          cutTrees = [tk]
''', tap)
cut('''        if wood <= 0 {
          say''', '''      } else if roomy && isArcher''', '''        fletch = "plain"
''', tap)
cut('''        let el = elIds[range(4).filter(k => abs(x - stoneXs[k])''', '''      } else if roomy &&''', '''        fletch = elIds[range(4).filter(k => abs(x - stoneXs[k]) < 4 * mpx)[0]]
''', tap)
st = s.index("        // the grove's work from here too")
cut('''                let grownN =''', '''              }
            }
          }
          Row {''', '''                cutTrees = range(3).filter(k => treeG[k] >= 1)
''', st)
rep('''              color: wood > 0 && arrows + 5 <= quiverCap ? #ffe070 : #8ab08a
              onTap: {
                if wood > 0 && arrows + 5 <= quiverCap {
                  wood = wood - 1
                  arrows = arrows + 5
                  stats = set(stats, "fletch", get(stats, "fletch", 0) + 5)
                  haptic()
                }
              }
''', '''              color: wood > 0 && arrows + fletchN <= quiverCap ? #ffe070 : #8ab08a
              onTap: fletch = "plain"
''')
cut('''                  color: wood > 0 && get(earr, el, 0) <= 15''', '''                }
              }
            }
          }
          if wardenReady {''', '''                  color: wood > 0 && get(earr, el, 0) + fletchN <= elCap ? #ffe070 : #8ab08a
                  onTap: fletch = el
''', st)
cut('''                if wardenReady {
                  owned''', '''              }
            }
          }
        }
      }
      if tab == "status" && isArcher && indexOf(atro''', '''                worldTouch = true
                close()
''', st)
rep('''  // a monster that reaches him hurts and knocks him back; out of hearts, he faints
''', '''  // a monster that reaches him hurts and knocks him back
''')
# a comment that drifted from its line, and the rule's state comment
rep('''  // the golem's guard: up between its swells, two seconds in five
  // Snare pins''', '''  // Snare pins''')
rep('''  let bGuard = bossLive''', '''  // the golem's guard: up between its swells, two seconds in five
  let bGuard = bossLive''')
rep("""  // "mage" or "archer"; the mage's level, job and robe are kept at the rebirth
""", """  // the class he is now: an id in classes
""")
rep('''      woodGot: "+2 wood"''', '''      woodGot: n => "+${n} wood"''')
open(p, 'w').write(s); print('ok', len(s.split('\n')))
