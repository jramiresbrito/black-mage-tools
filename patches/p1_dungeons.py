import sys
p = sys.argv[1]
s = open(p).read()

def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        raise SystemExit(f"anchor count {c} != {n}: {old[:80]!r}")
    s = s.replace(old, new)

# ---- strings ---------------------------------------------------------------
rep('''      bossTide: "Tide Bomb"
''', '''      bossTide: "Tide Bomb"
      dunTower: "Clockwork Spire"
      dunRift: "Void Rift"
      dunThrone: "Crystal Throne"
      bossGolem: "Iron Golem"
      bossWyrm: "Void Wyrm"
      bossChaos: "Chaos"
      guarded: "Guarded!"
      chaosWakes: "Chaos awakens!"
      crystalWhole: "The crystal is whole!"
      cured: "Cure! +1 ♥"
      itemFiraga: "Firaga tome: 4 damage, 10 MP"
      itemCure: "Cure: tap a heart out there, 8 MP"
      itemMythril: "Mythril staff: +20 max MP"
      itemRibbon: "Ribbon: +1 heart out there"
''')
rep('''      trophyCount: n => "${n}/5"''', '''      trophyCount: (n, m) => "${n}/${m}"''')

# ---- boss art ----------------------------------------------------------------
rep('''  let flames = [''', '''  // The bosses past the Shrine: a stone golem, a serpent of the void, and Chaos.
  let golemArt = [
    "......kkkkkkkk......",
    ".....kSSSSSSSsk.....",
    "....kSSsssssssdk....",
    "....kSkkSSSskksk....",
    "....kSkeekSkeekk....",
    "....kSSSSSSSssdk....",
    "..kkkSSrrrrrrsdkkk..",
    ".kSSSkSSSSSSssdkSsk.",
    "kSSSSkSsSrrSssdkSssk",
    "kSSsskSsSrrSsddksssk",
    "kSssdkSSSSSSsddkssdk",
    ".kkkkkSSSSSSsddkkkk.",
    "..kSSkSSssssssdkSsk.",
    "..kSsdkSSsssddk.ksk.",
    "....kSSskkkSssk.....",
    "....kSsdk.kSsdk.....",
    "...kSSsdk.kSSsdk....",
    "...kkkkkk.kkkkkk...."
  ]
  let wyrmArt = [
    "....kk..........kk......",
    "...kPk..........kPk.....",
    "...kPPk........kPPk.....",
    "....kPPkkkkkkkkPPk......",
    "....kPPPPPPPPPPPPk......",
    "...kPPPPPPPPPPPPPPk.....",
    "..kPPeePPPPPPPPeePPk....",
    "..kPPeePPPPPPPPeePPk....",
    "..kPPPPPPPPPPPPPPPPk....",
    "..kpPPPPPPPPPPPPPPpk....",
    "...kpPwkwkwkwkwkPpk.....",
    "....kpPPPPPPPPPPpk......",
    ".....kpllllllllpk.......",
    "......kpllllllpk..kkk...",
    ".......kpllllpk..kPPPk..",
    "........kpPPPpkkkPPpPk..",
    ".........kpPPPPPPPpkPk..",
    "..........kkpPPPppk.kk..",
    "............kkkkkk......"
  ]
  let chaosArt = [
    "kk....................kk",
    "kHk..................kHk",
    ".kHk.....kkkkkk.....kHk.",
    ".kHHk...kCCCCCCk...kHHk.",
    "..kHHkkkCCCCCCCCkkkHHk..",
    "...kkCCCCCCCCCCCCCCkk...",
    "..kWWkCCeeCCCCeeCCkWWk..",
    ".kWWWkCCeeCCCCeeCCkWWWk.",
    "kWWWWkCCCCCCCCCCCCkWWWWk",
    "kWWWkcCCkwkwwkwkCCckWWWk",
    "kWWk.kcCCkkkkkkCCck.kWWk",
    "kWk..kcCCCCCCCCCCck..kWk",
    "kk...kccCCCCCCCCcck...kk",
    ".....kccCCrrrrCCcck.....",
    "....kcccCrrRRrrCccck....",
    "....kcccCrRRRRrCccck....",
    "....kcccCrrRRrrCccck....",
    ".....kccCCrrrrCCcck.....",
    ".....kcccCCCCCCccck.....",
    "......kccckkkkccck......",
    "......kcck....kcck......",
    ".....kccck....kccck.....",
    ".....kkkkk....kkkkk....."
  ]
  let flames = [''')

