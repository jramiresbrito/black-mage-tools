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
rep('''      tabConfig: "Config"
''', '''      tabConfig: "Config"
      tabQuest: "Quest"
      tabQuestNew: "Quest•"
      dailyTitle: "today's quests"
      dailyHint: "Three a day, new each morning. Finish one and claim it here."
      deedsTitle: "deeds"
      mapTitle: "the map"
      mapHint: "Pick where the door leads, or let him take turns."
      mapAuto: "take turns"
      mapLocked: lv => "opens at LV ${lv}"
      mapBeaten: "★"
      claim: "claim"
      claimed: "done ✓"
      progress: (a, b) => "${a}/${b}"
      rewardLine: (g, x) => "${g} G · ${x} XP"
      claimedMsg: "Quest complete!"
      dqKill: n => "Defeat ${n} monsters"
      dqBoss: "Defeat a boss"
      dqTrip: n => "Go on ${n} adventures"
      dqChest: n => "Open ${n} side chests"
      dqBrew: n => "Brew ${n} Ethers"
      dqFish: n => "Land ${n} fish"
      dqTend: "Water or pick the herbs"
      dqPet: n => "Pet the cat ${n} times"
      dqEvent: n => "Finish ${n} calendar events"
      dqStudy: n => "Study at the bookshelf ${n} times"
      dqTrain: n => "Hit the training dummy ${n} times"
      dqStars: "Watch the stars from the roof"
      dHunt: "Monster hunter"
      dHuntD: n => "Win ${n} battles"
      dBoss: "Boss slayer"
      dBossD: n => "Defeat ${n} bosses"
      dFlaw: "Untouched"
      dFlawD: "Defeat a boss without losing a heart"
      dGold: "Gold digger"
      dGoldD: n => "Beat ${n} gold slimes"
      dFish: "Angler"
      dFishD: n => "Land ${n} fish"
      dBrew: "Alchemist"
      dBrewD: n => "Brew ${n} Ethers"
      dHerb: "Green thumb"
      dHerbD: n => "Pick the herb bed ${n} times"
      dCat: "Cat person"
      dCatD: n => "Pet the cat ${n} times"
      dStar: "Stargazer"
      dStarD: n => "Watch the stars ${n} nights"
      dDaily: "Daily grind"
      dDailyD: n => "Finish ${n} daily quests"
      dRich: "Dragon's hoard"
      dRichD: n => "Hold ${n} G at once"
      dTrophy: "Trophy hunter"
      dTrophyD: "Fill the trophy cabinet"
      dChaos: "Crystal keeper"
      dChaosD: "Defeat Chaos"
''')

# ---- state: counters, deeds claimed, today's quests, the map's pick -----------
rep('''  state blessed = false persist
''', '''  state blessed = false persist
  // What he's done, for the deeds: kills, bosses, fish, brews and the rest
  state stats = {} persist
  // the deeds already claimed
  state deeds = [] persist
  // today's quests: the day, the counters as they stood when it began, and
  // which of its three are claimed
  state daily = {d: "", base: {}, c: []} persist
  // the map: a dungeon the door leads to, or "" to take turns
  state dgPick = "" persist
''')

