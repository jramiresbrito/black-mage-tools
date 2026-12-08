import sys, re
p = sys.argv[1]
s = open(p).read()

def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        raise SystemExit(f"anchor count {c} != {n}: {old[:90]!r}")
    s = s.replace(old, new)

# ---- strings ---------------------------------------------------------------------
rep('''      redMage: "Red Mage"
''', '''      redMage: "Red Mage"
      sageMage: "Astral Sage"
      jobSage: "ASTRAL SAGE"
      sageStar: n => "a star for the chart! ${n}/7"
      sageChart: "a new constellation on the chart…"
      sageFell: "a star fell on the roof!"
      sageWon: "the sky chose him: Astral Sage!"
      starfall: "Starfall!"
      starfallSpent: "Starfall is spent this trip"
      echoCast: "Echo! a free cast"
      familiarMp: "+1 MP from the stars"
      recSage: "Sage's chart"
      dSage: "Final blow"
      dSageD: "Finish a boss with Starfall"
''')

# ---- state: the nights the telescope filled a star of the Sage's chart ---------------
rep('''  state phoenix = 0 persist
''', '''  state phoenix = 0 persist
  // the Astral Sage: seven clear nights at the telescope once everything's bought
  state sageStars = [] persist
''')

# ---- lets ------------------------------------------------------------------------------
rep('''  let hasCure = indexOf(owned, "cure") >= 0
''', '''  let hasCure = indexOf(owned, "cure") >= 0
  // the Astral Sage: everything in the shop but Ethers, then seven nights of stars
  let isSage = job == "sage"
  let hasSage = indexOf(owned, "sage") >= 0
''')
rep('''  let fireDmg = hasFiraga ? 4 : hasFira ? 2 : 1''', '''  let fireDmg = hasFiraga || isSage ? 4 : hasFira ? 2 : 1''')

rep('''    {id: "firaga", kind: "spell", name: str.itemFiraga, price: 1800}
  ]
''', '''    {id: "firaga", kind: "spell", name: str.itemFiraga, price: 1800}
  ]
  let shopAll = !any(shop.filter(i => i.kind != "item"), i => indexOf(owned, i.id) < 0)
  let sageQuest = shopAll && !hasSage
  let sageReady = sageQuest && len(sageStars) >= 7
''')

# ---- his look --------------------------------------------------------------------------
rep('''  let jobPal = job == "white" ?''', '''  let jobPal = job == "sage" ? {H: #2c2a78, h: #1e1c5a, d: #121038, f: #06040a, e: #8af0ff, R: #2a2470, r: #5a54c0, B: #14103e, y: #e8e0ff} : job == "white" ?''')
rep('''  let robePal = robe == "crimson" ?''', '''  let robePal = job == "sage" ? {} : robe == "crimson" ?''')
rep('''  let jobName = job == "white" ? str.jobWhite :''', '''  let jobName = job == "sage" ? str.jobSage : job == "white" ? str.jobWhite :''')
rep('''{id: "red", name: str.redMage}].filter(j => indexOf(owned, j.id) >= 0)''', '''{id: "red", name: str.redMage}, {id: "sage", name: str.sageMage}].filter(j => indexOf(owned, j.id) >= 0)''')
rep('''  let headBlack = [''', '''  // the Sage's crescent, on the tip of his hat
  let sageMoon = [
    ".mm.",
    "m...",
    "m...",
    ".mm."
  ]
  let headBlack = [''')