# ---- gear: hearts, MP, Fire --------------------------------------------------
rep('''  let advMaxHp = 3 + floor(level / 3) + (indexOf(owned, "cape") >= 0 ? 1 : 0)''',
    '''  let advMaxHp = 3 + floor(level / 3) + (indexOf(owned, "cape") >= 0 ? 1 : 0) + (indexOf(owned, "ribbon") >= 0 ? 1 : 0)''')
rep('''  let maxMp = 10 + level * 5 + (indexOf(owned, "staff") >= 0 ? 10 : 0)
  let hasFira = indexOf(owned, "fira") >= 0
  let fireCost = hasFira ? 6 : 4
  let fireDmg = hasFira ? 2 : 1''', '''  let maxMp = 10 + level * 5 + (indexOf(owned, "staff") >= 0 ? 10 : 0) + (indexOf(owned, "mythril") >= 0 ? 20 : 0)
  let hasFira = indexOf(owned, "fira") >= 0
  let hasFiraga = indexOf(owned, "firaga") >= 0
  let hasCure = indexOf(owned, "cure") >= 0
  let fireCost = hasFiraga ? 10 : hasFira ? 6 : 4
  let fireDmg = hasFiraga ? 4 : hasFira ? 2 : 1''')

# ---- the dungeons ------------------------------------------------------------
rep('''  // Four dungeons, opening up as he levels; trips take turns among the
  // open ones. Later ones are faster, tougher and pay better.
  let dungeons = [
    {id: "ruins", name: str.dunRuins, boss: str.bossIce, lv: 1, f1: #3e4a36, f2: #4e5a42, w: #3a4434, b1: #e8fbff, b2: #5aaae8, b3: #1a4a8a, fl: [#7ad8ff, #c8f4ff, #3a8ad8], sh: #e8fbff},
    {id: "caves", name: str.dunCaves, boss: str.bossStorm, lv: 1, f1: #3a3848, f2: #4a4658, w: #3a3048, b1: #fff0a0, b2: #e89a30, b3: #7a3a0a, fl: [#ff9a2a, #ffd860, #c83c10], sh: #fff4a0},
    {id: "keep", name: str.dunKeep, boss: str.bossMagma, lv: 6, f1: #3a2420, f2: #4a2e26, w: #2e1a18, b1: #ffe0a0, b2: #ff5a1a, b3: #6a0a04, fl: [#ff6a1a, #ffc040, #a01a04], sh: #ffb060},
    {id: "shrine", name: str.dunShrine, boss: str.bossTide, lv: 9, f1: #22404a, f2: #2a4e58, w: #1e3440, b1: #e0fff6, b2: #3ac8b0, b3: #0a4a50, fl: [#5af0d0, #c8fff0, #1a8a90], sh: #c8fff0}
  ]
  let openDg = dungeons.filter(d => (D.lv ?? level) >= d.lv)
  let dg = openDg[av.trip % len(openDg)]''', '''  // Seven dungeons, opening up as he levels; trips take turns among the
  // open ones unless the map in the Quest tab names one. Later ones are
  // faster, tougher and pay better. kind is the boss: four bombs, then a
  // golem that guards, a wyrm that blinks about and Chaos, which wakes at
  // half its HP. hp scales its HP, wind is how long its swell lasts.
  let dungeons = [
    {id: "ruins", name: str.dunRuins, boss: str.bossIce, kind: "bomb", hp: 1, wind: 0.9, lv: 1, f1: #3e4a36, f2: #4e5a42, w: #3a4434, b1: #e8fbff, b2: #5aaae8, b3: #1a4a8a, fl: [#7ad8ff, #c8f4ff, #3a8ad8], sh: #e8fbff},
    {id: "caves", name: str.dunCaves, boss: str.bossStorm, kind: "bomb", hp: 1.15, wind: 0.9, lv: 1, f1: #3a3848, f2: #4a4658, w: #3a3048, b1: #fff0a0, b2: #e89a30, b3: #7a3a0a, fl: [#ff9a2a, #ffd860, #c83c10], sh: #fff4a0},
    {id: "keep", name: str.dunKeep, boss: str.bossMagma, kind: "bomb", hp: 1.3, wind: 0.9, lv: 6, f1: #3a2420, f2: #4a2e26, w: #2e1a18, b1: #ffe0a0, b2: #ff5a1a, b3: #6a0a04, fl: [#ff6a1a, #ffc040, #a01a04], sh: #ffb060},
    {id: "shrine", name: str.dunShrine, boss: str.bossTide, kind: "bomb", hp: 1.4, wind: 0.7, lv: 9, f1: #22404a, f2: #2a4e58, w: #1e3440, b1: #e0fff6, b2: #3ac8b0, b3: #0a4a50, fl: [#5af0d0, #c8fff0, #1a8a90], sh: #c8fff0},
    {id: "tower", name: str.dunTower, boss: str.bossGolem, kind: "golem", hp: 1.8, wind: 1.0, lv: 12, f1: #3a3a42, f2: #4a4a54, w: #2c2c36, b1: #e8ecf4, b2: #8a94a8, b3: #3a4050, fl: [#8ae0ff, #e0f8ff, #3a8ad8], sh: #d0d8e8},
    {id: "rift", name: str.dunRift, boss: str.bossWyrm, kind: "wyrm", hp: 2.1, wind: 0.75, lv: 15, f1: #241a36, f2: #2e2244, w: #1a1028, b1: #f0d8ff, b2: #9a4ae8, b3: #3a0a6a, fl: [#c86aff, #f0d0ff, #6a1ab8], sh: #e8c0ff},
    {id: "throne", name: str.dunThrone, boss: str.bossChaos, kind: "chaos", hp: 2.4, wind: 0.8, lv: 18, f1: #2a2836, f2: #363448, w: #1a1826, b1: #fff0d0, b2: #e84a6a, b3: #4a0a2a, fl: [#ff4a6a, #ffd0a0, #8a0a2a], sh: #ffe0f0}
  ]
  let openDg = dungeons.filter(d => (D.lv ?? level) >= d.lv)
  // the trip's dungeon, named when it began; else the next in turn
  let dgNamed = dungeons.filter(d => d.id == (av.dg ?? "") && (D.lv ?? level) >= d.lv)
  let dg = len(dgNamed) > 0 ? dgNamed[0] : openDg[av.trip % len(openDg)]
  let trophyIds = ["ruins", "caves", "keep", "shrine", "gold", "tower", "rift", "throne"]''')