# ---- the quests' helpers, worked out after level is known -----------------------
rep('''  let hasMoogle = indexOf(owned, "moogle") >= 0
''', '''  let hasMoogle = indexOf(owned, "moogle") >= 0
  // ---- quests and deeds ------------------------------------------------------
  // A quest's progress is how far its counter has come since the day began:
  // daily.base is stats as they stood then.
  let dayKey = today ?? ""
  let dqPool = [
    {k: "kill", n: 12, t: str.dqKill(12), g: 40, x: 15},
    {k: "boss", n: 1, t: str.dqBoss, g: 80, x: 30},
    {k: "trip", n: 2, t: str.dqTrip(2), g: 50, x: 20},
    {k: "chest", n: 2, t: str.dqChest(2), g: 40, x: 15},
    {k: "brew", n: 2, t: str.dqBrew(2), g: 30, x: 15},
    {k: "fish", n: 3, t: str.dqFish(3), g: 30, x: 15},
    {k: "tend", n: 1, t: str.dqTend, g: 20, x: 10},
    {k: "pet", n: 3, t: str.dqPet(3), g: 15, x: 10},
    {k: "event", n: 2, t: str.dqEvent(2), g: 40, x: 15},
    {k: "study", n: 2, t: str.dqStudy(2), g: 20, x: 10},
    {k: "train", n: 10, t: str.dqTrain(10), g: 25, x: 10},
    {k: "stars", n: 1, t: str.dqStars, g: 35, x: 15}
  ]
  // three a day, the same all day: the pool shuffled by the date
  let dayN = dayKey == "" ? 0 : floor(parseTime(dayKey) / 86400)
  let dqOpen = dqPool.filter(q => q.k != "event" || calOn)
  let dailies = range(len(dqOpen)).sortBy(i => hash(dayN, i + 300)).take(3).map(i => merge(dqOpen[i], {g: floor(dqOpen[i].g * (1 + level * 0.1))}))
  let dqOn = daily.d == dayKey
  let dqClaimed = daily.d == dayKey ? daily.c : []
  let dqHave = dailies.map(q => dqOn ? get(stats, q.k, 0) - get(daily.base ?? {}, q.k, 0) : 0)
  let dqReady = count(range(len(dailies)), i => dqHave[i] >= dailies[i].n && indexOf(dqClaimed, i) < 0)
  let deedList = [
    {id: "hunt", t: str.dHunt, d: str.dHuntD(250), v: wins, n: 250, g: 150, x: 50},
    {id: "hunt2", t: str.dHunt, d: str.dHuntD(1000), v: wins, n: 1000, g: 600, x: 150},
    {id: "boss", t: str.dBoss, d: str.dBossD(10), v: get(stats, "boss", 0), n: 10, g: 300, x: 80},
    {id: "boss2", t: str.dBoss, d: str.dBossD(50), v: get(stats, "boss", 0), n: 50, g: 1000, x: 250},
    {id: "flaw", t: str.dFlaw, d: str.dFlawD, v: get(stats, "flawless", 0), n: 1, g: 250, x: 60},
    {id: "gold", t: str.dGold, d: str.dGoldD(5), v: get(stats, "golds", 0), n: 5, g: 300, x: 60},
    {id: "fish", t: str.dFish, d: str.dFishD(25), v: get(stats, "fish", 0), n: 25, g: 200, x: 60},
    {id: "brew", t: str.dBrew, d: str.dBrewD(30), v: get(stats, "brew", 0), n: 30, g: 200, x: 60},
    {id: "herb", t: str.dHerb, d: str.dHerbD(10), v: get(stats, "picks", 0), n: 10, g: 150, x: 40},
    {id: "cat", t: str.dCat, d: str.dCatD(50), v: get(stats, "pet", 0), n: 50, g: 100, x: 30},
    {id: "star", t: str.dStar, d: str.dStarD(7), v: get(stats, "stars", 0), n: 7, g: 250, x: 60},
    {id: "daily", t: str.dDaily, d: str.dDailyD(20), v: get(stats, "daily", 0), n: 20, g: 500, x: 120},
    {id: "rich", t: str.dRich, d: str.dRichD(5000), v: gil, n: 5000, g: 0, x: 200},
    {id: "trophy", t: str.dTrophy, d: str.dTrophyD, v: len(trophies), n: 8, g: 1000, x: 200},
    {id: "chaos", t: str.dChaos, d: str.dChaosD, v: get(stats, "chaos", 0), n: 1, g: 2000, x: 400}
  ]
  let deedsReady = count(deedList, dd => dd.v >= dd.n && indexOf(deeds, dd.id) < 0)
''')

# ---- counting what he does ----------------------------------------------------------
# a monster beaten (the lair or the corridor), a gold slime
rep('''            if fv.kind == "gold" && indexOf(trophies, "gold") < 0 { trophies = trophies + ["gold"] }
            if fv.adv { adv = merge(adv, {gil: adv.gil + fv.reward, kills: adv.kills + 1}) }''',
    '''            if fv.kind == "gold" && indexOf(trophies, "gold") < 0 { trophies = trophies + ["gold"] }
            stats = merge(stats, {kill: get(stats, "kill", 0) + 1, golds: get(stats, "golds", 0) + (fv.kind == "gold" ? 1 : 0)})
            if fv.adv { adv = merge(adv, {gil: adv.gil + fv.reward, kills: adv.kills + 1}) }''')