# the overlay: crescent, robe of stars, a star familiar, a trail as he walks
overlay = '''{I}if job == "sage" {{
{I}  circle(11.5 * mpx, headY - pop - 2 * mpx, 3.5 * mpx, fill: radial(11.5 * mpx, headY - pop - 2 * mpx, 3.5 * mpx, [alpha(#fff4b0, 0.45), alpha(#fff4b0, 0)]))
{I}  sprite(sageMoon, 10 * mpx, headY - pop - 4 * mpx, mpx, palette: {{m: #f4f0c8}})
{I}  for q in [[8, 7], [14, 6], [10, 9], [15, 10], [12, 11]] {{
{I}    rect(q[0] * mpx, bodyY + q[1] * mpx, mpx * 0.8, mpx * 0.8, fill: alpha(#fff8d0, 0.3 + 0.7 * (0.5 + 0.5 * sin(T * 2.5 + q[0] * 1.3))))
{I}  }}
{I}  let fsx = 12 * mpx + cos(T * 1.4) * 16 * mpx
{I}  let fsy = 8 * mpx + sin(T * 1.4) * 5 * mpx
{I}  circle(fsx, fsy, 3 * mpx, fill: radial(fsx, fsy, 3 * mpx, [alpha(#c8f4ff, 0.55), alpha(#c8f4ff, 0)]))
{I}  path([[fsx, fsy - 1.8 * mpx], [fsx + 0.5 * mpx, fsy - 0.5 * mpx], [fsx + 1.8 * mpx, fsy], [fsx + 0.5 * mpx, fsy + 0.5 * mpx], [fsx, fsy + 1.8 * mpx], [fsx - 0.5 * mpx, fsy + 0.5 * mpx], [fsx - 1.8 * mpx, fsy], [fsx - 0.5 * mpx, fsy - 0.5 * mpx]], closed: true, fill: #f0fcff)
{I}  if walking {{
{I}    for k in range(3) {{
{I}      rect(12 * mpx - (k + 1) * 5 * mpx, bodyY + (11 + (k % 2) * 2) * mpx, mpx, mpx, fill: alpha(#c8f4ff, 0.6 - k * 0.18))
{I}    }}
{I}  }}
{I}}}
'''
rep('''            if job == "white" {
              sprite(hoodSides, 0, bodyY, mpx, palette: pal)
            }
''', '''            if job == "white" {
              sprite(hoodSides, 0, bodyY, mpx, palette: pal)
            }
''' + overlay.format(I='            '))
rep('''              if job == "white" {
                sprite(hoodSides, 0, bodyY, mpx, palette: pal)
              }
''', '''              if job == "white" {
                sprite(hoodSides, 0, bodyY, mpx, palette: pal)
              }
''' + overlay.format(I='              '))

# ---- an echo: the Sage's cast is free and doubled one time in five ------------------------
pat = re.compile(r'(?P<i> +)let crit = random\(\) < 0\.15\n(?P=i)let dmg = fireDmg \* \(crit \? 2 : 1\)\n(?P=i)mp = mpNow - fireCost\n')
if len(pat.findall(s)) != 2:
    raise SystemExit("echo sites")
s = pat.sub(lambda m: f'''{m['i']}let crit = random() < 0.15
{m['i']}let echo = isSage && random() < 0.2
{m['i']}let dmg = fireDmg * (crit ? 2 : 1) * (echo ? 2 : 1)
{m['i']}mp = mpNow - (echo ? 0 : fireCost)
{m['i']}if echo {{
{m['i']}  say = {{at: T + 0.3, text: str.echoCast, color: #c8f4ff}}
{m['i']}}}
''', s)

# ---- Starfall: a star in the HUD, once a trip -----------------------------------------------
rep('''        } else if mode == "adventure" && hasCure && !adv.fainted && x >= fx''', '''        } else if mode == "adventure" && isSage && !adv.fainted && x >= fx + 50 && x <= fx + 78 && y >= 20 && y <= 46 {
          // Starfall: every monster and the boss, three times a Fire, through any guard
          if adv.sf == true {
            say = {at: T, text: str.starfallSpent, color: #c4ccf4}
          } else if mpNow < 30 {
            say = {at: T, text: str.needMp, color: #ff8a7a}
          } else {
            mp = mpNow - 30
            adv = merge(adv, {sf: true, sfAt: T})
            say = {at: T, text: str.starfall, color: #fffbe0}
            if foeLive && fv.adv == true {
              if fv.kind == "gold" && indexOf(trophies, "gold") < 0 { trophies = trophies + ["gold"] }
              stats = merge(stats, {kill: get(stats, "kill", 0) + 1, golds: get(stats, "golds", 0) + (fv.kind == "gold" ? 1 : 0)})
              adv = merge(adv, {gil: adv.gil + fv.reward, kills: adv.kills + 1})
              gil = gil + fv.reward
              wins = wins + 1
              xp = xp + (fv.kind == "gold" ? 10 : 3)
              foe = merge(foe, {hp: 0, deadAt: T + 0.9, x: foePX, y: foePY})
            }
            if bossLive {
              let sdmg = fireDmg * 3
              if adv.bHp - sdmg <= 0 {
                let reward = floor((50 + 4 * level + floor(random() * 25)) * (1 + 0.3 * tier) * (adv.bonus ?? 1))
                gil = gil + reward
                xp = xp + 30
                wins = wins + 1
                if indexOf(trophies, dg.id) < 0 { trophies = trophies + [dg.id] }
                let flawless = adv.hurtAt < adv.at
                stats = merge(stats, {boss: get(stats, "boss", 0) + 1, flawless: get(stats, "flawless", 0) + (flawless ? 1 : 0), chaos: get(stats, "chaos", 0) + (bossKind == "chaos" ? 1 : 0), starKill: get(stats, "starKill", 0) + 1})
                if bossKind == "chaos" {
                  say = {at: T + 1.2, text: str.crystalWhole, color: #b8ffe4}
                }
                adv = merge(adv, {bHp: 0, bDeadAt: T + 0.9, bReward: reward, gil: adv.gil + reward, kills: adv.kills + 1})
              } else {
                adv = merge(adv, {bHp: adv.bHp - sdmg, bHitAt: T + 0.9})
              }
            }
            haptic()
          }
        } else if mode == "adventure" && hasCure && !adv.fainted && x >= fx''')
