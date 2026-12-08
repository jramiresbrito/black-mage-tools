import sys
p = sys.argv[1]
s = open(p).read()

def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        raise SystemExit(f"anchor count {c} != {n}: {old[:80]!r}")
    s = s.replace(old, new)

rep('''      outOfHerbs: "out of herbs…"
''', '''      outOfHerbs: "out of herbs…"
      rackFull: "the rack is full"
      studied: "+5 XP"
      studyDone: "read it all today"
      fishGot: g => "a fish! +${g} G"
      koi: "a golden koi! +40 G"
      fishAway: "it got away…"
''')

# what he's paid for: a brew, a catch, a read, each once
rep('''  state paid = -1
''', '''  state paid = -1
  state brewPaid = -100
  state fishPaid = -100
  state studyPaid = -100
''')

# a tap's walk can end in a brew or a read, as it could in fishing
rep('''  let doing = mode == "go" && go.fish == true && gPhase == 1 ? "fish" : mode == "free" && at >= 0 ? act : ""
  let atD = mode == "go" && go.fish == true ? T - go.at - gDur : at''',
    '''  let doing = mode == "go" && go.fish == true && gPhase == 1 ? "fish" : mode == "go" && go.brew == true && gPhase == 1 ? "brew" : mode == "go" && go.study == true && gPhase == 1 ? "read" : mode == "free" && at >= 0 ? act : ""
  let atD = mode == "go" && (go.fish == true || go.brew == true || go.study == true) ? T - go.at - gDur : at''')

# the brew's stirring and puff follow the brew's own clock
rep('''        if brewing && at > 0.4 && at < 4.6 {''', '''        if brewing && atD > 0.4 && atD < 4.6 {''')
rep('''        if brewing && at > 4.6 && at < 6.2 {
          let pp = (at - 4.6) / 1.6''', '''        if brewing && atD > 4.6 && atD < 6.2 {
          let pp = (atD - 4.6) / 1.6''')
rep('''          if at < 5.6 {
            text(str.poof''', '''          if atD < 5.6 {
            text(str.poof''')

# payouts
rep('''  every 1s {
    if doing == "brew" && at > 4.6 && paid != slot {''', '''  every 1s {
    // a brew he was sent to, a catch, a read
    if doing == "brew" && mode == "go" && atD > 4.6 && brewPaid != go.at {
      brewPaid = go.at
      if ethers < 3 && herbs > 0 {
        ethers = ethers + 1
        herbs = herbs - 1
        stats = set(stats, "brew", get(stats, "brew", 0) + 1)
      }
    }
    if doing == "fish" && mode == "go" && atD > 6.2 && fishPaid != go.at {
      fishPaid = go.at
      let fr = random()
      if fr < 0.08 {
        gil = gil + 40
        stats = set(stats, "fish", get(stats, "fish", 0) + 1)
        say = {at: T, text: str.koi, color: #ffe070}
      } else if fr < 0.88 {
        let fg = 3 + floor(random() * 6)
        gil = gil + fg
        stats = set(stats, "fish", get(stats, "fish", 0) + 1)
        say = {at: T, text: str.fishGot(fg), color: #8ad8ff}
      } else {
        say = {at: T, text: str.fishAway, color: #c4ccf4}
      }
    }
    if doing == "read" && mode == "go" && go.study == true && atD > 4 && studyPaid != go.at {
      studyPaid = go.at
      if get(stats, "study", 0) - get(daily.base ?? {}, "study", 0) < 3 || daily.d != today {
        xp = xp + 5
        stats = set(stats, "study", get(stats, "study", 0) + 1)
        say = {at: T, text: str.studied, color: #ffe070}
      } else {
        say = {at: T, text: str.studyDone, color: #c4ccf4}
      }
    }
    if doing == "brew" && mode == "free" && at > 4.6 && paid != slot {''')

# taps: the cauldron, the bookshelf, the trophy cabinet
rep('''      } else if any(shardSpots, s => x >= s.x - 8 && x <= s.x + shardW + 8 && y >= s.y - 8 && y <= s.y + shardH + 8) {''',
    '''      } else if roomy && (mode == "free" || mode == "go") && x >= potX - potR - 4 && x <= potX + potR + 4 && y >= potY - potR - 8 && y <= potY + potR + 6 {
        // the cauldron: he brews an Ether now, if there's an herb and room
        if ethers >= 3 {
          say = {at: T, text: str.rackFull, color: #c4ccf4}
        } else if herbs <= 0 {
          say = {at: T, text: str.outOfHerbs, color: #c4ccf4}
        } else {
          go = {at: T, fx: mageX, fy: mageY, tx: brewX, ty: brewY, hold: 6.6, brew: true}
          haptic()
        }
      } else if roomy && (mode == "free" || mode == "go") && x >= shelfX && x <= shelfX + shelfW && y >= shelfY && y <= shelfY + shelfH {
        // the bookshelf: he takes a book to his desk and studies
        go = {at: T, fx: mageX, fy: mageY, tx: readX, ty: readY, hold: 6, study: true}
        haptic()
      } else if roomy && tcX1 - tcX0 > 16 * mpx && x >= tcX0 && x <= tcX1 && y >= topW - 20 * mpx && y <= topW + 3 * mpx {
        // the trophy cabinet: the quests and deeds
        tab = "quest"
        screen()
      } else if any(shardSpots, s => x >= s.x - 8 && x <= s.x + shardW + 8 && y >= s.y - 8 && y <= s.y + shardH + 8) {''')

open(p, 'w').write(s)
print("ok")