# a boss beaten: the count, a flawless fight, Chaos
rep('''                if indexOf(trophies, dg.id) < 0 { trophies = trophies + [dg.id] }
                adv = merge(adv, {bHp: 0, bDeadAt: T + 0.6, bReward: reward, gil: adv.gil + reward, kills: adv.kills + 1})''',
    '''                if indexOf(trophies, dg.id) < 0 { trophies = trophies + [dg.id] }
                let flawless = adv.hurtAt < adv.at
                stats = merge(stats, {boss: get(stats, "boss", 0) + 1, flawless: get(stats, "flawless", 0) + (flawless ? 1 : 0), chaos: get(stats, "chaos", 0) + (bossKind == "chaos" ? 1 : 0)})
                if bossKind == "chaos" {
                  say = {at: T + 1.2, text: str.crystalWhole, color: #b8ffe4}
                }
                adv = merge(adv, {bHp: 0, bDeadAt: T + 0.6, bReward: reward, gil: adv.gil + reward, kills: adv.kills + 1})''')
# a side chest
rep('''    adv = merge(adv, {side: true, sideAt: T, sideLoot: sideLoot, gil: adv.gil + sideLoot})''',
    '''    adv = merge(adv, {side: true, sideAt: T, sideLoot: sideLoot, gil: adv.gil + sideLoot})
    stats = set(stats, "chest", get(stats, "chest", 0) + 1)''')
# a trip, to the dungeon the map names
rep('''          trips = trips + 1
          let bless = blessed ? 1 : 0''', '''          trips = trips + 1
          stats = set(stats, "trip", get(stats, "trip", 0) + 1)
          let bless = blessed ? 1 : 0''')
rep('''next: T + wd + 3, trip: trips, bHp: 0,''', '''next: T + wd + 3, trip: trips, dg: any(openDg, d => d.id == dgPick) ? dgPick : "", bHp: 0,''')
# a brew
rep('''      if ethers < 3 && herbs > 0 {
        ethers = ethers + 1
        herbs = herbs - 1
      } else if herbs <= 0 {''', '''      if ethers < 3 && herbs > 0 {
        ethers = ethers + 1
        herbs = herbs - 1
        stats = set(stats, "brew", get(stats, "brew", 0) + 1)
      } else if herbs <= 0 {''')
# the herb bed
rep('''        if ripe {
          herbs = herbs + 3
          garden = merge(garden, {grown: 0})''', '''        stats = merge(stats, {tend: get(stats, "tend", 0) + 1, picks: get(stats, "picks", 0) + (ripe ? 1 : 0)})
        if ripe {
          herbs = herbs + 3
          garden = merge(garden, {grown: 0})''')
# the cat
rep('''        catPetAt = T
        haptic()''', '''        catPetAt = T
        stats = set(stats, "pet", get(stats, "pet", 0) + 1)
        haptic()''')
# calendar events that end
rep('''        xp = xp + len(fin) * 25
        gil = gil + len(fin) * 15''', '''        xp = xp + len(fin) * 25
        gil = gil + len(fin) * 15
        stats = set(stats, "event", get(stats, "event", 0) + len(fin))''')

# a new day: today's quests start from the counters as they are
rep('''    if now != null && lastDay != today {''', '''    if now != null && daily.d != today {
      daily = {d: today, base: stats, c: []}
    }
    if now != null && lastDay != today {''')

# ---- the cabinet: eight trophies on two shelves -------------------------------------
rep('''          rect(tcX0 + 2, tY + 2, tw, 5 * mpx, fill: alpha(#000000, 0.45))
          rect(tcX0, tY, tw, 5 * mpx, radius: 1, fill: #4a2c18)
          rect(tcX0, tY, tw, 1.2 * mpx, fill: #7a5030)
          for k in range(5) {
            let id = ["ruins", "caves", "keep", "shrine", "gold"][k]
            let cx2 = tcX0 + tw * (k + 0.5) / 5
            let by2 = tY''', '''          // the first five on the lower shelf, the three past the Shrine above
          let tY2 = tY - 11 * mpx
          for sy2 in [tY, tY2] {
            rect(tcX0 + 2, sy2 + 2, tw, 5 * mpx, fill: alpha(#000000, 0.45))
            rect(tcX0, sy2, tw, 5 * mpx, radius: 1, fill: #4a2c18)
            rect(tcX0, sy2, tw, 1.2 * mpx, fill: #7a5030)
          }
          for k in range(8) {
            let id = trophyIds[k]
            let cx2 = k < 5 ? tcX0 + tw * (k + 0.5) / 5 : tcX0 + tw * (k - 5 + 0.5) / 3
            let by2 = k < 5 ? tY : tY2''')