rep('''        path([[fx + 36, 37], [fx + 43, 27], [fx + 45, 33]], closed: true, fill: #ffd060)
      }
''', '''        path([[fx + 36, 37], [fx + 43, 27], [fx + 45, 33]], closed: true, fill: #ffd060)
      }
      if isSage {
        // Starfall, ready once a trip
        let sfx = fx + 64
        let sfy = 33
        let sfOn = av.sf != true && mpNow >= 30
        if sfOn {
          circle(sfx, sfy, 13, fill: radial(sfx, sfy, 13, [alpha(#c8f4ff, 0.35 + 0.15 * sin(T * 3)), alpha(#c8f4ff, 0)]))
        }
        path([[sfx, sfy - 9], [sfx + 2.5, sfy - 2.5], [sfx + 9, sfy], [sfx + 2.5, sfy + 2.5], [sfx, sfy + 9], [sfx - 2.5, sfy + 2.5], [sfx - 9, sfy], [sfx - 2.5, sfy - 2.5]], closed: true, fill: sfOn ? #f0fcff : #5a6078)
      }
      if T >= (av.sfAt ?? -100) && T - av.sfAt < 1.6 {
        // the stars come down
        let sft = T - av.sfAt
        for k in range(16) {
          let sp3 = clamp((sft - hash(k, 501) * 0.5) / 0.7, 0, 1)
          if sp3 > 0 && sp3 < 1 {
            let s3x = W * (0.15 + 0.8 * hash(k, 502)) - sp3 * 50
            let s3y = lerp(-10, sceneH * (0.45 + 0.45 * hash(k, 503)), sp3)
            line(s3x, s3y, s3x + 24, s3y - 34, stroke: alpha(#c8f4ff, 0.6), width: 2)
            circle(s3x, s3y, 9, fill: radial(s3x, s3y, 9, [alpha(#fffbe0, 0.8), alpha(#fffbe0, 0)]))
            circle(s3x, s3y, 2.5, fill: #ffffff)
          }
        }
        if sft < 0.3 {
          rect(0, 0, width, sceneH, fill: alpha(#d8f0ff, 0.45 * (1 - sft / 0.3)))
        }
      }
''')

# ---- a heart back each minute out there, an MP from the stars at home -----------------------------
rep('''    if mode == "adventure" {
      // the monster takes its next leg''', '''    if isSage && mode == "adventure" && !adv.fainted && adv.hp > 0 && adv.hp < adv.maxHp && T - (adv.rgAt ?? adv.at) >= 60 {
      adv = merge(adv, {hp: adv.hp + 1, rgAt: T})
      say = {at: T, text: str.heart, color: #ffd0dc}
    }
    if mode == "adventure" {
      // the monster takes its next leg''')
rep('''  every 30s {
''', '''  every 30s {
    if isSage && nightSky && clearSky && mode != "adventure" && mpNow < maxMp && random() < 0.25 {
      mp = mpNow + 1
      say = {at: T, text: str.familiarMp, color: #c8f4ff}
    }
''')