rep('''  // The boss in its chamber: a bomb that swells up, then throws a shard at
  // where he stands. Walk out of the way, or Fire while it swells to stop it.
  let bossName = dg.boss
  let bossHpMax = floor((8 + level) * (dg.id == "shrine" ? 1.4 : 1 + 0.15 * tier))
  let bossWind = dg.id == "shrine" ? 0.7 : 0.9
  let bossR = 15 * mpx
  let bossLive = advPhase == "adventure" && (av.bMax ?? 0) > 0 && av.bHp > 0 && !av.fainted
  let bossShown = advPhase == "adventure" && (av.bMax ?? 0) > 0 && (av.bHp > 0 || T < av.bDeadAt + 0.7)
  let bIn = clamp((T - (av.bAt ?? -100)) / 1.5, 0, 1)
  let bossCX = worldW - W * 0.28
  let bossFloor = topW + floorH * 0.55
  let bossCY = lerp(-bossR * 2, bossFloor - bossR - 14 * mpx, bIn * bIn * (3 - 2 * bIn)) + sin(T * 2) * 4
  let bWind = bossLive && T >= av.bNext && T < av.bNext + bossWind''', '''  // The boss in its chamber: a bomb that swells up, then throws a shard at
  // where he stands. Walk out of the way, or Fire while it swells to stop it.
  // The golem guards between swells (Fire does nothing then) and slams a
  // wide ring where he stands and where he's headed; the wyrm blinks to a
  // new spot after each throw and throws three; Chaos wakes at half its HP,
  // then swells faster, blinks and throws three.
  let bossName = dg.boss
  let bossKind = dg.kind ?? "bomb"
  let bossHpMax = floor((8 + level) * (dg.hp ?? 1))
  let bossR = 15 * mpx
  let bossLive = advPhase == "adventure" && (av.bMax ?? 0) > 0 && av.bHp > 0 && !av.fainted
  let bossShown = advPhase == "adventure" && (av.bMax ?? 0) > 0 && (av.bHp > 0 || T < av.bDeadAt + 0.7)
  let chaosWoke = bossKind == "chaos" && (av.bMax ?? 0) > 0 && av.bHp * 2 <= av.bMax
  let bossWind = chaosWoke ? 0.55 : dg.wind ?? 0.9
  let bIn = clamp((T - (av.bAt ?? -100)) / 1.5, 0, 1)
  let bossBlinks = bossKind == "wyrm" || chaosWoke
  let bPos = bossBlinks ? (av.bPos ?? 0) % 3 : 0
  let bossCX = worldW - W * 0.28 + [0, -W * 0.2, W * 0.1][bPos]
  let bossFloor = topW + floorH * 0.55
  let bossCY = lerp(-bossR * 2, bossFloor - bossR - 14 * mpx, bIn * bIn * (3 - 2 * bIn)) + [0, -floorH * 0.12, floorH * 0.1][bPos] + sin(T * 2) * 4
  let bWind = bossLive && T >= av.bNext && T < av.bNext + bossWind
  // the golem's guard: up between its swells, two seconds in five
  let bGuard = bossLive && bossKind == "golem" && !bWind && (T - (av.bAt ?? 0)) % 5 < 2.2''')