rep('''            } else if id == "shrine" {
              path([[cx2 - 3.5 * mpx, by2], [cx2, by2 - 5 * mpx], [cx2 + 3.5 * mpx, by2]], closed: true, fill: #f0a0b0)
              circle(cx2, by2 - 2 * mpx, 1.6 * mpx, fill: #e8fff8)
            } else {''', '''            } else if id == "shrine" {
              path([[cx2 - 3.5 * mpx, by2], [cx2, by2 - 5 * mpx], [cx2 + 3.5 * mpx, by2]], closed: true, fill: #f0a0b0)
              circle(cx2, by2 - 2 * mpx, 1.6 * mpx, fill: #e8fff8)
            } else if id == "tower" {
              // the golem's cog
              circle(cx2, by2 - 3.5 * mpx, 3 * mpx, fill: #8a94a8)
              for m in range(4) {
                rect(cx2 - 0.6 * mpx + cos(rad(m * 45)) * 3 * mpx, by2 - 4.1 * mpx + sin(rad(m * 45)) * 3 * mpx, 1.2 * mpx, 1.2 * mpx, fill: #8a94a8)
                rect(cx2 - 0.6 * mpx - cos(rad(m * 45)) * 3 * mpx, by2 - 4.1 * mpx - sin(rad(m * 45)) * 3 * mpx, 1.2 * mpx, 1.2 * mpx, fill: #8a94a8)
              }
              circle(cx2, by2 - 3.5 * mpx, 1.2 * mpx, fill: #2c2c36)
            } else if id == "rift" {
              // the wyrm's eye, in a little orb
              circle(cx2, by2 - 3.5 * mpx, 3.2 * mpx, fill: #3a0a6a)
              circle(cx2, by2 - 3.5 * mpx, 3.2 * mpx, stroke: #c86aff, width: 1)
              rect(cx2 - 0.5 * mpx, by2 - 5 * mpx, mpx, 3 * mpx, fill: #fff070)
            } else if id == "throne" {
              // the crown of the throne
              path([[cx2 - 3.5 * mpx, by2 - 1 * mpx], [cx2 - 3.5 * mpx, by2 - 5 * mpx], [cx2 - 1.5 * mpx, by2 - 3 * mpx], [cx2, by2 - 6 * mpx], [cx2 + 1.5 * mpx, by2 - 3 * mpx], [cx2 + 3.5 * mpx, by2 - 5 * mpx], [cx2 + 3.5 * mpx, by2 - 1 * mpx]], closed: true, fill: #f0c040)
              circle(cx2, by2 - 2.2 * mpx, 0.8 * mpx, fill: #e84a6a)
            } else {''')
rep('''          if indexOf(tro, "gold") >= 0 {
            let cx2 = tcX0 + tw * 4.5 / 5
            circle(cx2, tY - 2 * mpx + sin(Tq * 2) * 0.3 * mpx, 1.8 * mpx, fill: #ffd040)
          }''', '''          if indexOf(tro, "gold") >= 0 {
            let cx2 = tcX0 + tw * 4.5 / 5
            circle(cx2, tY - 2 * mpx + sin(Tq * 2) * 0.3 * mpx, 1.8 * mpx, fill: #ffd040)
          }
          if indexOf(tro, "throne") >= 0 && floor(Tq * 2) % 4 == 0 {
            let cx2 = tcX0 + tw * 2.5 / 3
            rect(cx2 + mpx, tY - 11 * mpx - 6 * mpx, 2, 2 * mpx, fill: #ffffff)
            rect(cx2 + mpx - 0.5 * mpx + 1, tY - 11 * mpx - 5.5 * mpx, mpx, 2, fill: #ffffff)
          }''')

