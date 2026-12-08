import sys
p = sys.argv[1]
s = open(p).read()

def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        raise SystemExit(f"anchor count {c} != {n}: {old[:80]!r}")
    s = s.replace(old, new)

# stars and moon only on a clear night
rep('''        if nightSky {
          for k in range(40) {''', '''        if nightSky && clearSky {
          for k in range(40) {''')
rep('''          if nightSky {
            for k in range(8) {''', '''          if nightSky && clearSky {
            for k in range(8) {''')

# version
rep('''version: "5.5.1";''', '''version: "6.0";''')

# what's new
rep('''      n55: "All-day events''', '''      n60a: "Past the Shrine: the Clockwork Spire (LV 12), the Void Rift (LV 15) and the Crystal Throne (LV 18). An Iron Golem that guards, a Void Wyrm that blinks about, and Chaos, which wakes at half its HP."
      n60b: "A Quest tab: three daily quests, deeds to work toward, and a map to pick where the door leads. Tap the trophy cabinet to open it."
      n60c: "New in the shop: Cure (tap a heart out there to heal it), a Ribbon, a Mythril staff and the Firaga tome."
      n60d: "A trapdoor down to the cellar: an alchemy table for a Phoenix Down, a training dummy and an old chest. The round window leads up to the roof: a telescope for clear nights, shooting stars to wish on, and the star chart."
      n60e: "Tap the cauldron to brew, the bookshelf to study, and the pool to fish for real: a catch pays Gil."
      d5dec: "5 Dec 2026"
      n55: "All-day events''')
rep('''  let news = [
''', '''  let news = [
    {v: "6.0", date: str.d5dec, items: [
      str.n60a,
      str.n60b,
      str.n60c,
      str.n60d,
      str.n60e
    ]},
''')

# the lore on the Status page and what he notices in Config
rep('''New dungeons open at levels 6 and 9, each corridor has a locked gate (find its key), spike traps and a side chest.''',
    '''New dungeons open at levels 6, 9, 12, 15 and 18, each corridor has a locked gate (find its key), spike traps and a side chest; the map in the Quest tab picks which one the door leads to. The Iron Golem guards between its slams, so Fire then does nothing; the Void Wyrm blinks to a new spot after each throw and throws three; Chaos wakes at half its HP. Cure heals a heart for 8 MP: tap the hearts. A Phoenix Down from the cellar gets him up again once if he'd faint.''')
rep('''Tap the pool at home and he goes fishing.''', '''Tap the pool at home and he goes fishing, and a catch pays a little Gil. Tap the cauldron to brew an Ether, the bookshelf to study (5 XP, three times a day), the trophy cabinet for the Quest tab. The trapdoor leads down to the cellar (an alchemy table that makes a Phoenix Down from four herbs, a training dummy worth a point of XP a hit, and a chest with something new each day); the round window up to the roof (a telescope that finds a new star on a clear night, shooting stars to wish on, and the star chart).''')

open(p, 'w').write(s)
print("ok")