# ---- the boss throws ----------------------------------------------------------
rep('''  // the boss's swell is done: it throws a shard at where he stands
  when bossLive && T >= adv.bNext + bossWind {
    adv = merge(adv, {sAt: T, sx: bossCX, sy: bossCY, sTX: advPX + sprW / 2, sTY: advPY + sprH * 0.6, s2X: dg.id == "keep" ? (av.mtx ?? 0) + sprW / 2 + (random() - 0.5) * 30 * mpx : -999, s2Y: (av.mty ?? 0) + sprH * 0.6, sRes: false, bNext: adv.bNext + 3.5 + random() * 1.5})
  }''', '''  // the boss's swell is done: it throws a shard at where he stands, and
  // the later ones at where he's headed, or to either side of him
  when bossLive && T >= adv.bNext + bossWind {
    let pX = advPX + sprW / 2
    let pY = advPY + sprH * 0.6
    let gX = (av.mtx ?? 0) + sprW / 2
    let gY = (av.mty ?? 0) + sprH * 0.6
    let side = (random() < 0.5 ? -1 : 1) * 34 * mpx
    let two = dg.id == "keep" || bossKind == "golem" || bossKind == "chaos"
    let three = bossKind == "wyrm" || chaosWoke
    adv = merge(adv, {sAt: T, sx: bossCX, sy: bossCY, sTX: pX, sTY: pY, s2X: bossKind == "wyrm" ? pX - 34 * mpx : two ? gX + (random() - 0.5) * (bossKind == "golem" ? 12 : 30) * mpx : -999, s2Y: bossKind == "wyrm" ? pY + (random() - 0.5) * 8 * mpx : gY, s3X: bossKind == "wyrm" ? pX + 34 * mpx : three ? pX + side : -999, s3Y: pY + (random() - 0.5) * 8 * mpx, sR: (bossKind == "golem" ? 25 : 18) * mpx, sLand: bossKind == "golem" ? 0.9 : 0.55, sRes: false, bNext: adv.bNext + (chaosWoke ? 2.4 + random() : 3.5 + random() * 1.5), bPos: bossBlinks ? ((av.bPos ?? 0) + 1 + floor(random() * 2)) % 3 : 0})
  }
  when chaosWoke && bossLive {
    say = {at: T, text: str.chaosWakes, color: #ff8aa8}
    haptic()
  }''')