# ---- the Quest tab ------------------------------------------------------------------
rep('''{id: "shop", name: str.tabShop}, {id: "news"''', '''{id: "quest", name: dqReady + deedsReady > 0 ? str.tabQuestNew : str.tabQuest}, {id: "shop", name: str.tabShop}, {id: "news"''')
rep('''      if tab == "shop" {''', '''      if tab == "quest" {
        // today's three quests
        Column {
          gap: 8
          padding: 14
          background: winFill
          border: 2
          borderColor: #f4f4fc
          radius: 6
          Text { text: str.dailyTitle; font: pixfont; fontSize: 13; color: #ffe070 }
          Text { text: str.dailyHint; font: pixfont; fontSize: 11; color: #c4ccf4 }
          for q, i in dailies {
            let have = min(dqHave[i], q.n)
            let done = have >= q.n
            let got = indexOf(dqClaimed, i) >= 0
            Row {
              gap: 8
              align: center
              Column {
                weight: 1
                gap: 3
                Text { text: q.t; font: pixfont; fontSize: 14; color: got ? #8a90b8 : #f8f8ff }
                Progress { value: have; max: q.n; color: done ? #ffe070 : #8ae0ff; track: #0a1040 }
                Text { text: str.progress(have, q.n) + " · " + str.rewardLine(q.g, q.x); font: pixfont; fontSize: 11; color: #c4ccf4 }
              }
              if got {
                Text { text: str.claimed; font: pixfont; fontSize: 12; color: #8ae0ff }
              } else {
                Button {
                  text: str.claim
                  color: done ? #ffe070 : #8a90b8
                  onTap: {
                    if done && daily.d == dayKey && indexOf(daily.c, i) < 0 {
                      gil = gil + q.g
                      xp = xp + q.x
                      daily = merge(daily, {c: daily.c + [i]})
                      stats = set(stats, "daily", get(stats, "daily", 0) + 1)
                      say = {at: T, text: str.claimedMsg, color: #ffe070}
                    }
                  }
                }
              }
            }
          }
        }
        // the map: where the door leads
        Column {
          gap: 6
          padding: 14
          background: winFill
          border: 2
          borderColor: #f4f4fc
          radius: 6
          Text { text: str.mapTitle; font: pixfont; fontSize: 13; color: #ffe070 }
          Text { text: str.mapHint; font: pixfont; fontSize: 11; color: #c4ccf4 }
          Box {
            padding: 6
            radius: 4
            background: dgPick == "" ? alpha(#000020, 0.4) : alpha(#000020, 0)
            onTap: dgPick = ""
            Text { text: dgPick == "" ? str.mark(str.mapAuto) : str.mapAuto; font: pixfont; fontSize: 14; color: dgPick == "" ? #ffe070 : #f8f8ff }
          }
          for d in dungeons {
            let open = level >= d.lv
            let beat = indexOf(trophies, d.id) >= 0
            Row {
              padding: 6
              radius: 4
              align: center
              background: dgPick == d.id ? alpha(#000020, 0.4) : alpha(#000020, 0)
              onTap: { if open { dgPick = d.id } }
              Column {
                weight: 1
                gap: 2
                Text { text: dgPick == d.id ? str.mark(d.name) : d.name; font: pixfont; fontSize: 14; color: !open ? #8a90b8 : dgPick == d.id ? #ffe070 : #f8f8ff }
                Text { text: open ? d.boss : str.mapLocked(d.lv); font: pixfont; fontSize: 11; color: open ? #ffb0a4 : #8a90b8 }
              }
              if beat {
                Text { text: str.mapBeaten; font: pixfont; fontSize: 16; color: #ffe070 }
              }
            }
          }
        }
        // the deeds: goals for the long run
        Column {
          gap: 8
          padding: 14
          background: winFill
          border: 2
          borderColor: #f4f4fc
          radius: 6
          Text { text: str.deedsTitle; font: pixfont; fontSize: 13; color: #ffe070 }
          for dd in deedList {
            let have = min(dd.v, dd.n)
            let done = dd.v >= dd.n
            let got = indexOf(deeds, dd.id) >= 0
            Row {
              gap: 8
              align: center
              Column {
                weight: 1
                gap: 3
                Text { text: dd.t; font: pixfont; fontSize: 14; color: got ? #8a90b8 : #f8f8ff }
                Text { text: dd.d; font: pixfont; fontSize: 11; color: #c4ccf4 }
                if !got {
                  Progress { value: have; max: dd.n; color: done ? #ffe070 : #8ae0ff; track: #0a1040 }
                  Text { text: str.progress(have, dd.n) + " · " + str.rewardLine(dd.g, dd.x); font: pixfont; fontSize: 11; color: #c4ccf4 }
                }
              }
              if got {
                Text { text: str.claimed; font: pixfont; fontSize: 12; color: #8ae0ff }
              } else {
                Button {
                  text: str.claim
                  color: done ? #ffe070 : #8a90b8
                  onTap: {
                    if done && indexOf(deeds, dd.id) < 0 {
                      gil = gil + dd.g
                      xp = xp + dd.x
                      deeds = deeds + [dd.id]
                      say = {at: T, text: str.claimedMsg, color: #ffe070}
                    }
                  }
                }
              }
            }
          }
        }
      }

      if tab == "shop" {''')

open(p, 'w').write(s)
print("ok")