# ---- the telescope fills the Sage's chart; the seventh star falls on the roof ----------------------
rep('''            starNight = starKey
            xp = xp + 15
            stats = set(stats, "stars", get(stats, "stars", 0) + 1)
            say = {at: T + 1.5, text: str.newStar, color: #fffbe0}''', '''            starNight = starKey
            xp = xp + 15
            stats = set(stats, "stars", get(stats, "stars", 0) + 1)
            if sageQuest && len(sageStars) < 7 {
              say = {at: T + 1.5, text: len(sageStars) == 6 ? str.sageFell : str.sageStar(len(sageStars) + 1), color: #c8f4ff}
              sageStars = sageStars + [starKey]
            } else {
              say = {at: T + 1.5, text: str.newStar, color: #fffbe0}
            }''')
rep('''        } else if roomId == "roof" && starOn && sqrt(''', '''        } else if roomId == "roof" && sageReady && sqrt(pow(x - fallX, 2) + pow(y - fallY, 2)) < 22 * mpx {
          // the fallen star: the Sage's robe
          owned = owned + ["sage"]
          job = "sage"
          if indexOf(trophies, "sage") < 0 { trophies = trophies + ["sage"] }
          castAt = T
          say = {at: T, text: str.sageWon, color: #c8f4ff}
          haptic()
        } else if roomId == "roof" && starOn && sqrt(''')
rep('''  let starX = W * (0.3 + 0.6 * hash(starN, 401)) - starK * W * 0.25''', '''  let starX = W * (0.3 + 0.6 * hash(starN, 401)) - starK * W * 0.25
  // where the seventh star lands on the roof
  let fallX = fx + floorW * 0.55
  let fallY = topW + floorH * 0.62''')
# the chart: the Sage's seven stars once the shop's bought out
rep('''        path([[scX + 5 * mpx, scY + 3 * mpx], [scX + 10 * mpx, scY + mpx], [scX + 15 * mpx, scY + 3.5 * mpx], [scX + 21 * mpx, scY + 0.5 * mpx]], stroke: #3a4a8a, width: 1)
        for q in [[5, 3], [10, 1], [15, 3.5], [21, 0.5]] {
          circle(scX + q[0] * mpx, scY + q[1] * mpx, 0.8 * mpx, fill: #2a3a7a)
        }''', '''        if sageQuest || hasSage {
          // the Sage's constellation, a star filled for each clear night
          let sq = [[4, 3.5], [8, 1], [12, 2.5], [15, 0.2], [19, 3], [23, 1.2], [26, 3.6]]
          path(sq.map(q => [scX + q[0] * mpx, scY + q[1] * mpx]), stroke: alpha(#3a4a8a, 0.6), width: 1)
          for q, k in sq {
            let lit = hasSage || k < len(sageStars)
            circle(scX + q[0] * mpx, scY + q[1] * mpx, (lit ? 1 : 0.7) * mpx, fill: lit ? #2a6ad8 : alpha(#2a3a7a, 0.35))
          }
        } else {
        path([[scX + 5 * mpx, scY + 3 * mpx], [scX + 10 * mpx, scY + mpx], [scX + 15 * mpx, scY + 3.5 * mpx], [scX + 21 * mpx, scY + 0.5 * mpx]], stroke: #3a4a8a, width: 1)
        for q in [[5, 3], [10, 1], [15, 3.5], [21, 0.5]] {
          circle(scX + q[0] * mpx, scY + q[1] * mpx, 0.8 * mpx, fill: #2a3a7a)
        }
        }''')
rep('''          if starOn {
            line(starX, starY''', '''          if sageReady {
            // the seventh star, fallen on the roof, waiting for him
            let fg = 0.5 + 0.5 * sin(Tq * 3)
            circle(fallX, fallY, 22 * mpx, fill: radial(fallX, fallY, 22 * mpx, [alpha(#c8f4ff, 0.35 + 0.2 * fg), alpha(#c8f4ff, 0)]))
            path([[fallX, fallY - 6 * mpx], [fallX + 1.6 * mpx, fallY - 1.6 * mpx], [fallX + 6 * mpx, fallY], [fallX + 1.6 * mpx, fallY + 1.6 * mpx], [fallX, fallY + 6 * mpx], [fallX - 1.6 * mpx, fallY + 1.6 * mpx], [fallX - 6 * mpx, fallY], [fallX - 1.6 * mpx, fallY - 1.6 * mpx]], closed: true, fill: #f0fcff)
            for k in range(6) {
              let ga = rad(k * 60 + Tq * 50)
              rect(fallX + cos(ga) * 9 * mpx, fallY + sin(ga) * 9 * mpx * 0.6, 2, 2, fill: alpha(#ffffff, fg))
            }
          }
          if starOn {
            line(starX, starY''')

