import sys,re
t=open('w83.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]); t=t.replace(a,b)
def before(a,b): rep(a,b+a)
# ======== the zombie
rep('let foeW = (fv.kind == "goblin" ||','let foeW = (fv.kind == "goblin" || fv.kind == "zombie" ||')
rep('let foeH = (fv.kind == "goblin" ?','let foeH = (fv.kind == "goblin" || fv.kind == "zombie" ?')
rep('fv.kind == "goblin" ? 44 : 34)','fv.kind == "goblin" ? 44 : fv.kind == "zombie" ? 30 : 34)')
rep('let kind = r < 0.07 ? "gold" : r < 0.32 ? "bat" : r < 0.62 ? "goblin" : "slime"','// zombies from the Keep on: slower than a goblin, and harder to put down\n        let kind = r < 0.07 ? "gold" : r < 0.32 ? "bat" : tier >= 2 && r >= 0.5 && r < 0.66 ? "zombie" : r < 0.62 ? "goblin" : "slime"')
rep('let base = kind == "gold" ? 30 + floor(random() * 16) : ','let base = kind == "gold" ? 30 + floor(random() * 16) : kind == "zombie" ? 11 + floor(random() * 6) : ')
rep('let kh = (kind == "goblin" ? 16 : kind == "bat"','let kh = (kind == "goblin" || kind == "zombie" ? 16 : kind == "bat"')
rep('hp: kind == "goblin" ? 3 : 1, until','hp: kind == "zombie" ? 5 : kind == "goblin" ? 3 : 1, until')
rep('mhp: kind == "goblin" ? 3 : 1','mhp: kind == "zombie" ? 5 : kind == "goblin" ? 3 : 1')
rep('let kind = r < 0.06 ? "gold" : r < 0.3 ? "bat" : r < 0.6 ? "goblin" : "slime"','let kind = r < 0.06 ? "gold" : r < 0.3 ? "bat" : level >= 6 && r >= 0.5 && r < 0.62 ? "zombie" : r < 0.6 ? "goblin" : "slime"')
rep('let kh = (kind == "goblin" ? 16 : 10) * mpx','let kh = (kind == "goblin" || kind == "zombie" ? 16 : 10) * mpx')
rep('hp: kind == "goblin" ? 2 : 1, until: T + (kind == "gold" ? 9 : 30), deadAt: -100, hitAt: -100, reward: kind == "gold"','hp: kind == "zombie" ? 3 : kind == "goblin" ? 2 : 1, mhp: kind == "zombie" ? 3 : 2, until: T + (kind == "gold" ? 9 : 30), deadAt: -100, hitAt: -100, reward: kind == "zombie" ? 11 + floor(random() * 6) : kind == "gold"')
rep('xp = xp + (gold ? 10 : 3)','xp = xp + (gold ? 10 : foe.kind == "zombie" ? 5 : 3)')
rep('let spr = fv.kind == "goblin" ?','let spr = fv.kind == "zombie" ? (fr ? zombieA : zombieB) : fv.kind == "goblin" ?')
rep(': fv.kind == "goblin" ? {k: #140c08',': fv.kind == "zombie" ? {k: #0c1410, G: #8aa878, H: #4a4a6a, r: #f0e060, s: #3a3040, L: #6a3040} : fv.kind == "goblin" ? {k: #140c08')
rep('if fv.kind == "goblin" && fv.hp > 0 {','if (fv.kind == "goblin" || fv.kind == "zombie") && fv.hp > 0 {')
Z=["....kkkkkk....","...kGGGGGGk...","..kGGGGGLLGk..","..kGGGGGGLGk..","..kGrrGGrrGk..","..kGrkGGrkGk..","...kGGGGGGk...","...kGkkkkGk...","..kkHHHHHHkkkk","..kHHHHLHHGGGk","..kHHHHHHHkkkk","..kGkHHHHHkGGk","..kGkHLHHHkkk.","...kHHkkHHk...","...kssk.kssk..","...kkk...kkk.."]
Z2=Z[:13]+["...kHHkkHHk...","..kssk..kssk..","..kkk....kkk.."]
PA=["..............kk.k","k.............kkkk","k............kkyky","kk...kkkkkkkkkkkkk",".kkkkkkkkkkkkkkkk.","..kkkkkkkkkkkkk...","..kkkkkkkkkkkk....","..kk.kk...kk.kk...","..kk..kk..kk..kk..","..kk..kk..kk..kk.."]
fmt=lambda n,a:'  let %s = [\n%s\n  ]\n'%(n,',\n'.join('    "%s"'%r for r in a))
before('  let goblinA = [\n',fmt('zombieA',Z)+fmt('zombieB',Z2)+fmt('pantherArt',PA))
# ======== texts
before('      zTitle: "','''      classKnight: "Knight"
      jobKnight: "KNIGHT"
      stLabel: "ST"
      needStamina: "worn out: work out at home"
      kTitle: "The Knight's gear"
      kDur: ["Sword", "Shield", "Armor"]
      kRepair: n => "repair everything: ${n} G"
      kWhole: "nothing to repair"
      kWhet: n => "use a Whetstone (${n}): +50"
      kWhetStock: (p, n) => "${p} G · ${n}/2, mends half in a dungeon"
      kWork: "work out"
      kWorking: "working out…"
      kWorkHint: "Twenty minutes fill his Stamina, even with the screen off. It comes back no other way."
      kFull: "fully rested"
      kMiss: "missed!"
      kBroke: "broken! mend it"
      kMended: "good as new"
      kStand: "Last Stand!"
      kBash: "Shield Bash!"
      kWhirl: "Whirlwind!"
      kOpen: "A knight's calling"
      kOpenText: "The Nameless Beast is gone. Reach level 25 as the Druid, and take up the sword."
      kGo: "take up the sword"
      rebornKnight: "the Knight"
      kShop: ["Iron Sword", "Steel Sword", "Mythril Sword", "Flame Sword", "Frost Sword", "Thunder Sword", "Holy Sword", "Wooden Shield", "Knight's Shield", "Chainmail", "Plate Armor", "Shield Bash", "Whirlwind", "Last Stand", "Black Panther", "Whetstone"]
''')
rep('"his star: 200 G"]','"his star: 200 G", "+1 heart on trips", "gear wears 25% slower", "his star: 200 G"]')
# ======== state
before('  state dtro = [] persist\n','''  // ---- the fourth life: the Knight. His bosses, gear's wear (100 is new), sword, whetstones
  state ktro = [] persist
  state kdur = {sword: 100, shield: 100, armor: 100} persist
  state ksword = "kn-iron" persist
  state whet = 0 persist
  // since when he's working out (0: he isn't), and his Stamina while he's another class
  state workAt = 0 persist
  state stamina = 15 persist
  // the purse not in hand: his, or while he's the Knight the one he put away, the druid's if kFrom says so
  state kpurse = {gil: 0, ethers: 0, herbs: 2, phoenix: 0} persist
  state kFrom = "" persist
  state swing = {at: -100, left: false}
  // asked for at the tile or in Status
  state kAsk = ""
  // the class to change to
  state become = ""
''')
# ======== class tables
rep('let hasMoogle = cls == "druid" ?','let hasMoogle = cls == "knight" ? indexOf(owned, "kn-panther") >= 0 : cls == "druid" ?')
rep('let deedShown = cls == "druid" ? []','let deedShown = cls == "druid" || cls == "knight" ? []')
rep('min(3, get(zodiac, "druid", 0)), 0]','min(3, get(zodiac, "druid", 0)), min(3, get(zodiac, "knight", 0))]')
rep('(cls == "mage" && zN >= 2 ? 1 : 0) + floor(level / 3) + (','(cls == "mage" && zN >= 2 || cls == "knight" && zN >= 1 ? 1 : 0) + floor(level / 3) + (cls == "knight" ? (kdur.armor > 0 ? count(["kn-chain", "kn-plate"], a => indexOf(owned, a) >= 0) : 0) : ')
rep('trophies: ["elder", "nameless"]}\n','trophies: ["elder", "nameless"]},\n    {id: "knight", name: str.classKnight, job: "knight", needs: "knight", trophies: []}\n')
rep('cls == "druid" ? dtro : trophies)','cls == "druid" ? dtro : cls == "knight" ? ktro : trophies)')
rep('cls == "druid" && medAt > 0 ? "meditate"','cls == "druid" && medAt > 0 || cls == "knight" && workAt > 0 ? "meditate"')
rep('let maxMp = cls == "druid" ?','let maxMp = cls == "knight" ? 14 + level : cls == "druid" ?')
rep('let mpRate = isDruid ? 0','let mpRate = isDruid || isKnight ? 0')
rep('let vials = isDruid ? [ethers, 0, 0]','let vials = isKnight ? [0, 0, 0] : isDruid ? [ethers, 0, 0]')
rep('let needText = isDruid ?','let needText = isKnight ? str.needStamina : isDruid ?')
rep('  let isDruid = cls == "druid"\n','''  let isDruid = cls == "druid"
  let isKnight = cls == "knight"
  // the sword in his hand: its blow and element; broken, it's down to 1
  let kEl = isKnight ? get({"kn-fire": "fire", "kn-ice": "ice", "kn-bolt": "bolt", "kn-holy": "holy"}, ksword, "") : ""
  let kDmg = kdur.sword <= 0 ? 1 : ksword == "kn-iron" ? 1 : ksword == "kn-mythril" ? 3 : 2
  let kWear = zN >= 2 ? 0.75 : 1
  let kSh = !isKnight || kdur.shield <= 0 ? 0 : indexOf(owned, "kn-shield2") >= 0 ? 2 : indexOf(owned, "kn-shield1") >= 0 ? 1 : 0
  // what he owns can wear: what mending it all costs, up to 120 G
  let kHas = [true, indexOf(owned, "kn-shield1") >= 0, indexOf(owned, "kn-chain") >= 0 || indexOf(owned, "kn-plate") >= 0]
  let kParts = ["sword", "shield", "armor"]
  let kCost = ceil(sum(range(3), k => kHas[k] ? (100 - get(kdur, kParts[k], 100)) * 0.4 : 0))
''')
rep('let fireCost = hasFiraga','let fireCost = isKnight ? 1 : hasFiraga')
rep('let fireDmg = isArcher ? arrowDmg','let fireDmg = isKnight ? kDmg : isArcher ? arrowDmg')
rep('let jobPal = job == "druid" ?','let jobPal = job == "knight" ? {H: #c4ccd8, h: #98a2b4, d: #5a6478, f: #f2cda4, e: #2a1a10, R: #8a94a8, r: #d8e0ec, B: #3a4460, y: #a83038, g: #6a7488} : job == "druid" ?')
rep('let head = wild || job == "white"','let head = wild || isKnight || job == "white"')
rep('if job == "white" || wild {','if job == "white" || wild || isKnight {',3)
rep('let jobName = {druid:','let jobName = {knight: str.jobKnight, druid:')
rep('  let shop = cls == "druid" ? druidShop','''  let knightShop = [
    {id: "kn-iron", kind: "sword", name: str.kShop[0], price: 0},
    {id: "kn-steel", kind: "sword", name: str.kShop[1], price: 600},
    {id: "kn-mythril", kind: "sword", name: str.kShop[2], price: 1800},
    {id: "kn-fire", kind: "sword", name: str.kShop[3], price: 1200},
    {id: "kn-ice", kind: "sword", name: str.kShop[4], price: 1200},
    {id: "kn-bolt", kind: "sword", name: str.kShop[5], price: 1200},
    {id: "kn-holy", kind: "sword", name: str.kShop[6], price: 1200},
    {id: "kn-shield1", kind: "gear", name: str.kShop[7], price: 500},
    {id: "kn-shield2", kind: "gear", after: "kn-shield1", name: str.kShop[8], price: 1500},
    {id: "kn-chain", kind: "gear", name: str.kShop[9], price: 500},
    {id: "kn-plate", kind: "gear", after: "kn-chain", name: str.kShop[10], price: 1400},
    {id: "kn-bash", kind: "spell", after: "kn-shield1", name: str.kShop[11], price: 750},
    {id: "kn-whirl", kind: "spell", name: str.kShop[12], price: 900},
    {id: "kn-stand", kind: "spell", name: str.kShop[13], price: 1800},
    {id: "kn-panther", kind: "pet", name: str.kShop[14], price: 900},
    {id: "whet", kind: "whet", name: str.kShop[15], price: 80}
  ]
  let shop = cls == "knight" ? knightShop : cls == "druid" ? druidShop''')
rep('i.kind != "stone" && i.kind != "incense")','i.kind != "stone" && i.kind != "incense" && i.kind != "whet")')
# shop screen
rep('for it in shop {','for it in shop.filter(i => i.after == null || indexOf(owned, i.after) >= 0) {')
rep('let have = it.kind != "item"','let have = it.kind != "whet" && it.kind != "item"')
rep('let worn = it.id == job || it.id == robe || (it.kind != "job"','let worn = it.id == job || it.id == robe || it.id == ksword || (it.kind != "sword" && it.kind != "job"')
rep('let canBuy = gil >= it.price &&','let canBuy = gil >= it.price && (it.kind != "whet" || whet < 2) &&')
rep(': it.kind == "incense" ? str.incStock',': it.kind == "whet" ? str.kWhetStock(it.price, whet) : it.kind == "incense" ? str.incStock')
rep('if it.kind == "incense" { incense = incense + 1 }','if it.kind == "whet" { whet = whet + 1 } else if it.kind == "incense" { incense = incense + 1 }')
rep('if it.kind == "robe" { robe = it.id }','if it.kind == "robe" { robe = it.id }\n                      if it.kind == "sword" { ksword = it.id }',2)
# ======== combat
before('  // it reaches him; the shard lands\n','''  // the Knight's reach: to the monster, and to the boss
  let kDX = foePX + foeW / 2 - advPX - sprW / 2
  let kDist = sqrt(kDX * kDX + pow(foePY + foeH / 2 - advPY - sprH * 0.6, 2))
  let kBX = bossCX - advPX - sprW / 2
  let kNear = mode != "adventure" || kDist <= 27 * mpx
  let kMul = kEl == "" ? 1 : kEl == (dg.weak ?? "") ? 2 : kEl == (dg.res ?? "") ? 0.5 : 1
  // what a monster's touch costs, in hearts: shields halve it, the second stops the small ones
  let foeBase = fv.kind == "goblin" || fv.kind == "zombie" ? 2 : 1
  let foeDmg = kSh == 0 ? foeBase : kSh == 1 ? foeBase / 2 : foeBase == 2 ? 0.5 : 0
''')
rep('hp: max(0, adv.hp - (fv.kind == "goblin" ? 2 : 1)), hurtAt: T, mx0','hp: max(0, adv.hp - foeDmg), hurtAt: foeDmg > 0 ? T : adv.hurtAt, mx0')
rep('      foe = merge(foe, {hp: 0, deadAt: T, reward: 0, x: foePX, y: foePY})\n      let back','      if kSh > 0 { kdur = set(kdur, "shield", max(0, kdur.shield - 4 * kWear)) }\n      foe = merge(foe, {hp: 0, deadAt: T, reward: 0, x: foePX, y: foePY})\n      let back')
rep('    if phoenix > 0 {\n      phoenix = phoenix - 1\n      adv','    if isKnight && indexOf(owned, "kn-stand") >= 0 && adv.stand != true {\n      adv = merge(adv, {hp: 1, stand: true})\n      say = {at: T, text: str.kStand, color: #ffe070}\n    } else if phoenix > 0 {\n      phoenix = phoenix - 1\n      adv')
rep('    } else if isDruid {\n      let first','    } else if isKnight {\n      if indexOf(ktro, dg.id) < 0 { ktro = ktro + [dg.id] }\n    } else if isDruid {\n      let first')
rep('    if gold && isDruid &&','    if gold && isKnight && indexOf(ktro, "gold") < 0 { ktro = ktro + ["gold"] }\n    if gold && isDruid &&')
wear='kdur = set(kdur, "sword", max(0, kdur.sword - (kEl == "" ? 1 : 2) * kWear))'
before('      } else if isDruid && mode == "adventure" && foeTap && tapX','''      } else if isKnight && foeTap && tapX >= foePX - 12 && tapX <= foePX + foeW + 12 && y >= foePY - 12 && y <= foePY + foeH + 12 {
        if mode == "adventure" && kDist > 42 * mpx {
          // too far: he goes nearer, on his side of it
          adv = merge(adv, {mx0: advPX, my0: advPY, mtx: clamp(foePX + foeW / 2 - (kDX > 0 ? 1 : -1) * 24 * mpx - sprW / 2, ax0, walkMaxX), mty: clamp(foePY + foeH - sprH, y0, y1), mat: T})
        } else if T - swing.at < 0.8 && T >= swing.at {
        } else if mpNow < 1 {
          say = {at: T, text: needText, color: #ff8a7a}
        } else if !kNear {
          // out of reach: the swing's wasted, and he's open until the next
          mp = mpNow - 1
          swing = {at: T, left: kDX < 0}
          say = {at: T, text: str.kMiss, color: #c4ccf4}
        } else {
          let dmg = kDmg * (random() < critP ? 2 : 1)
          let dir = kDX > 0 ? 1 : -1
          mp = mpNow - 1
          swing = {at: T, left: mode == "adventure" ? kDX < 0 : foePX < mageX}
          '''+wear+'''
          if fv.hp - dmg <= 0 {
            foe = merge(foe, {hp: 0, slain: true, deadAt: T + 0.15, x: foePX, y: foePY})
          } else if fv.adv == true {
            // thrown back
            foe = merge(foe, {hp: fv.hp - dmg, hitAt: T, sx: foeLX, sy: foeLY, tx: foeLX + dir * 22 * mpx, ty: foeLY, sat: T})
          } else {
            foe = merge(foe, {hp: fv.hp - dmg, hitAt: T})
          }
          haptic()
        }
''')
rep('        if isDruid && bossLive && pow(tapX - bossCX, 2)','''        if isKnight && mode == "adventure" && !adv.fainted && bossLive && pow(tapX - bossCX, 2) + pow(y - bossCY, 2) <= pow(bossR * bSwell + 12, 2) {
          if abs(kBX) > 36 * mpx {
            adv = merge(adv, {mx0: advPX, my0: advPY, mtx: clamp(bossCX - (kBX > 0 ? 1 : -1) * 26 * mpx - sprW / 2, ax0, ax1), mty: clamp(bossFloor - sprH, y0, y1), mat: T})
          } else if T - swing.at < 0.8 && T >= swing.at {
          } else if mpNow < 1 {
            say = {at: T, text: needText, color: #ff8a7a}
          } else {
            let blocked = bGuard
            let dmg = kDmg * kMul * (random() < critP ? 2 : 1)
            mp = mpNow - 1
            swing = {at: T, left: kBX < 0}
            kdur = set(kdur, "sword", max(0, kdur.sword - (kEl == "" ? 1 : 2) * (blocked ? 3 : 1) * kWear))
            if T >= adv.bNext && T < adv.bNext + bossWind {
              adv = merge(adv, {bNext: T + 3})
              say = {at: T + 0.2, text: str.interrupted, color: #8ae0ff}
            }
            if blocked {
              adv = merge(adv, {gAt: T})
              say = {at: T + 0.2, text: eclShut ? str.eclipseShut : str.guarded, color: #c4ccf4}
            } else {
              adv = merge(adv, {bHp: max(0, adv.bHp - dmg), bHitAt: T})
              if kMul != 1 { say = {at: T, text: kMul > 1 ? str.weakHit : str.resisted, color: kMul > 1 ? elCol[kEl] : #8a90b8} }
            }
            // the blade bounces him off: he has to step in again
            adv = merge(adv, {mx0: advPX, my0: advPY, mtx: clamp(advPX - (kBX > 0 ? 1 : -1) * 22 * mpx, ax0, ax1), mty: advPY, mat: T})
            haptic()
          }
        } else if mode == "adventure" && isKnight && !adv.fainted && x >= fx + 46 && x < fx + 46 + 28 * len(kSkills) && y >= 22 && y <= 48 {
          kAsk = kSkills[floor((x - fx - 46) / 28)]
        } else if mode == "adventure" && isKnight && x >= fx && x < fx + 44 && y >= 22 && y <= 48 {
          kAsk = "whet"
        } else if isDruid && bossLive && pow(tapX - bossCX, 2)''')
before('  let foeBase = ','  let kSkills = ["kn-bash", "kn-whirl"].filter(k => isKnight && indexOf(owned, k) >= 0)\n')
before('  when ammoNext {','''  // ---- the Knight: his skills, his gear, his workout
  when kAsk != "" {
    let ask = kAsk
    kAsk = ""
    if !isKnight {
    } else if ask == "whet" {
      if whet > 0 && kCost > 0 {
        whet = whet - 1
        kdur = {sword: min(100, kdur.sword + 50), shield: min(100, kdur.shield + 50), armor: min(100, kdur.armor + 50)}
        say = {at: T, text: str.kMended, color: #8ae0ff}
      } else {
        say = {at: T, text: str.kWhet(whet), color: #c4ccf4}
      }
    } else if ask == "repair" {
      if !outThere && kCost > 0 && gil >= kCost {
        gil = gil - kCost
        kdur = {sword: 100, shield: 100, armor: 100}
        say = {at: T, text: str.kMended, color: #8ae0ff}
      }
    } else if ask == "work" {
      if mpNow >= maxMp {
        say = {at: T, text: str.kFull, color: #c4ccf4}
      } else if !outThere && !inRoom {
        go = {at: -100, fx: 0, fy: 0, tx: 0, ty: 0, hold: 0}
        workAt = nowS
        say = {at: T, text: str.kWorking, color: #ffe070}
      }
    } else if mode != "adventure" || adv.fainted {
    } else if mpNow < get({"kn-bash": 3, "kn-whirl": 5}, ask, 0) {
      say = {at: T, text: needText, color: #ff8a7a}
    } else if ask == "kn-bash" && kSh > 0 {
      mp = mpNow - 3
      kdur = set(kdur, "shield", max(0, kdur.shield - 4 * kWear))
      adv = merge(adv, {snUntil: T + 3, bNext: max(adv.bNext, T + 3)})
      if foeLive && fv.adv == true && kDist < 42 * mpx { foe = merge(foe, {hitAt: T, sx: foeLX, sy: foeLY, tx: foeLX + (kDX > 0 ? 1 : -1) * 60 * mpx, ty: foeLY, sat: T}) }
      say = {at: T, text: str.kBash, color: #8ae0ff}
      haptic()
    } else if ask == "kn-bash" {
      say = {at: T, text: str.kBroke, color: #ff8a7a}
    } else if ask == "kn-whirl" {
      mp = mpNow - 5
      swing = {at: T, left: false, all: true}
      kdur = set(kdur, "sword", max(0, kdur.sword - 3 * kWear))
      if foeLive && fv.adv == true && kDist < 60 * mpx { foe = merge(foe, {hp: 0, slain: true, deadAt: T + 0.3, x: foePX, y: foePY}) }
      if bossLive && !bGuard && abs(kBX) <= 42 * mpx { adv = merge(adv, {bHp: max(0, adv.bHp - kDmg * 2 * kMul), bHitAt: T}) }
      say = {at: T, text: str.kWhirl, color: #ffe070}
      haptic()
    }
  }
  // each hit he takes wears his armor
  when isKnight && adv.on && adv.hurtAt >= adv.at && T >= adv.hurtAt && T - adv.hurtAt < 0.5 {
    if kHas[2] { kdur = set(kdur, "armor", max(0, kdur.armor - 5 * kWear)) }
  }
  when isKnight && (kdur.sword <= 0 || kHas[1] && kdur.shield <= 0 || kHas[2] && kdur.armor <= 0) {
    say = {at: T + 0.5, text: str.kBroke, color: #ff8a7a}
  }
  // sent off, he stops working out; what he's gained stays
  when isKnight && workAt > 0 && (inGo || advPhase != "" || inRoom) { workAt = 0 }
  every 2s {
    if isKnight && workAt > 0 && nowS > workAt {
      let got = min(maxMp, mpNow + (nowS - workAt) / 1200 * maxMp)
      mp = got
      workAt = got >= maxMp ? 0 : nowS
      if got >= maxMp { say = {at: T, text: str.kFull, color: #8ae0ff} }
    }
  }
  // the panther pounces on a monster near him, never on a boss
  every 4s {
    if isKnight && hasMoogle && mode == "adventure" && !adv.fainted && foeLive && fv.adv == true && fv.kind != "gold" && kDist < 70 * mpx && random() < 0.5 {
      if fv.hp <= 1 { foe = merge(foe, {hp: 0, slain: true, deadAt: T + 0.1, x: foePX, y: foePY}) } else { foe = merge(foe, {hp: fv.hp - 1, hitAt: T}) }
    }
  }
  // ---- another class: this life put away as it is, the other taken up where it was
  when become != "" {
    let to = classes.find(c => c.id == become)
    let was = cls
    become = ""
    if !outThere && to.id != was {
      let life = merge({xp: 0, job: to.job, robe: "default"}, get(lives, to.id, {}))
      transAt = T
      lives = set(lives, was, {xp: xp, job: job, robe: robe})
      xp = life.xp
      job = life.job
      robe = life.robe
      if was == "druid" { spirit = mp } else if was == "knight" { stamina = mp } else { mana = mp }
      mp = to.id == "druid" ? spirit : to.id == "knight" ? stamina : mana
      // whose purse is in hand: theirs, the druid's, the Knight's
      let into = to.id == "druid" || to.id == "knight" ? to.id : ""
      let mine = was == "druid" || was == "knight" ? was : ""
      let inHand = {gil: gil, ethers: ethers, herbs: herbs, phoenix: phoenix}
      if mine != into {
        // out of the Knight's first, back to the one he put away; then theirs and the druid's change hands; then into the Knight's
        let h1 = mine == "knight" ? kpurse : inHand
        let m1 = mine == "knight" ? kFrom : mine
        let k1 = mine == "knight" ? inHand : kpurse
        let cross = into != "knight" && m1 != into
        let h2 = cross ? purse : h1
        if cross { purse = h1 }
        let h3 = into == "knight" ? k1 : h2
        kpurse = into == "knight" ? h2 : k1
        if into == "knight" { kFrom = m1 }
        gil = h3.gil
        ethers = h3.ethers
        herbs = h3.herbs
        phoenix = h3.phoenix
        // today's quests begin again; what's limited a day stays used up
        daily = merge(daily, {base: merge(stats, {train: get(daily.base ?? {}, "train", 0), study: get(daily.base ?? {}, "study", 0)})})
      }
      medAt = 0
      workAt = 0
      cls = to.id
      dgPick = ""
      room = {id: "", at: T, until: -100}
      say = {at: T + 1, text: to.name, color: #ffe070}
      haptic()
    }
  }
''')
# tea and wishes give no Stamina
rep('mp = isDruid ? min(maxMp, mpNow + 12) : maxMp','mp = isKnight ? mpNow : isDruid ? min(maxMp, mpNow + 12) : maxMp')
rep('            mp = maxMp\n            gil = gil + 20','            if !isKnight { mp = maxMp }\n            gil = gil + 20')
# the class change goes through become
i=t.index('                      // he puts this life away as it is'); j=t.index('                      close()\n',i)
t=t[:i]+'                      become = c.id\n'+t[j:]
# ======== drawing him
def knight(ind):
    L='''if isKnight {
  // a plume, the visor's edge, the shield, the sword
  let ks = T >= swing.at && T - swing.at < 0.35 ? (T - swing.at) / 0.35 : -1
  path([[11 * mpx, headY - pop + 5 * mpx], [9 * mpx, headY - pop - 2 * mpx], [4 * mpx, headY - pop + 1 * mpx], [8 * mpx, headY - pop + 4 * mpx]], closed: true, fill: #c83038)
  rect(6 * mpx, headY - pop + 11.6 * mpx, 12 * mpx, 1.6 * mpx, fill: #e8eef8)
  if kSh > 0 {
    path([[1 * mpx, bodyY + 3 * mpx], [8 * mpx, bodyY + 3 * mpx], [8 * mpx, bodyY + 8 * mpx], [4.5 * mpx, bodyY + 12.5 * mpx], [1 * mpx, bodyY + 8 * mpx]], closed: true, fill: kSh == 2 ? #3a5ab0 : #8a5a2e, stroke: #e8d090, width: 1.2)
  }
  rotate(ks >= 0 ? lerp(-50, 100, ks) : 0, 20 * mpx, bodyY + 7 * mpx) {
    let bc = kEl != "" ? elCol[kEl] : ksword == "kn-mythril" ? #a8e8ff : #d8dce8
    rect(19.2 * mpx, bodyY - 7 * mpx, 1.8 * mpx, 12 * mpx, fill: kdur.sword <= 0 ? #6a5a50 : bc)
    rect(17.6 * mpx, bodyY + 5 * mpx, 5 * mpx, 1.3 * mpx, fill: #c8a040)
    rect(19.4 * mpx, bodyY + 6.2 * mpx, 1.4 * mpx, 3 * mpx, fill: #5a3420)
  }
}
'''
    return ''.join(ind+l+'\n' for l in L.rstrip('\n').split('\n'))
pat=re.compile(r'( +)if job == "sage" \{\n +circle\(11\.5 \* mpx, headY - pop - 2')
ms=list(pat.finditer(t)); assert len(ms)==2,len(ms)
for m in reversed(ms): t=t[:m.start()]+knight(m.group(1))+t[m.start():]
rep('        sprite(wild ? (floor(T * 6)','        sprite(isKnight ? pantherArt : wild ? (floor(T * 6)')
rep('palette: wild ? {k: #2a1a10, W: #8a5a30','palette: isKnight ? {k: #1a1626, y: #ffe040} : wild ? {k: #2a1a10, W: #8a5a30')
# hearts by halves
rep('text("${av.hp}/${av.maxHp}"','text("${ceil(av.hp * 2) / 2}/${av.maxHp}"')
rep('H: i < av.hp ? #ffd0dc : #6a5060, h: i < av.hp ? #ff4a6a : #3a2a34})','H: i < av.hp ? #ffd0dc : #6a5060, h: i + 0.5 < av.hp ? #ff4a6a : i < av.hp ? #8a3a58 : #3a2a34})')
# hud: gear and skills in place of the vials
rep('      for k in range(isDruid ? 1 : 3) {','''      if isKnight {
        for k in range(3) {
          if kHas[k] {
            let kd = get(kdur, kParts[k], 100)
            rect(fx + 3, 25 + k * 7, 26, 4, radius: 1, fill: #26264e)
            rect(fx + 3, 25 + k * 7, 26 * kd / 100, 4, radius: 1, fill: kd <= 0 ? #ff4a4a : kd < 30 ? #ff8a4a : [#d8dce8, #8ab8ff, #c8a878][k])
          }
        }
        rect(fx + 33, 26, 10, 6, radius: 2, fill: whet > 0 ? #a8b0c0 : #4a5a6a)
        text("${whet}", fx + 38, 41, size: 9, color: whet > 0 ? #f8f8ff : #8a90b8, align: center, font: pixfont)
        for k, i in kSkills {
          let ky = fx + 60 + i * 28
          let kok = mpNow >= (k == "kn-bash" ? 3 : 5)
          circle(ky, 35, 11, fill: alpha(#000020, 0.55), stroke: kok ? #ffe070 : #5a6078, width: 1.5)
          if k == "kn-bash" {
            path([[ky - 5, 30], [ky + 5, 30], [ky + 5, 35], [ky, 41], [ky - 5, 35]], closed: true, fill: kok ? #8ab8ff : #5a6078)
          } else {
            circle(ky, 35, 6, stroke: kok ? #ffe070 : #5a6078, width: 2)
            line(ky - 7, 41, ky + 7, 29, stroke: kok ? #f8f8ff : #5a6078, width: 2)
          }
        }
      }
      for k in range(isKnight ? 0 : isDruid ? 1 : 3) {''')
rep('text(isDruid ? str.spLabel : str.mpLabel, rx','text(isKnight ? str.stLabel : isDruid ? str.spLabel : str.mpLabel, rx')
rep('[isDruid ? str.spLabel : str.mpLabel, str.mpOf','[isKnight ? str.stLabel : isDruid ? str.spLabel : str.mpLabel, str.mpOf')
rep('text(isDruid ? str.rebornDruid :','text(isKnight ? str.rebornKnight : isDruid ? str.rebornDruid :')
# status: the gear, and the way in
before('      if tab == "status" && isDruid && !outThere {','''      if tab == "status" && isKnight {
        Column {
          gap: 8
          padding: 14
          background: linear(0, 0, 0, 1, [#4a5468, #2a3040, #161a26])
          border: 2
          borderColor: #d8e0ec
          radius: 6
          Text { text: str.kTitle; font: pixfont; fontSize: 14; color: #ffe070 }
          for k in range(3).filter(k => kHas[k]) {
            Text { text: "${str.kDur[k]} ${ceil(get(kdur, kParts[k], 100))}"; font: pixfont; fontSize: 12; color: get(kdur, kParts[k], 100) <= 0 ? #ff8a7a : #f8f8ff }
            Progress { value: get(kdur, kParts[k], 100); max: 100; color: get(kdur, kParts[k], 100) < 30 ? #ff8a4a : #8ab8ff; track: #0a1020 }
          }
          Button {
            text: outThere ? str.homeFirst : kCost > 0 ? str.kRepair(kCost) : str.kWhole
            color: !outThere && kCost > 0 && gil >= kCost ? #ffe070 : #8a90b8
            onTap: kAsk = "repair"
          }
          if whet > 0 && kCost > 0 { Button { text: str.kWhet(whet); color: #8ae0ff; onTap: kAsk = "whet" } }
          Text { text: str.kWorkHint; font: pixfont; fontSize: 11; color: #c4ccf4 }
          Button {
            text: outThere ? str.homeFirst : workAt > 0 ? str.kWorking : str.kWork
            color: !outThere && workAt == 0 && mpNow < maxMp ? #ffe070 : #8a90b8
            onTap: kAsk = "work"
          }
        }
      }
      if tab == "status" && indexOf(dtro, "nameless") >= 0 && indexOf(owned, "knight") < 0 {
        Column {
          gap: 8
          padding: 14
          background: linear(0, 0, 0, 1, [#4a5468, #2a3040, #161a26])
          border: 2
          borderColor: #d8e0ec
          radius: 6
          Text { text: str.kOpen; font: pixfont; fontSize: 14; color: #ffe070 }
          Text { text: str.kOpenText; font: pixfont; fontSize: 11; color: #d8e0ec }
          if isDruid && level >= 25 {
            Button {
              text: outThere ? str.homeFirst : str.kGo
              color: #ffe070
              onTap: {
                if !outThere {
                  owned = owned + ["knight", "kn-iron"]
                  become = "knight"
                  rebirthAt = T
                  close()
                }
              }
            }
          }
        }
      }
''')
# the training ground at home: where he works out
before('      } else if roomy && isArcher && canGo && wardenReady','''      } else if isKnight && roomy && workAt == 0 && (canGo || mode == "dance" || mode == "sleep") && abs(x - rugCX) < 12 * mpx && abs(y - circY) < 6 * mpx {
        kAsk = "work"
''')
open('w90.owl','w').write(t)