rep('''  let shardLand = mode == "adventure" && av.sRes == false && T >= (av.sAt ?? -100) + 0.55''',
    '''  let shardLand = mode == "adventure" && av.sRes == false && T >= (av.sAt ?? -100) + (av.sLand ?? 0.55)''')
rep('''    let hitHim = sqrt(pow(advPX + sprW / 2 - adv.sTX, 2) + pow(advPY + sprH * 0.6 - adv.sTY, 2)) < 18 * mpx || sqrt(pow(advPX + sprW / 2 - (adv.s2X ?? -999), 2) + pow(advPY + sprH * 0.6 - (adv.s2Y ?? 0), 2)) < 18 * mpx''',
    '''    let sR = adv.sR ?? 18 * mpx
    let hitHim = any([[adv.sTX, adv.sTY], [adv.s2X ?? -999, adv.s2Y ?? 0], [adv.s3X ?? -999, adv.s3Y ?? 0]], q => sqrt(pow(advPX + sprW / 2 - q[0], 2) + pow(advPY + sprH * 0.6 - q[1], 2)) < sR)''')

# ---- Fire at the boss: the guard, and a trophy for each boss -------------------
rep('''              mp = mpNow - fireCost
              shot = {at: T, tx: bossCX, ty: bossCY, crit: crit}
              if T >= adv.bNext && T < adv.bNext + bossWind {
                adv = merge(adv, {bNext: T + 3})
                say = {at: T + 0.7, text: str.interrupted, color: #8ae0ff}
              }
              if adv.bHp - dmg <= 0 {''', '''              mp = mpNow - fireCost
              shot = {at: T, tx: bossCX, ty: bossCY, crit: crit}
              if T >= adv.bNext && T < adv.bNext + bossWind {
                adv = merge(adv, {bNext: T + 3})
                say = {at: T + 0.7, text: str.interrupted, color: #8ae0ff}
              }
              if bGuard {
                adv = merge(adv, {gAt: T + 0.6})
                say = {at: T + 0.7, text: str.guarded, color: #c4ccf4}
              } else if adv.bHp - dmg <= 0 {''')

# ---- the shop ------------------------------------------------------------------
rep('''    {id: "fira", kind: "spell", name: str.itemFira, price: 750}
  ]''', '''    {id: "fira", kind: "spell", name: str.itemFira, price: 750},
    {id: "cure", kind: "spell", name: str.itemCure, price: 900},
    {id: "ribbon", kind: "gear", name: str.itemRibbon, price: 1200},
    {id: "mythril", kind: "gear", name: str.itemMythril, price: 1500},
    {id: "firaga", kind: "spell", name: str.itemFiraga, price: 1800}
  ]''')

# ---- Cure: tap a heart out there ------------------------------------------------
rep('''        } else if mode == "adventure" && x >= fx && x <= fx + 46 && y >= 22 && y <= 42 && ethers > 0 {''',
    '''        } else if mode == "adventure" && hasCure && !adv.fainted && x >= fx && x <= fx + 6 + av.maxHp * 12 && y >= 2 && y <= 20 {
          // Cure: a heart back for 8 MP
          if adv.hp >= adv.maxHp {
            say = {at: T, text: str.heart, color: #ffd0dc}
          } else if mpNow >= 8 {
            mp = mpNow - 8
            adv = merge(adv, {hp: adv.hp + 1})
            say = {at: T, text: str.cured, color: #a4f0c4}
            haptic()
          } else {
            say = {at: T, text: str.needMp, color: #ff8a7a}
          }
        } else if mode == "adventure" && x >= fx && x <= fx + 46 && y >= 22 && y <= 42 && ethers > 0 {''')

# ---- trophies on the Status page --------------------------------------------------
rep('''[str.recTrophies, str.trophyCount(len(trophies))]''', '''[str.recTrophies, str.trophyCount(len(trophies), len(trophyIds))]''')

open(p, 'w').write(s)
print("ok")