# ---- the ninth trophy: the Sage's star, on the upper shelf ----------------------------------------
rep('''  let trophyIds = ["ruins", "caves", "keep", "shrine", "gold", "tower", "rift", "throne"]''', '''  let trophyIds = ["ruins", "caves", "keep", "shrine", "gold", "tower", "rift", "throne", "sage"]''')
rep('''          for k in range(8) {
            let id = trophyIds[k]
            let cx2 = k < 5 ? tcX0 + tw * (k + 0.5) / 5 : tcX0 + tw * (k - 5 + 0.5) / 3''', '''          for k in range(9) {
            let id = trophyIds[k]
            let cx2 = k < 5 ? tcX0 + tw * (k + 0.5) / 5 : tcX0 + tw * (k - 5 + 0.5) / 4''')
rep('''          // the first five on the lower shelf, the three past the Shrine above''', '''          // the first five on the lower shelf, the four past the Shrine above''')
rep('''            } else if id == "throne" {
              // the crown of the throne''', '''            } else if id == "sage" {
              // the Sage's star and crescent
              circle(cx2, by2 - 3.5 * mpx, 4 * mpx, fill: radial(cx2, by2 - 3.5 * mpx, 4 * mpx, [alpha(#c8f4ff, 0.4), alpha(#c8f4ff, 0)]))
              path([[cx2, by2 - 7 * mpx], [cx2 + 0.8 * mpx, by2 - 4.3 * mpx], [cx2 + 3.5 * mpx, by2 - 3.5 * mpx], [cx2 + 0.8 * mpx, by2 - 2.7 * mpx], [cx2, by2], [cx2 - 0.8 * mpx, by2 - 2.7 * mpx], [cx2 - 3.5 * mpx, by2 - 3.5 * mpx], [cx2 - 0.8 * mpx, by2 - 4.3 * mpx]], closed: true, fill: #e8f8ff)
            } else if id == "throne" {
              // the crown of the throne''')
rep('''            let cx2 = tcX0 + tw * 2.5 / 3''', '''            let cx2 = tcX0 + tw * 2.5 / 4''')

# ---- a deed, a Status row --------------------------------------------------------------------------
rep('''    {id: "chaos", t: str.dChaos, d: str.dChaosD, v: get(stats, "chaos", 0), n: 1, g: 2000, x: 400}''', '''    {id: "chaos", t: str.dChaos, d: str.dChaosD, v: get(stats, "chaos", 0), n: 1, g: 2000, x: 400},
    {id: "sage", t: str.dSage, d: str.dSageD, v: get(stats, "starKill", 0), n: 1, g: 1500, x: 300}''')
rep('''[str.recPhoenix, "${phoenix}/1"]]''', '''[str.recPhoenix, "${phoenix}/1"]] + (sageQuest ? [[str.recSage, "${len(sageStars)}/7"]] : [])''')

# ---- what's new, the lore ------------------------------------------------------------------------------
rep('''      d5dec: "5 Dec 2026"''', '''      n60f: "Buy out the shop and a new constellation appears on the roof's star chart: fill its seven stars at the telescope, on seven clear nights, and the last one falls on the roof. It brings the Astral Sage, a fourth job: a robe of stars, a crescent on his hat, a star familiar; Firaga's power, a heart back every minute out there, one cast in five free and doubled, and Starfall, once a trip."
      d5dec: "5 Dec 2026"''')
rep('''      str.n60e
    ]},''', '''      str.n60e,
      str.n60f
    ]},''')
rep('''A Phoenix Down from the cellar gets him up again once if he'd faint.''', '''A Phoenix Down from the cellar gets him up again once if he'd faint. Own everything in the shop and the roof's star chart shows a new constellation: each clear night at the telescope fills a star, and the seventh falls on the roof. Tap it: he becomes the Astral Sage, with Fire as strong as Firaga, a heart back each minute out there, one cast in five free and twice as strong, and Starfall (the star by his Ethers, 30 MP, once a trip), which hits every monster and the boss for three Fires, through any guard.''')

open(p, 'w').write(s)
print("ok")
