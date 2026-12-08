import sys, re
p = sys.argv[1]; s = open(p).read()
def rep(o, n, c=1):
    global s
    assert s.count(o) == c, (s.count(o), o[:150])
    s = s.replace(o, n)
def after(anchor, n): rep(anchor, anchor + n)
def before(anchor, n): rep(anchor, n + anchor)

# ---- text -----------------------------------------------------------------------
after('      groveWorld: "touch the World Tree"\n', '''      classDruid: "Druid"
      druidJob: "Druid"
      shamanJob: "Shaman"
      callerJob: "Beastcaller"
      elderJob: "Primal Elder"
      jobDruid: "DRUID"
      jobShaman: "SHAMAN"
      jobCaller: "BEASTCALLER"
      jobElder: "PRIMAL ELDER"
      bGolemN: "Rock Golem"
      bTurtle: "Turtle"
      bHippo: "Hippo"
      bFire: "Fire Elemental"
      bLion: "Thunder Lion"
      bEagle: "Eagle"
      bWolf: "Wolf"
      bUnicorn: "Unicorn"
      elRock: "Neutral"
      elGrass: "Grass"
      elWater: "Water"
      elWind: "Wind"
      elDark: "Dark"
      spLabel: "SP"
      needSpirit: "Not enough Spirit!"
      beastBack: "Rest now"
      transPurse: "The Druid keeps a purse of his own, and changing to or from him starts the day's quests over."
      beastFades: "The spirit fades…"
      beastFreed: n => "${n} is freed!"
      focusBoss: "On the boss!"
      focusFoe: "On the monster!"
      howlGo: "Howl!"
      howlOn: "They're roused already"
      medStart: "He meditates…"
      medBroken: "His focus breaks"
      medUp: n => "Nirvana ${n}"
      nirvanaLost: "His calm is shaken"
      elderWon: "The Primal Elder!"
      dunNameless: "The Silent Hollow"
      bossNameless: "The Nameless Beast"
      namelessTakes: e => "It turns ${e}!"
      namelessFall: "It has a name again"
      itemDusk: "Dusk robe"
      itemBirch: "Birch robe"
      itemEmber: "Ember robe"
      robeDruid: "Moss robe"
      itemEaglet: "Eaglet companion"
      itemIncense: "Incense: the next level of Nirvana in 4 minutes"
      incStock: (p, n) => "${p} G · you have ${n}"
      itemTotem: "Totem: beasts hit harder"
      itemAntlers: "Antler crown: +1 heart"
      itemDrum: "Spirit drum: beasts drain less Spirit"
      itemMend: "Mend: tap the hearts out there, 8 Spirit"
      itemBeads: "Prayer beads: Nirvana in 6 minutes a level"
      itemHeartwood: "Heartwood: +20 Spirit"
      itemHowl: "Howl: the beasts' next hit does triple, 15 Spirit"
      recBeast: "Beasts hit for"
      circleTitle: "the Spirit Circle"
      circleNirvana: n => "Nirvana ${n} of 5"
      circleSpirit: (a, b) => "Spirit ${a}/${b}"
      circleLeft: m => m <= 1 ? "next level in a minute" : "next level in ${m} min"
      circleHow: "Spirit comes only from meditating. Leave him be: tapping him or sending him off ends it."
      circleIncense: n => "Incense ${n}: one burns each time he begins"
      medGo: "meditate"
      medStop: "stop"
      beastLocked: d => "free it: ${d}"
      elderTrial: "the Primal Elder"
      elderRow: (b, q, n) => "Bosses ${b}/7 · dailies ${q}/10 · full Nirvana ${n}/7"
      elderShop: ok => ok ? "Shop: all bought" : "Shop: not all bought yet"
      elderGo: "become the Primal Elder"
      duoTitle: "two lives, one crystal"
      duoText: "The Hollow King is gone, and something wild calls from past it. Prove both lives first."
      duoTro: (a, b) => "Trophies: mage ${a}/10, archer ${b}/10"
      duoLv: (a, b) => "Levels: mage ${a}/25, archer ${b}/25"
      duoTrial: "Then, in one day and unhurt: beat Chaos as the Astral Sage and as the Sylvan Warden."
      duoToday: (a, b) => "Today: Sage ${a ? "✓" : "–"}  Warden ${b ? "✓" : "–"}"
      duoGo: "Be reborn as a Druid"
      duoHalf: "One life proven…"
      duoWon: "Two lives, one crystal!"
      rebornDruid: "the Druid"
      n80a: "A third class: the Druid. He never strikes a blow: the spirit beasts he summons fight for him, and take the hits. Tap one again to send it back and save Spirit."
      n80b: "His Spirit comes only from meditating in the Spirit Circle. Leave him at it, and Nirvana brings more Spirit and stronger beasts."
      n80c: "Each dungeon's boss frees a beast of its own element: a turtle, a hippo, a fire elemental, a lion, an eagle, a wolf and a unicorn."
      n80d: "To be one: beat the Hollow King, fill both trophy shelves, reach level 25 in both lives, and beat Chaos unhurt as both in a day."
''')
rep('version: "7.1"', 'version: "8.0"')
before('    {v: "7.1", date: str.d7dec,', '    {v: "8.0", date: str.d7dec, items: [str.n80a, str.n80b, str.n80c, str.n80d]},\n')

# ---- saved states ---------------------------------------------------------------
before('  // which arrows he shoots:', '''  // ---- the third life: the Druid. While he's one, mp is his Spirit; mana and
  // spirit keep the other's while he isn't
  state spirit = 24 persist
  state mana = 20 persist
  // the purse that isn't in hand: his while he's another class, theirs while he's the druid
  state purse = {gil: 0, ethers: 1, herbs: 2, phoenix: 0} persist
  state nirvana = 0 persist
  // when this level of Nirvana began, in Unix seconds (0: he isn't meditating), and whether incense burns
  state medAt = 0 persist
  state medInc = false persist
  state incense = 0 persist
  state dtro = [] persist
  // the trial of both lives: the day, and who has beaten Chaos unhurt on it
  state duo = {d: "", sage: false, warden: false} persist
  state duoWon = false persist
  // the beasts that are out: {id, el, x0, y0, x1, y1, at, hit, slot}, feet first; what they're after
  state pack = []
  state packTick = 0
  state focus = "boss"
  state burnTill = -100
  state elderCall = false
''')

# ---- sprites ----------------------------------------------------------------------
ART = {
'golemS': """....kkkkkkk.....
...kmmSSSmmk....
...kSeSSSeSk....
...kSSSSSSSk....
.kkkkSSsSSkkkk..
kSSskSSSSSkSSsk.
kSSskSmSSskSSsk.
kSSkSSSSSSSkSSk.
kSskkSSSSskkkSsk
.kk.kSSskSSk.kk.
....kSsk.kSsk...
....kkkk.kkkk...""",
'turtleS': """.......l........
......lLl.......
....kkkkkk......
..kkGGgGGGkk....
.kGGgGGGgGGGk...
.kGgGGGgGGgGkkk.
kGGGGgGGGGGkHHHk
kGgGGGgGGgGkHHek
kkkkkkkkkkkkHHHk
.kHHHHHHHHHHHkk.
.kHHk.kHHkkHHk..
.kkk..kkk.kkk...""",
'hippoS': """..kkkkkkkk.k.k..
.kBBBBBBBBkBkBk.
kBBBBBBBBBBBBBBk
kBBBBBBBBBBeBBBk
kBBBBBBBBBBBPPPk
kbBBBBBBBBBPPnPn
kbbBBBBBBBBPPPPP
.kbbbbbbbbkPPPPk
.kbbkkkbbbkwkwk.
.kbbk.kbbk......
.kkkk.kkkk......""",
'fireS': """.....R..........
...R.RR...R.....
...RRRRR.RR.....
..RROORRRRR.....
..ROOOOORRRR....
.RROYYOOOORR....
.ROYkYYYkOORR...
RROYkWWWkYOOR...
RROYYWWWWYOORR..
.ROOYWkkWYOORR..
.RROOYYYYOOOR...
..RROOOOOORR....
....RRRRRR......""",
'lionS': """........MMMMM...
.......MMMMMMM..
M.....MMYYYYYMM.
YM....MYYeYYeYM.
.Y....MYYYYYYYM.
.YkkkkMMYYkkYMM.
..YYYYYMMYYYMM..
..YYYYYYMMMMM...
..YYYYYYYYYY....
..YykkkkyYYk....
..Yyk..kYyk.....
..kkk..kkk......""",
'eagleA': """kk............kk
kWWk........kWWk
.kWWWk.kkk.kWWWk
.kWWWWkHHHkWWWk.
..kWWWkHeHyykk..
..kWWWWHHHyWk...
...kWWWWWWWWk...
....kWWWWWWk....
.....kwWWwk.....
......kwwk......
.....y.kk.y.....""",
'eagleB': """................
................
.......kkk......
......kHHHk.....
..kkkkkHeHyykk..
.kWWWWWHHHyWWWk.
kWWWWWWWWWWWWWWk
kWWkkWWWWWWkkWWk
kWk..kwWWwk..kWk
kk....kwwk....kk
.....y.kk.y.....""",
'wolfS': """..........k..k..
.........kDkkDk.
d........kDDDDk.
dD......kDDDeDDk
.dDkkkkkDDDDDDDD
..DDDDDDDDDDDkk.
..DDDDDDDDDDk...
..dDDDDDDDDd....
..dDdkkkdDDd....
..dDk...kDd.....
..dd....kdd.....""",
'unicornS': """............Y...
...........Y....
........PPkWk...
.......PPWWWWk..
p......PWWWeWWk.
PP....PPWWWkWWk.
.PkkkkPWWWk.kk..
.PWWWWWWWWk.....
..WWWWWWWWk.....
..WWkkkkWWk.....
..WWk..kWWk.....
..kkk..kkk......""",
'treantS': """....GGGGG....
..GGGLGGGGG..
.GGLGGGGLGGG.
.GGGGGGGGGGG.
..GGBBBBBGG..
....BeBeB....
.bb.BBBBB.bb.
..bbBbbbBbb..
....BBBBB....
....BB.BB....
...BBB.BBB..."""}
out = '  // ---- the spirit beasts, and the little treant -------------------------------\n'
for n, a in ART.items():
    rows = a.split('\n'); w = max(map(len, rows))
    out += f'  let {n} = [\n' + ',\n'.join('    "' + r.ljust(w, '.') + '"' for r in rows) + '\n  ]\n'
before('  let falconA = [\n', out)

# ---- the class --------------------------------------------------------------------
rep('let hasMoogle = cls == "archer" ?', 'let hasMoogle = cls == "druid" ? indexOf(owned, "eaglet") >= 0 : cls == "archer" ?')
rep('(indexOf(owned, "bracer") >= 0 ? 1 : 0) : (indexOf', '(indexOf(owned, "bracer") >= 0 ? 1 : 0) : cls == "druid" ? (indexOf(owned, "antlers") >= 0 ? 1 : 0) : (indexOf')
after('needs: "archer", trophies: ["warden", "blight"]}', ',\n    {id: "druid", name: str.classDruid, job: "druid", needs: "druid", trophies: ["elder", "nameless"]}')
rep('(cls == "archer" ? atro : trophies)', '(cls == "archer" ? atro : cls == "druid" ? dtro : trophies)')
for d, w, r in (('ruins','fire','water'),('caves','grass','bolt'),('keep','water','fire'),('shrine','grass','water'),('tower','bolt','dark'),('rift','wind','dark'),('throne','dark','fire')):
    a = s.index('  let dungeons = ['); k = s.index('{id: "%s", ' % d, a) + len('{id: "%s", ' % d)
    s = s[:k] + 'dw: "%s", dr: "%s", ' % (w, r) + s[k:]
m = re.search(r'    \{id: "blight", needs: "warden"[^\n]*\}\n  \]', s)
s = s[:m.end() - 4] + ',\n    {id: "nameless", needs: "elder", who: "druid", name: str.dunNameless, boss: str.bossNameless, kind: "nameless", hp: 5.2, wind: 0.75, lv: 20, f1: #1c2438, f2: #242e46, w: #121828, b1: #e8f0ff, b2: #6a7ab0, b3: #1a2040, fl: [#8aa0e8, #e0e8ff, #3a4a8a], sh: #c8d4ff}\n  ]' + s[m.end():]
rep('let maxMp = cls == "archer" ?', 'let maxMp = cls == "druid" ? 22 + level * 2 + nirvana * 14 + (indexOf(owned, "heartwood") >= 0 ? 20 : 0) + (job == "elder" ? 20 : 0) : cls == "archer" ?')
rep('let hasCure = cls == "mage" && indexOf(owned, "cure") >= 0', 'let hasCure = cls == "mage" && indexOf(owned, "cure") >= 0 || cls == "druid" && indexOf(owned, "mend") >= 0')
after('  let isArcher = cls == "archer"\n', '''  let isDruid = cls == "druid"
  // the two who live outdoors
  let wild = isArcher || isDruid
''')
rep('holy: #fff6d0, "*": #8a90b8}', 'holy: #fff6d0, rock: #a8a090, grass: #7ad85a, water: #4a9aff, wind: #b8f0e0, dark: #a86ae0, "*": #8a90b8}')
rep('holy: str.elHoly}\n', 'holy: str.elHoly, rock: str.elRock, grass: str.elGrass, water: str.elWater, wind: str.elWind, dark: str.elDark}\n')
rep('let bWeak = bossKind == "blight"', '''let dRes = bossKind == "nameless" ? av.nEl ?? "rock" : dg.dr ?? ""
  // the Nameless Beast wears your beast's element: what beats that is what beats it
  let foil = {rock: "water", grass: "fire", fire: "water", water: "grass", bolt: "rock", wind: "bolt", dark: "holy", holy: "dark"}
  let dWeak = bossKind == "nameless" ? get(foil, dRes, "") : dg.dw ?? ""
  let bWeak = isDruid ? dWeak : bossKind == "blight"''')
rep('  let mpRate = charging ?', '  let mpRate = isDruid ? 0 : charging ?')
after('  let mpNow = min(mp, maxMp)\n', '''  let needText = isDruid ? str.needSpirit : str.needMp
  // ---- the druid ---------------------------------------------------------------
  // his beasts: the golem is his from the start, each other freed by a dungeon's boss
  let beasts = [
    {id: "golem", el: "rock", dg: "", cost: 6, name: str.bGolemN, art: golemS, pal: {k: #2a2620, S: #a8a090, s: #78705f, e: #ffd060, m: #6a9a4a}},
    {id: "turtle", el: "grass", dg: "ruins", cost: 10, name: str.bTurtle, art: turtleS, pal: {k: #1a2a14, G: #4a9a3a, g: #2e6a26, H: #a8c878, e: #14200e, l: #7ad85a, L: #b8f08a}},
    {id: "hippo", el: "water", dg: "caves", cost: 10, name: str.bHippo, art: hippoS, pal: {k: #1a2238, B: #6a8ac0, b: #4a6698, P: #a8bce0, e: #0a1020, n: #3a4a70, w: #ffffff}},
    {id: "fire", el: "fire", dg: "keep", cost: 10, name: str.bFire, art: fireS, pal: {R: #d83a14, O: #ff7a1a, Y: #ffc040, W: #fff4c0, k: #4a0a04}},
    {id: "lion", el: "bolt", dg: "shrine", cost: 10, name: str.bLion, art: lionS, pal: {k: #4a3008, Y: #ffd860, y: #d8a830, M: #b86a1a, e: #2a1a04}},
    {id: "eagle", el: "wind", dg: "tower", cost: 10, name: str.bEagle, art: eagleA, pal: {k: #2a1a10, W: #8a6a4a, w: #5a4430, H: #f8f4e8, e: #1a1008, y: #ffb020}},
    {id: "wolf", el: "dark", dg: "rift", cost: 10, name: str.bWolf, art: wolfS, pal: {k: #20143a, D: #8a72c0, d: #5c4890, e: #ff5a7a}},
    {id: "unicorn", el: "holy", dg: "throne", cost: 10, name: str.bUnicorn, art: unicornS, pal: {k: #8a80a8, W: #ffffff, P: #f0a0d8, p: #d880c0, Y: #ffe070, e: #4a3a6a}}
  ]
  let freed = beasts.filter(b => b.dg == "" || indexOf(dtro, b.dg) >= 0)
  // how hard they hit, by his Nirvana and level (bosses grow with it too); what one out takes a second
  let beastDmg = 1 + nirvana * 0.35 + level * 0.04 + (indexOf(owned, "totem") >= 0 ? 1 : 0) + (job == "elder" ? 1 : 0)
  let beastDrain = indexOf(owned, "drum") >= 0 ? 0.7 : 1
  // their buttons, in a row
  let bbX = hudTall ? fx + 14 : fx + 66
  let bbY = hudTall ? 60 : 36
  let hasHowl = isDruid && indexOf(owned, "howl") >= 0
  let bbN = len(freed) + (hasHowl ? 1 : 0)
  let bbStep = min(28, (W - wall - 14 - bbX) / max(bbN - 1, 1))
  // where the ones out are now, their feet
  let packPos = pack.map(b => {x: lerp(b.x0, b.x1, clamp(T - b.at, 0, 1)), y: lerp(b.y0, b.y1, clamp(T - b.at, 0, 1))})
  // meditating: the seconds a level takes, and this one
  let medSecs = indexOf(owned, "beads") >= 0 ? 360 : 480
  let medNeed = medInc ? 240 : medSecs
  let medK = medAt > 0 ? clamp((nowS - medAt) / medNeed, 0, 1) : 0
''')
# monsters go for the beast, when there's one
m = re.search(r'  let chaseX = [^\n]*\n  let chaseY = [^\n]*\n', s); t = m.group(0)
t = t.replace('let chaseX = ', 'let chaseX = len(packPos) > 0 ? packPos[0].x - foeW / 2 : ').replace('let chaseY = ', 'let chaseY = len(packPos) > 0 ? packPos[0].y - foeH : ')
s = s[:m.start()] + '  let preyX = len(packPos) > 0 ? packPos[0].x : advPX + sprW / 2\n  let preyY = len(packPos) > 0 ? packPos[0].y - 8 * mpx : advPY + sprH * 0.6\n' + t + s[m.end():]
rep('sqrt(pow(foePX + foeW / 2 - advPX - sprW / 2, 2) + pow(foePY + foeH / 2 - advPY - sprH * 0.6, 2)) < 13 * mpx', 'sqrt(pow(foePX + foeW / 2 - preyX, 2) + pow(foePY + foeH / 2 - preyY, 2)) < 13 * mpx')
rep('''  when foeTouch {
    if adv.shield''', '''  when foeTouch {
    if len(pack) > 0 && !adv.fainted {
      // a beast takes it, at a cost in Spirit, deals 1 and throws the monster back
      let dir = foePX + foeW / 2 >= preyX ? 1 : -1
      let nx = preyX - foeW / 2 + dir * 24 * mpx
      mp = max(0, mpNow - (pack[0].id == "golem" ? 1 : 3))
      adv = merge(adv, {pkAt: T})
      if fv.hp <= 1 {
        foe = merge(foe, {hp: 0, slain: true, deadAt: T, x: foePX, y: foePY})
      } else {
        foe = merge(foe, {hp: fv.hp - 1, hitAt: T, sx: nx, sy: foeLY, tx: nx, ty: foeLY, sat: T})
      }
    } else if adv.shield''')

# ---- looks
rep('  let jobPal = ', '  let jobPal = job == "druid" ? {H: #3a5a72, h: #2c465a, d: #182a38, f: #e8c8a0, e: #1a2430, R: #34506a, r: #6a9ab0, B: #1c3044, y: #e0d0a0, g: #8a6a4a} : job == "shaman" ? {H: #7a3a2a, h: #5a2a20, d: #341410, f: #d8a878, e: #2a1408, R: #6a3426, r: #c87a4a, B: #3a1a12, y: #f0d080, g: #6a4426} : job == "caller" ? {H: #7a6248, h: #5c4834, d: #362a1c, f: #e8c8a0, e: #2a1a10, R: #5a4632, r: #a08660, B: #32261a, y: #d8b070, g: #6a4e30} : job == "elder" ? {H: #d8e8f0, h: #a8c4d4, d: #6a8aa0, f: #e8d0b0, e: #2a8ac0, R: #b8d4e4, r: #f0fcff, B: #5a86a0, y: #8af0e0, g: #8a7a60} : ')
rep('let robePal = job == "sage" || job == "warden" ?', 'let robePal = job == "sage" || job == "warden" || job == "elder" ?')
rep('{} : robe == "autumn"', '{} : robe == "dusk" ? {R: #5a3a78, r: #9a7ac8, B: #2e1c44} : robe == "birch" ? {R: #d8d0bc, r: #f8f4e4, B: #8a8068} : robe == "ember" ? {R: #a83a20, r: #f0843a, B: #5a1a0c} : robe == "autumn"')
rep('let head = isArcher ||', 'let head = wild ||')
s = s.replace('job == "white" || isArcher {', 'job == "white" || wild {')
s, n = re.subn(r'( *)if job == "sage" \{\n(?= *circle\(11\.5)', lambda m: m.group(1) + 'if isDruid {\n' + '\n'.join(m.group(1) + '  ' + l for l in '''// antlers, and a staff of living wood
let hy3 = headY - pop
for sd in [0, 1] {
  let ax3 = sd == 0 ? 7 * mpx : 15 * mpx
  let ad3 = sd == 0 ? -1 : 1
  path([[ax3, hy3 + 6 * mpx], [ax3 + ad3 * 3 * mpx, hy3 + 2 * mpx], [ax3 + ad3 * 3.5 * mpx, hy3 - 2.5 * mpx]], stroke: job == "elder" ? #8af0e0 : #e0cfa8, width: mpx * 1.1)
  line(ax3 + ad3 * 3 * mpx, hy3 + 2 * mpx, ax3 + ad3 * 6.5 * mpx, hy3 - 0.5 * mpx, stroke: job == "elder" ? #8af0e0 : #e0cfa8, width: mpx)
  line(ax3 + ad3 * 2 * mpx, hy3 + 3 * mpx, ax3 + ad3 * 0.6 * mpx, hy3 - 0.5 * mpx, stroke: job == "elder" ? #8af0e0 : #e0cfa8, width: mpx)
}
line(21.5 * mpx, bodyY + 14 * mpx, 22.5 * mpx, headY + 5 * mpx, stroke: #6a4a2a, width: mpx * 1.2)
circle(22.5 * mpx, headY + 3 * mpx, 2 * mpx, fill: #5ac88a)
circle(21 * mpx, headY + 5 * mpx, 1.3 * mpx, fill: #7ae0a8)
circle(24 * mpx, headY + 5 * mpx, 1.3 * mpx, fill: #3aa86a)'''.split('\n')) + '\n' + m.group(1) + '}\n' + m.group(0), s)
assert n == 2, n
rep('{black: str.jobBlack,', '{druid: str.jobDruid, shaman: str.jobShaman, caller: str.jobCaller, elder: str.jobElder, black: str.jobBlack,')
for a in ('let jobs = ', 'let robes = '):
    m = re.search('  ' + a + r'[^\n]*\n', s); t = m.group(0).replace('!isArcher)', 'cls == "mage")').rstrip('\n')
    t += (' + [{id: "druid", name: str.druidJob}, {id: "shaman", name: str.shamanJob}, {id: "caller", name: str.callerJob}, {id: "elder", name: str.elderJob}].filter(j => isDruid && indexOf(owned, j.id) >= 0)' if 'jobs' in a else ' + [{id: "default", name: str.robeDruid}, {id: "dusk", name: str.itemDusk}, {id: "birch", name: str.itemBirch}, {id: "ember", name: str.itemEmber}].filter(r => isDruid && (r.id == "default" || indexOf(owned, r.id) >= 0))') + '\n'
    s = s[:m.start()] + t + s[m.end():]
# the companion
m = re.search(r'        sprite\(isArcher \? \(floor\(T \* 6\)[^\n]*\n', s); t = m.group(0).replace('isArcher', 'wild').replace('mpx * (wild ? 1.1', 'mpx * (isDruid ? (indexOf(dtro, "tower") >= 0 ? 1.25 : 0.8) : wild ? 1.1')
s = s[:m.start()] + t + s[m.end():]

# ---- shop
before('  let shop = cls == "archer"', '''  let druidShop = [
    {id: "dusk", kind: "robe", name: str.itemDusk, price: 150},
    {id: "birch", kind: "robe", name: str.itemBirch, price: 220},
    {id: "ember", kind: "robe", name: str.itemEmber, price: 300},
    {id: "shaman", kind: "job", name: str.shamanJob, price: 450},
    {id: "caller", kind: "job", name: str.callerJob, price: 550},
    {id: "eaglet", kind: "pet", name: str.itemEaglet, price: 900},
    {id: "ether", kind: "item", name: str.itemEther, price: 60},
    {id: "incense", kind: "incense", name: str.itemIncense, price: 100},
    {id: "totem", kind: "gear", name: str.itemTotem, price: 200},
    {id: "antlers", kind: "gear", name: str.itemAntlers, price: 500},
    {id: "drum", kind: "gear", name: str.itemDrum, price: 750},
    {id: "mend", kind: "spell", name: str.itemMend, price: 900},
    {id: "beads", kind: "gear", name: str.itemBeads, price: 1200},
    {id: "heartwood", kind: "gear", name: str.itemHeartwood, price: 1500},
    {id: "howl", kind: "spell", name: str.itemHowl, price: 1800}
  ]
''')
rep('let shop = cls == "archer" ?', 'let shop = cls == "druid" ? druidShop : cls == "archer" ?')
rep('i.kind != "item" && i.kind != "stone")', 'i.kind != "item" && i.kind != "stone" && i.kind != "incense")')
rep(': it.kind == "item" ? str.itemStock', ': it.kind == "incense" ? str.incStock(it.price, incense) : it.kind == "item" ? str.itemStock')
rep('if it.kind == "item" { ethers', 'if it.kind == "incense" { incense = incense + 1 } else if it.kind == "item" { ethers')
rep('  let rebirthReady =', '''  // the Elder's trial: every dungeon's boss as a druid, the shop, ten dailies, full Nirvana seven times
  let drBosses = count(["ruins", "caves", "keep", "shrine", "tower", "rift", "throne"], d => indexOf(dtro, d) >= 0)
  let drQuests = get(stats, "ddaily", 0)
  let drFull = get(stats, "nirv", 0)
  let elderReady = isDruid && indexOf(owned, "elder") < 0 && drBosses >= 7 && shopAll && drQuests >= 10 && drFull >= 7
  // the way to the druid: both lives lived out, then the trial of both
  let mageLv = cls == "mage" ? level : floor(sqrt(get(get(lives, "mage", {}), "xp", 0) / levelXp)) + 1
  let archerLv = cls == "archer" ? level : floor(sqrt(get(get(lives, "archer", {}), "xp", 0) / levelXp)) + 1
  let duoOpen = indexOf(atro, "blight") >= 0 && indexOf(owned, "druid") < 0
  let duoGate = duoOpen && len(trophies) >= 10 && len(atro) >= 10 && mageLv >= 25 && archerLv >= 25
  let rebirthReady =''')

# ---- rules ---------------------------------------------------------------------------
rep('str.needMp, color', 'needText, color', s.count('str.needMp, color'))
rep('if gold && !isArcher && indexOf(trophies', 'if gold && isDruid && indexOf(dtro, "gold") < 0 { dtro = dtro + ["gold"] }\n    if gold && cls == "mage" && indexOf(trophies')
rep('''    if foe.adv == true { adv = merge(adv, {gil: adv.gil + foe.reward''', '''    // the wolf feeds his Spirit
    if any(pack, b => b.id == "wolf") { mp = min(maxMp, mpNow + 4) }
    if foe.adv == true { adv = merge(adv, {gil: adv.gil + foe.reward''')
rep('''    } else if indexOf(trophies, dg.id) < 0 {
      trophies = trophies + [dg.id]
    }
''', '''    } else if isDruid {
      let first = indexOf(dtro, dg.id) < 0
      if first { dtro = dtro + [dg.id] }
      let mine = beasts.filter(b => b.dg == dg.id)
      if first && len(mine) > 0 { say = {at: T + 1.2, text: str.beastFreed(mine[0].name), color: elCol[mine[0].el]} }
    } else if indexOf(trophies, dg.id) < 0 {
      trophies = trophies + [dg.id]
    }
    // Chaos beaten unhurt: half of the trial of both lives, if they're ready for it
    if duoGate && bossKind == "chaos" && adv.hurtAt < adv.at && (job == "sage" || job == "warden") {
      duo = merge(duo.d == today ? duo : {d: today, sage: false, warden: false}, job == "sage" ? {sage: true} : {warden: true})
      if duo.sage && duo.warden { duoWon = true }
    }
''')
rep('''    } else if bossKind == "chaos" {
      say = {at: T + 1.2, text: str.crystalWhole''', '''    } else if bossKind == "nameless" {
      say = {at: T + 1.2, text: str.namelessFall, color: #c8d4ff}
      creditsAt = T + 4
    } else if bossKind == "chaos" && duo.d == today && (duo.sage || duo.warden) && job != "elder" && !isDruid {
      say = {at: T + 1.2, text: duoWon ? str.duoWon : str.duoHalf, color: #ffe08a}
    } else if bossKind == "chaos" && !isDruid {
      say = {at: T + 1.2, text: str.crystalWhole''')
rep('bossKind == "eclipse" || bossKind == "blight"\n', 'bossKind == "eclipse" || bossKind == "blight" || bossKind == "nameless"\n')
before("  // ---- the grove's work, asked for at the tile or in Status\n", '''  // ---- the druid's beasts: once a second each moves, and strikes if it's there
  every 1s {
    if isDruid && mode == "adventure" && !adv.fainted && bossLive && bossKind == "nameless" && T - (adv.nAt ?? -100) >= 6 {
      // the Nameless Beast turns into what it faces
      let nel = len(pack) > 0 ? pack[0].el : "rock"
      if nel != (adv.nEl ?? "rock") { say = {at: T, text: str.namelessTakes(elName[nel]), color: elCol[nel]} }
      adv = merge(adv, {nEl: nel, nAt: T})
    }
    if isDruid && mode == "adventure" && !adv.fainted && len(pack) > 0 {
      packTick = packTick + 1
      let foeThere = foeLive && fv.adv == true && fT > 0.6
      let onBoss = bossLive && bIn >= 1 && (focus == "boss" || !foeThere)
      let onFoe = !onBoss && foeThere
      let aimX = onBoss ? bossCX - bossR * 1.15 : onFoe ? foePX + foeW / 2 : advPX + sprW / 2 + (flipBeast ? 20 : -20) * mpx
      let aimY = onBoss ? bossFloor + 6 * mpx : onFoe ? foePY + foeH : advPY + sprH
      let moved = pack.map(b => merge(b, {hit: (onBoss || onFoe) && (b.id == "eagle" || packTick % 2 == 0) && sqrt(pow(b.x1 - aimX, 2) + pow(b.y1 - b.slot * 12 * mpx - aimY, 2)) < 32 * mpx && !(onBoss && bGuard && b.id != "unicorn"), d: max(1, sqrt(pow(aimX - b.x1, 2) + pow(aimY + b.slot * 12 * mpx - b.y1, 2)))}))
      let hits = moved.filter(b => b.hit)
      let burn = T < burnTill && (onBoss && !bGuard || onFoe) ? beastDmg * 0.4 : 0
      let blow = sum(hits, b => beastDmg * (b.id == "eagle" ? 0.6 : 1) * (!onBoss ? 1 : b.el == dWeak ? 2.5 : b.el == dRes ? 0.5 : 1)) * (adv.howl == true ? 3 : 1) + burn
      if len(hits) > 0 {
        if adv.howl == true { adv = merge(adv, {howl: false}) }
        if any(hits, b => b.id == "fire") { burnTill = T + 3.5 }
        if onBoss && any(hits, b => b.el == dWeak) {
          say = {at: T, text: str.weakHit, color: elCol[dWeak]}
          stats = set(stats, "weak", get(stats, "weak", 0) + 1)
        } else if onBoss && any(hits, b => b.el == dRes) {
          say = {at: T, text: str.resisted, color: #8a90b8}
        }
        if onBoss && bWind && any(hits, b => b.id == "hippo") {
          adv = merge(adv, {bNext: T + 3})
          say = {at: T, text: str.interrupted, color: #8ae0ff}
        }
        if onBoss && any(hits, b => b.id == "lion") && random() < 0.35 { adv = merge(adv, {bNext: max(adv.bNext, T + 2.5), stAt: T}) }
      }
      if onBoss && blow > 0 {
        adv = merge(adv, {bHp: max(0, adv.bHp - blow), bHitAt: T})
      } else if onBoss && bGuard && packTick % 2 == 0 {
        adv = merge(adv, {gAt: T})
      } else if onFoe && blow > 0 {
        if fv.hp - blow <= 0 {
          foe = merge(foe, {hp: 0, slain: true, deadAt: T, x: foePX, y: foePY})
        } else {
          let push = any(hits, b => b.id == "hippo") ? 30 * mpx : 0
          foe = merge(foe, {hp: fv.hp - blow, hitAt: T, sx: foeLX + push, tx: foeLX + push, sy: foeLY, ty: foeLY, sat: T})
        }
      }
      if any(pack, b => b.id == "turtle") && packTick % 12 == 0 && adv.hp < adv.maxHp {
        adv = merge(adv, {hp: adv.hp + 1})
        say = {at: T, text: str.heart, color: #ffd0dc}
      }
      pack = moved.map(b => {id: b.id, el: b.el, slot: b.slot, hitAt: b.hit ? T : b.hitAt, left: aimX < b.x1 - 2 ? true : aimX > b.x1 + 2 ? false : b.left, at: T, x0: b.x1, y0: b.y1, x1: lerp(b.x1, aimX, min(1, (b.id == "eagle" ? 170 : 115) / b.d)), y1: lerp(b.y1, aimY + b.slot * 12 * mpx, min(1, (b.id == "eagle" ? 170 : 115) / b.d))})
      mp = max(0, mpNow - beastDrain * len(pack))
      if mp <= 0 {
        pack = []
        say = {at: T, text: str.beastFades, color: #c4ccf4}
      }
    }
    // ---- meditating: the levels gained since it began, on screen or off
    if isDruid && medAt > 0 && nowS - medAt >= medNeed {
      let over = nowS - medAt - medNeed
      let n = 1 + floor(over / medSecs)
      if nirvana < 5 && nirvana + n >= 5 { stats = set(stats, "nirv", get(stats, "nirv", 0) + 1) }
      nirvana = min(5, nirvana + n)
      mp = min(maxMp, mp + 30 * n)
      medInc = false
      medAt = nowS - over % medSecs
      say = {at: T, text: str.medUp(nirvana), color: #c8d4ff}
    }
  }
  // he reaches the stone and sits
  when isDruid && mode == "go" && go.med == true && gPhase >= 1 {
    go = {at: -100, fx: 0, fy: 0, tx: 0, ty: 0, hold: 0}
    medAt = nowS
    medInc = incense > 0
    if incense > 0 { incense = incense - 1 }
    say = {at: T, text: str.medStart, color: #c8d4ff}
  }
  // sent off or poked, he loses the level he was on
  when isDruid && medAt > 0 && (inGo && go.med != true || advPhase != "" || inRoom) {
    medAt = 0
    medInc = false
    say = {at: T + 0.2, text: str.medBroken, color: #c4ccf4}
  }
  // a hit of his own shakes a level of Nirvana loose
  when isDruid && adv.on && adv.hurtAt >= adv.at && T >= adv.hurtAt && T - adv.hurtAt < 0.5 {
    if nirvana > 0 {
      nirvana = nirvana - 1
      say = {at: T, text: str.nirvanaLost, color: #c4ccf4}
    }
  }
  when mode != "adventure" || adv.fainted {
    pack = []
    focus = "boss"
  }
  when elderCall {
    elderCall = false
    if elderReady {
      owned = owned + ["elder"]
      job = "elder"
      if indexOf(dtro, "elder") < 0 { dtro = dtro + ["elder"] }
      castAt = T
      say = {at: T, text: str.elderWon, color: #8af0e0}
      haptic()
    }
  }
''')
after('  let packPos = pack.map(b => {x: lerp(b.x0, b.x1, clamp(T - b.at, 0, 1)), y: lerp(b.y0, b.y1, clamp(T - b.at, 0, 1))})\n', '  let flipBeast = (av.mtx ?? 0) < (av.mx0 ?? 0)\n')
# meditating, he's where he meditates
rep(': music || bardHere ? "dance"', ': cls == "druid" && medAt > 0 ? "meditate" : music || bardHere ? "dance"')
# a friend's tea
rep('          mp = maxMp\n          blessed', '          mp = isDruid ? min(maxMp, mpNow + 12) : maxMp\n          blessed')
rep('if isArcher { stats = set(stats, "adaily", get(stats, "adaily", 0) + 1) }', 'if isArcher { stats = set(stats, "adaily", get(stats, "adaily", 0) + 1) }\n                      if isDruid { stats = set(stats, "ddaily", get(stats, "ddaily", 0) + 1) }')

# ---- changing class: Spirit and MP don't mix
rep('''                      cls = c.id
''', '''                      if cls == "druid" {
                        spirit = mp
                        mp = mana
                      } else if c.id == "druid" {
                        mana = mp
                        mp = spirit
                      }
                      if cls == "druid" || c.id == "druid" {
                        let held = purse
                        purse = {gil: gil, ethers: ethers, herbs: herbs, phoenix: phoenix}
                        gil = held.gil
                        ethers = held.ethers
                        herbs = held.herbs
                        phoenix = held.phoenix
                      }
                      medAt = 0
                      cls = c.id
''')

# ---- taps ------------------------------------------------------------------------------
HITFOE = 'tapX >= foePX - 12 && tapX <= foePX + foeW + 12 && y >= foePY - 12 && y <= foePY + foeH + 12 {'
rep('      } else if foeTap && ' + HITFOE, '''      } else if isDruid && mode == "adventure" && !adv.fainted && abs(y - bbY) <= 13 && x >= bbX - 13 && x < bbX - 13 + bbN * bbStep {
        // his beasts' buttons, then Howl
        let bi = floor((x - bbX + 13) / bbStep)
        if bi >= len(freed) {
          if adv.howl == true {
            say = {at: T, text: str.howlOn, color: #c4ccf4}
          } else if mpNow < mpCost.howl {
            say = {at: T, text: needText, color: #ff8a7a}
          } else {
            mp = mpNow - mpCost.howl
            adv = merge(adv, {howl: true})
            say = {at: T, text: str.howlGo, color: #ffe070}
            haptic()
          }
        } else {
          let b = freed[bi]
          if any(pack, q => q.id == b.id) {
            // out already: he sends it back, to save his Spirit
            pack = pack.filter(q => q.id != b.id).map(q => merge(q, {slot: 0}))
            say = {at: T, text: str.beastBack, color: #c4ccf4}
          } else if mpNow < b.cost {
            say = {at: T, text: needText, color: #ff8a7a}
          } else {
            mp = mpNow - b.cost
            let kept = job == "elder" ? pack.drop(max(0, len(pack) - 1)) : []
            let sxp = advPX + sprW / 2 + 16 * mpx
            pack = kept.map(q => merge(q, {slot: 0})) + [{id: b.id, el: b.el, slot: len(kept), hitAt: -100, left: false, at: T, x0: sxp, y0: advPY + sprH, x1: sxp, y1: advPY + sprH}]
            adv = merge(adv, {smAt: T})
            castAt = T
            say = {at: T, text: b.name, color: elCol[b.el]}
            haptic()
          }
        }
      } else if isDruid && mode == "adventure" && foeTap && ''' + HITFOE + '''
        focus = "foe"
        say = {at: T, text: str.focusFoe, color: #ffe070}
      } else if foeTap && ''' + HITFOE)
rep('holy: 0', 'holy: 0', s.count('holy: 0'))
rep('snare: 12, rain: 25}', 'snare: 12, rain: 25, howl: 15}')
BT = 'if bossLive && pow(tapX - bossCX, 2) + pow(y - bossCY, 2) <= pow(bossR * bSwell + 12, 2) {'
rep('        ' + BT, '''        if isDruid && ''' + BT[3:] + '''
          focus = "boss"
          say = {at: T, text: str.focusBoss, color: #ffe070}
        } else ''' + BT)
rep("      } else if roomy && isArcher && (mode == \"free\" || mode == \"go\") && wardenReady", '''      } else if isDruid && medAt == 0 && (mode == "free" || mode == "go" || mode == "dance" || mode == "meditate" || mode == "sleep") && roomy && abs(x - rugCX) < 11 * mpx && abs(y - treeBase + 2 * mpx) < 8 * mpx {
        // the meditation stone; once he's ready, the Elder rises from it
        if elderReady {
          elderCall = true
        } else {
          go = {at: T, fx: mageX, fy: mageY, tx: midX, ty: midY, hold: 60, med: true}
          haptic()
        }
      } else if roomy && isArcher && (mode == "free" || mode == "go") && wardenReady''')

# ---- the Spirit Circle --------------------------------------------------------------------
rep('''      if isArcher {
      // ---- the archer's grove: grass''', '''      if isDruid {
      // ---- the druid's hilltop: dusk, a great moon, hills in the mist --------------
      rect(0, 0, width, sceneH, fill: #141c2a)
      clip(fx, fy, floorW, floorH) {
        rect(fx, fy, floorW, floorH, fill: linear(0, fy, 0, fy + floorH, [#33545a, #22383f]))
        for i in range(cols * rowsN) {
          let c = i % cols
          let r = floor(i / cols)
          let gx2 = fx + c * tile + hash(c, r + 700) * tile
          let gy2 = fy + r * tile + hash(c, r + 701) * tile
          if hash(c, r + 702) < 0.5 {
            line(gx2, gy2, gx2 - 2, gy2 - 5, stroke: #4a7a74, width: 1.2)
            line(gx2 + 2, gy2, gx2 + 3, gy2 - 6, stroke: #3e6a68, width: 1.2)
          }
          if hash(c, r + 703) < 0.04 {
            circle(gx2, gy2 - 2, 5, fill: alpha(#8af0e0, 0.14))
            rect(gx2 - 1, gy2 - 2, 2, 4, fill: #c8d8d0)
            rect(gx2 - 3, gy2 - 4, 6, 3, radius: 2, fill: #6ad8d0)
          }
        }
        for k in range(4) {
          rect(fx, fy + floorH * (0.12 + k * 0.24), floorW, floorH * 0.1, fill: linear(0, fy + floorH * (0.12 + k * 0.24), 0, fy + floorH * (0.22 + k * 0.24), [alpha(#c8d8f0, 0), alpha(#c8d8f0, 0.07)]))
        }
      }
      rect(0, 0, width, topW, fill: linear(0, 0, 0, topW, [#10163a, #3e4a86]))
      for k in range(26) {
        rect(hash(k, 710) * width, hash(k, 711) * topW * 0.75, 1.5, 1.5, fill: alpha(#ffffff, 0.3 + 0.6 * hash(k, 712)))
      }
      circle(width * 0.64, topW * 0.42, topW * 0.4, fill: alpha(#e8ecff, 0.1))
      circle(width * 0.64, topW * 0.42, topW * 0.3, fill: #e8ecf8)
      circle(width * 0.64 - topW * 0.08, topW * 0.36, topW * 0.06, fill: #c8cee4)
      circle(width * 0.64 + topW * 0.1, topW * 0.5, topW * 0.04, fill: #c8cee4)
      clip(0, 0, width, topW) {
        for k in range(5) {
          circle(width * (0.05 + k * 0.25), topW * 1.25, topW * (0.5 + 0.12 * hash(k, 713)), fill: mix(#232c50, #2e3a60, hash(k, 714)))
        }
      }
      rect(0, topW - 8, width, 8, fill: linear(0, topW - 8, 0, topW, [alpha(#9aa8d0, 0), alpha(#9aa8d0, 0.35)]))
      rect(0, 0, wall, sceneH, fill: #141c2a)
      rect(width - wall, 0, wall, sceneH, fill: #141c2a)
      rect(0, sceneH - wall, width, wall, fill: #141c2a)
      } else if isArcher {
      // ---- the archer's grove: grass''')
rep('for side in (isArcher ? [] : [0, 1])', 'for side in (wild ? [] : [0, 1])')
# the pool: only the mage's floor drew one, so the grove's fish swam in the grass
m = re.search(r"\n( *)if roomy \{\n *// cobwebs in the ceiling's corners", s)
k = m.start() + 1
POND = '''// a spring among mossy stones, for the two who live outdoors
if wild {
  let sr = pondR + (roomy ? 1.5 * mpx : 2)
  translate(pondX, pondY) {
    scale(1, 0.45, 0, 0) {
      circle(0, 0, sr + 2.5 * mpx, fill: alpha(#000000, 0.3))
      circle(0, 0, sr + 1.5 * mpx, fill: isDruid ? #2a4440 : #3a4a26)
      for k in range(16) {
        let ra = rad(k * 22.5 + 8)
        circle(cos(ra) * sr, sin(ra) * sr, (1.6 + hash(k, 730)) * mpx, fill: hash(k, 731) < 0.35 ? (isDruid ? #4a8a78 : #5a8a3e) : mix(#5a6478, #828ca0, hash(k, 732)))
      }
      circle(0, 0, pondR, fill: radial(-pondR * 0.3, -pondR * 0.3, pondR * 1.3, isDruid ? [#5ab8c8, #246a8a, #143a5a] : [#4a9ac0, #246a8e, #163f62]))
    }
  }
  rect(pondX + pondR * 0.1, pondY - pondR * 0.25, 8, 2, fill: alpha(#ffffff, 0.45))
  if roomy {
    // the stone it springs from
    path([[pondX - 3 * mpx, pondY], [pondX - 2 * mpx, pondY - 6 * mpx], [pondX + mpx, pondY - 7.5 * mpx], [pondX + 3 * mpx, pondY]], closed: true, fill: #66708a)
    path([[pondX - 3 * mpx, pondY], [pondX - 2 * mpx, pondY - 6 * mpx], [pondX, pondY]], closed: true, fill: #828ca4)
  }
}
'''
s = s[:k] + ''.join(m.group(1) + l + '\n' for l in POND.rstrip('\n').split('\n')) + s[k:]
rep('''        if !isArcher {
        translate(midX + sprW / 2''', '''        if !wild {
        translate(midX + sprW / 2''')
rep('for sb in (isArcher ? []', 'for sb in (wild ? []')
rep('for c in (isArcher ? []', 'for c in (wild ? []')
rep('if behindDesk && !isArcher {', 'if behindDesk && !wild {')
rep('fill: isArcher ? #3e6e32 : #8a2a3a)', 'fill: isDruid ? #3a6a62 : isArcher ? #3e6e32 : #8a2a3a)')
rep('fill: isArcher ? #6aa04a : #c84a5a)', 'fill: isDruid ? #6ab0a0 : isArcher ? #6aa04a : #c84a5a)')
rep('''        if isArcher {
          // a gap in the leaves''', '''        if isDruid {
          // a ring of old stone, the sky through it
          for k in range(12) {
            let la = rad(k * 30)
            circle(winX + cos(la) * winR * 1.08, winY + sin(la) * winR * 1.08, 2.6 * mpx, fill: k % 2 == 0 ? #6a7488 : #586276)
          }
        } else if isArcher {
          // a gap in the leaves''')
before('''        if isArcher {
          // ---- the archer's home''', '''        if isDruid {
          // ---- the druid's home --------------------------------------------------------
          // a great carved stone where the bookshelf was
          rect(shelfX - 1, 0, shelfW + 2, shelfY + shelfH + 2, fill: #2a3458)
          path([[shelfX, shelfY + shelfH], [shelfX + mpx, shelfY + 4 * mpx], [shelfX + shelfW * 0.4, shelfY], [shelfX + shelfW - 2 * mpx, shelfY + 3 * mpx], [shelfX + shelfW, shelfY + shelfH]], closed: true, fill: #66708a)
          path([[shelfX, shelfY + shelfH], [shelfX + mpx, shelfY + 4 * mpx], [shelfX + shelfW * 0.4, shelfY], [shelfX + shelfW * 0.35, shelfY + shelfH]], closed: true, fill: #7a849c)
          for k in range(3) {
            let ry5 = shelfY + shelfH * (0.3 + k * 0.22)
            circle(shelfX + shelfW / 2, ry5, 2.6 * mpx, stroke: #8af0e0, width: 1.5)
            line(shelfX + shelfW / 2 - 4 * mpx, ry5 + 3 * mpx, shelfX + shelfW / 2 + 4 * mpx, ry5 + 3 * mpx, stroke: alpha(#8af0e0, 0.6), width: 1.5)
          }
          // the hearth: two standing stones and a lintel, the pot between them
          let hb3 = topW + 3 * mpx
          rect(hX - 1, 0, hW + 2 * mpx, hb3, fill: #343f70)
          rect(hX, 8 + 6 * mpx, hW, hb3 - 8 - 6 * mpx, fill: #1a2036)
          rect(hX, 8 + 5 * mpx, 5 * mpx, hb3 - 8 - 5 * mpx, fill: #6a748c)
          rect(hX + hW - 5 * mpx, 8 + 5 * mpx, 5 * mpx, hb3 - 8 - 5 * mpx, fill: #5c667e)
          rect(hX - mpx, 8 + mpx, hW + 2 * mpx, 5 * mpx, radius: 2, fill: #7a849c)
          rect(hX + 3 * mpx, 8, hW * 0.4, 1.5 * mpx, radius: 1, fill: #5a9a7a)
          circle(potX, potY, potR * 0.9, fill: #2a2a34)
          translate(potX, potY - potR * 0.6) {
            scale(1, 0.32, 0, 0) {
              circle(0, 0, potR * 0.85, fill: #3a3a48)
              circle(0, 0, potR * 0.7, fill: #9af08a)
            }
          }
          // a flat stone where the desk was, his book on it
          rect(deskX - 2, deskY - 6 * mpx, deskW + 4, deskH + 6 * mpx + 4, fill: mix(#33545a, #22383f, clamp((deskY - fy) / floorH, 0, 1)))
          rect(deskX + 3 * mpx, deskY + 3 * mpx, 5 * mpx, deskH - 3 * mpx, fill: #4c566c)
          rect(deskX + deskW - 8 * mpx, deskY + 3 * mpx, 5 * mpx, deskH - 3 * mpx, fill: #4c566c)
          rect(deskX, deskY, deskW, 4 * mpx, radius: 2, fill: #6a748c)
          rect(deskX, deskY, deskW, mpx, fill: #8a94aa)
          sprite(book, deskX + 5 * mpx, deskY - 4 * mpx, mpx * 0.8, palette: {k: #1a0e08, P: #f4ecd0, l: #8a7a60, B: #2a5a7a})
          // his bed is moss
          rect(bdx - 5, bdy - 6, bdw + 8, bdh + 12, radius: 9, fill: #2a4a48)
          rect(bdx - 1, bdy - 2, bdw + 1, bdh + 4, radius: 8, fill: #3f7468)
          rect(bdx + 3 * mpx, bdy + 3, sprH * 0.28, bdh - 6, radius: 6, fill: #8ac0a8)
          // the circle: eight stones, each lit once its beast is free, and the stone he meditates on
          translate(rugCX, treeBase - 2 * mpx) {
            scale(1, 0.5, 0, 0) {
              circle(0, 0, 24 * mpx, fill: alpha(#8af0e0, 0.06))
              circle(0, 0, 24 * mpx, stroke: alpha(#8af0e0, 0.3), width: 1.5)
              circle(0, 0, 10.5 * mpx, fill: #4c566c)
              circle(0, -1.5 * mpx, 10 * mpx, fill: #7a849c)
              circle(0, -1.5 * mpx, 6.5 * mpx, stroke: alpha(#8af0e0, 0.6), width: 2)
            }
          }
          for b, k in beasts {
            let sa5 = rad(k * 45 - 90)
            let sx5 = rugCX + cos(sa5) * 24 * mpx
            let sy5 = treeBase - 2 * mpx + sin(sa5) * 12 * mpx
            let on5 = b.dg == "" || indexOf(dtro, b.dg) >= 0
            if on5 { circle(sx5, sy5 - 4 * mpx, 7 * mpx, fill: alpha(elCol[b.el], 0.16)) }
            rect(sx5 - 2.4 * mpx, sy5 - mpx, 5.6 * mpx, 2 * mpx, radius: 2, fill: alpha(#000000, 0.35))
            path([[sx5 - 2.2 * mpx, sy5], [sx5 - 1.8 * mpx, sy5 - 7 * mpx], [sx5 + 0.4 * mpx, sy5 - 8.4 * mpx], [sx5 + 2 * mpx, sy5 - 6.6 * mpx], [sx5 + 2.4 * mpx, sy5]], closed: true, fill: on5 ? #808aa2 : #525c72)
            circle(sx5, sy5 - 4 * mpx, 1.3 * mpx, fill: on5 ? elCol[b.el] : #3e465a)
          }
        }
''')
# the little treant
rep('''        if catPose == "loaf" {
          sprite(catLoaf''', '''        if isDruid {
          sprite(treantS, catX - 2 * cs, cy2 - (catPose == "walk" ? floor(T * 6) % 2 * cs : sin(T * 1.6) * 0.5 * cs) + (catPose == "loaf" ? cs : 0), cs, palette: {G: #5ab06a, L: #a8e87a, B: #8a6240, b: #6a4a2e, e: shutC ? #6a4a2e : #1a1008})
        } else if catPose == "loaf" {
          sprite(catLoaf''')
# meditating: his calm, level by level
before('      if T >= transAt && T - transAt < 2 {', '''      if isDruid && medAt > 0 && mode == "meditate" {
        // a ring closing as the level comes, and a light for each he has
        let mcx = mx + sprW / 2
        let mcy = my + sprH * 0.5
        circle(mcx, mcy, sprH * (0.7 + 0.04 * sin(T * 1.5)), stroke: alpha(#8af0e0, 0.25), width: 2)
        for k in range(24) {
          if k / 24 < medK {
            let ma = rad(k * 15 - 90)
            circle(mcx + cos(ma) * sprH * 0.7, mcy + sin(ma) * sprH * 0.7, 2, fill: #c8fff4)
          }
        }
      }
      if isDruid && mode != "room" {
        for k in range(5) {
          let lx = mx + sprW / 2 + (k - 2) * 9
          let ly = my - 10 - hop
          if medAt > 0 || T - petAt < 3 && T >= petAt { circle(lx, ly, 3, fill: k < nirvana ? #8af0e0 : alpha(#8af0e0, 0.2)) }
        }
      }
''')

# ---- out there: the beasts, their buttons, his Nirvana ------------------------------------
before('''        if av.shield == true {
          // the Shield: a bubble''', '''        for b, i in pack {
          let bt = beasts.find(q => q.id == b.id)
          let pp = packPos[i]
          let art = b.id == "eagle" && floor(T * 5) % 2 == 0 ? eagleB : bt.art
          let bsc = mpx * 1.15
          let bw2 = len(art[0]) * bsc
          let bh2 = len(art) * bsc
          let lunge = T >= b.hitAt && T - b.hitAt < 0.3 ? sin((T - b.hitAt) / 0.3 * 3.1416) * 8 * mpx * (b.left ? -1 : 1) : 0
          let bob = b.id == "eagle" ? 14 * mpx + sin(T * 4) * 2 * mpx : b.id == "fire" ? 2 * mpx + sin(T * 5) * mpx : abs(sin(T * 6)) * mpx
          translate(pp.x, pp.y - mpx) {
            scale(1, 0.3, 0, 0) {
              circle(0, 0, 8 * mpx, fill: alpha(#000000, 0.4))
            }
          }
          circle(pp.x, pp.y - bob - bh2 / 2, 12 * mpx, fill: radial(pp.x, pp.y - bob - bh2 / 2, 12 * mpx, [alpha(elCol[b.el], 0.3), alpha(elCol[b.el], 0)]))
          translate(pp.x + lunge, pp.y - bob - bh2) {
            scale(b.left ? -1 : 1, 1, 0, 0) {
              sprite(art, -bw2 / 2, 0, bsc, palette: T - (av.pkAt ?? -100) < 0.2 && T >= av.pkAt ? merge(bt.pal, {k: #ff5a5a}) : bt.pal)
            }
          }
          if T >= b.hitAt && T - b.hitAt < 0.35 {
            circle(pp.x + (b.left ? -12 : 12) * mpx, pp.y - bob - bh2 * 0.5, (4 + (T - b.hitAt) * 30) * mpx * 0.5, stroke: alpha(elCol[b.el], 1 - (T - b.hitAt) / 0.35), width: 3)
          }
        }
        if isDruid && T >= (av.smAt ?? -100) && T - av.smAt < 0.6 && len(pack) > 0 {
          let sm = packPos[len(pack) - 1]
          circle(sm.x, sm.y - 8 * mpx, (T - av.smAt) / 0.6 * 22 * mpx, stroke: alpha(#8af0e0, 1 - (T - av.smAt) / 0.6), width: 3)
        }
        if av.shield == true {
          // the Shield: a bubble''')
before('''      if isArcher {
        // the quiver: what''', '''      if isDruid {
        // his Nirvana and Spirit, then a button for each beast that's free
        for k in range(hudTall ? 5 : 0) {
          circle(fx + 56 + k * 8, 30, 3, fill: k < nirvana ? #8af0e0 : alpha(#8af0e0, 0.22))
        }
        if hudTall {
          text(str.circleSpirit(floor(mpNow), maxMp), fx + 53, 41, size: 10, color: mpNow < 10 ? #ff8a7a : #c8fff4, align: start, font: pixfont)
        }
        for b, i in freed {
          let kx = bbX + i * bbStep
          let out = any(pack, q => q.id == b.id)
          let r5 = min(12, bbStep / 2 - 0.5)
          circle(kx, bbY, r5, fill: out ? alpha(elCol[b.el], 0.4) : alpha(#000020, 0.6))
          circle(kx, bbY, r5, stroke: out ? #ffffff : mpNow >= b.cost ? elCol[b.el] : #5a6078, width: bossLive && b.el == dWeak ? 2.5 : 1.5)
          sprite(b.art, kx - len(b.art[0]) * 0.5 * r5 / 12, bbY - len(b.art) * 0.5 * r5 / 12, r5 / 12, palette: b.pal)
        }
        if hasHowl {
          let kx = bbX + len(freed) * bbStep
          circle(kx, bbY, min(12, bbStep / 2 - 0.5), fill: alpha(#000020, 0.6))
          circle(kx, bbY, min(12, bbStep / 2 - 0.5), stroke: av.howl == true ? #ffffff : mpNow >= mpCost.howl ? #ffe070 : #5a6078, width: 1.5)
          for k in range(3) {
            line(kx - 4 + k * 3, bbY - 2 - k * 1.5, kx - 4 + k * 3, bbY + 2 + k * 1.5, stroke: #ffe070, width: 1.5)
          }
        }
      }
      if isArcher {
        // the quiver: what''')
rep('if isArcher && bWeak != "" {', 'if wild && bWeak != "" {')
rep('if hudTall || !isArcher || W >= 280 {', 'if hudTall || !wild || isArcher && W >= 280 {')
rep('text(str.mpLabel, rx,', 'text(isDruid ? str.spLabel : str.mpLabel, rx,')
# the Nameless Beast
rep('''          if bossKind == "eclipse" {
            // the Eclipse: a dark sun''', '''          if bossKind == "nameless" {
            // the Nameless Beast: mist, antlers and a mask, lit with the element it wears
            let nc = elCol[dRes] ?? #c8d4ff
            circle(bossCX, bossCY, rr * 1.7, fill: radial(bossCX, bossCY, rr * 1.7, [alpha(nc, 0.4 * fadeB), alpha(nc, 0)]))
            for k in range(7) {
              let na = rad(k * 51 + T * 30)
              circle(bossCX + cos(na) * rr * 0.7, bossCY + rr * 0.35 + sin(na) * rr * 0.45, rr * 0.5, fill: alpha(#12162a, 0.85 * fadeB))
            }
            for sd in [-1, 1] {
              path([[bossCX + sd * rr * 0.3, bossCY - rr * 0.5], [bossCX + sd * rr * 0.75, bossCY - rr * 1.0], [bossCX + sd * rr * 0.8, bossCY - rr * 1.6]], stroke: alpha(#d8d0b8, fadeB), width: 3 * mpx)
              line(bossCX + sd * rr * 0.72, bossCY - rr * 0.95, bossCX + sd * rr * 1.25, bossCY - rr * 1.25, stroke: alpha(#d8d0b8, fadeB), width: 2 * mpx)
            }
            path([[bossCX - rr * 0.6, bossCY - rr * 0.6], [bossCX + rr * 0.6, bossCY - rr * 0.6], [bossCX + rr * 0.5, bossCY + rr * 0.15], [bossCX, bossCY + rr * 0.75], [bossCX - rr * 0.5, bossCY + rr * 0.15]], closed: true, fill: alpha(hitB ? #ffffff : #e8e4d4, fadeB))
            for sd in [-1, 1] {
              path([[bossCX + sd * rr * 0.12, bossCY - rr * 0.1], [bossCX + sd * rr * 0.42, bossCY - rr * 0.35], [bossCX + sd * rr * 0.4, bossCY - rr * 0.05]], closed: true, fill: alpha(bWind ? #ff4040 : nc, fadeB))
            }
          } else if bossKind == "eclipse" {
            // the Eclipse: a dark sun''')

# ---- menus ---------------------------------------------------------------------------------
m = re.search(r'                if isArcher && open && \(d\.weak \?\? ""\) != "" \{\n', s)
s = s[:m.start()] + '''                if isDruid && open && (d.dw ?? "") != "" {
                  Text { text: str.weakTo(elName[d.dw]); font: pixfont; fontSize: 11; color: elCol[d.dw] }
                }
''' + s[m.start():]
rep('[isArcher ? str.recShot : str.recFire, isArcher ? "${arrowDmg}" : str.fireCostLine(fireCost)]', '[isDruid ? str.recBeast : isArcher ? str.recShot : str.recFire, isDruid ? "${round(beastDmg * 10) / 10}" : isArcher ? "${arrowDmg}" : str.fireCostLine(fireCost)]')
rep('[str.mpLabel, str.mpOf(', '[isDruid ? str.spLabel : str.mpLabel, str.mpOf(')
m = re.search(r'      if tab == "status" && isArcher && indexOf\(atro, "blight"\) >= 0 \{\n.*?\n      \}\n', s, re.S)
T3 = 'font: pixfont; fontSize: 13; color: '
s = s[:m.start()] + '''      if tab == "status" && isDruid && !outThere {
        Column {
          gap: 8
          padding: 14
          background: linear(0, 0, 0, 1, [#3a5a7a, #24385a, #121c34])
          border: 2
          borderColor: #8af0e0
          radius: 6
          Text { text: str.circleTitle; font: pixfont; fontSize: 14; color: #e0fff8 }
          Row {
            gap: 8
            align: center
            Column {
              weight: 1
              gap: 2
              Text { text: str.circleNirvana(nirvana); font: pixfont; fontSize: 14; color: #8af0e0 }
              Text { text: str.circleSpirit(floor(mpNow), maxMp); @#e0fff8 }
              if medAt > 0 { Text { text: str.circleLeft(ceil((medNeed - (nowS - medAt)) / 60)); font: pixfont; fontSize: 11; color: #ffe070 } }
            }
            Button {
              text: medAt > 0 ? str.medStop : str.medGo
              color: #ffe070
              onTap: {
                if medAt > 0 {
                  medAt = 0
                  medInc = false
                } else {
                  go = {at: -100, fx: 0, fy: 0, tx: 0, ty: 0, hold: 0}
                  room = {id: "", at: T, until: -100}
                  medAt = nowS
                  medInc = incense > 0
                  if incense > 0 { incense = incense - 1 }
                  haptic()
                }
              }
            }
          }
          Text { text: str.circleHow; font: pixfont; fontSize: 11; color: #b8d8e0 }
          if incense > 0 { Text { text: str.circleIncense(incense); font: pixfont; fontSize: 11; color: #b8d8e0 } }
          for b in beasts {
            Row {
              Text { text: b.name; font: pixfont; fontSize: 13; color: b.dg == "" || indexOf(dtro, b.dg) >= 0 ? elCol[b.el] : #6a7a98; weight: 1 }
              Text { text: b.dg == "" || indexOf(dtro, b.dg) >= 0 ? elName[b.el] : str.beastLocked(dungeons.find(d => d.id == b.dg).name); font: pixfont; fontSize: 11; color: #b8d8e0 }
            }
          }
          if indexOf(owned, "elder") < 0 {
            Text { text: str.elderTrial; @#8af0e0 }
            Text { text: str.elderRow(drBosses, min(drQuests, 10), min(drFull, 7)); font: pixfont; fontSize: 11; color: #b8d8e0 }
            Text { text: str.elderShop(shopAll); font: pixfont; fontSize: 11; color: #b8d8e0 }
          }
          if elderReady {
            Button {
              text: str.elderGo
              color: #ffe070
              onTap: {
                elderCall = true
                close()
              }
            }
          }
        }
      }
      if tab == "status" && duoOpen {
        Column {
          gap: 6
          padding: 14
          background: linear(0, 0, 0, 1, [#2a4a5a, #12202c])
          border: 2
          borderColor: #8af0e0
          radius: 6
          Text { text: str.duoTitle; font: pixfont; fontSize: 14; color: #8af0e0 }
          Text { text: str.duoText; font: pixfont; fontSize: 11; color: #d8f4f0 }
          Text { text: str.duoTro(len(trophies), len(atro)); font: pixfont; fontSize: 12; color: len(trophies) >= 10 && len(atro) >= 10 ? #8af0a0 : #d8f4f0 }
          Text { text: str.duoLv(mageLv, archerLv); font: pixfont; fontSize: 12; color: mageLv >= 25 && archerLv >= 25 ? #8af0a0 : #d8f4f0 }
          Text { text: str.duoTrial; font: pixfont; fontSize: 11; color: #d8f4f0 }
          if duoGate && !duoWon && duo.d == today { Text { text: str.duoToday(duo.sage, duo.warden); font: pixfont; fontSize: 12; color: #ffe070 } }
          if duoWon {
            Button {
              text: outThere ? str.homeFirst : T - rebirthAsk < 6 && rebirthAsk <= T ? str.rebirthSure : str.duoGo
              color: #ffe070
              onTap: {
                if outThere {
                } else if T - rebirthAsk < 6 && rebirthAsk <= T {
                  lives = set(lives, cls, {xp: xp, job: job, robe: robe})
                  mana = mp
                  transAt = T
                  xp = 0
                  let held = purse
                  purse = {gil: gil, ethers: ethers, herbs: herbs, phoenix: phoenix}
                  gil = held.gil
                  ethers = held.ethers
                  herbs = held.herbs
                  phoenix = held.phoenix
                  nirvana = 0
                  mp = 24
                  cls = "druid"
                  job = "druid"
                  robe = "default"
                  owned = owned + ["druid"]
                  dgPick = ""
                  rebirthAt = T
                  close()
                  haptic()
                } else {
                  rebirthAsk = T
                }
              }
            }
          }
        }
      }
'''.replace('@#', T3 + '#') + s[m.end():]
after('          Text { text: str.transText; font: pixfont; fontSize: 11; color: #d8c8ff }\n', '          if indexOf(owned, "druid") >= 0 { Text { text: str.transPurse; font: pixfont; fontSize: 11; color: #d8c8ff } }\n')
rep('text(str.rebornSub, W', 'text(isDruid ? str.rebornDruid : str.rebornSub, W')
# ---- the treant's own ways, where a cat's make no sense for a tree
after('      spLabel: "SP"\n', '      rustle: "rustle"\n')
m = re.search(r'    hearth: (\[[^\n]*\])(,?)\n', s)
s = s[:m.start()] + '    // a tree keeps away from the fire: he takes root by the pond\n    hearth: isDruid ? [altarX - 16 * cs, pondY - 22 * mpx] : ' + m.group(1) + m.group(2) + '\n' + s[m.end():]
rep('''        // a ball of yarn to chase
        if catDo == "yarn" {''', '''        if isDruid && catDo == "groom" {
          // he lets a few leaves go
          for k in range(3) {
            let lp = (T * 0.35 + k / 3) % 1
            let lx = catX + (1 + k * 4) * cs + sin(T * 2 + k * 2) * 3 * cs
            rect(lx, cy2 + 2 * cs + lp * 9 * cs, 1.4 * cs, cs, radius: 1, fill: alpha(k == 1 ? #a8e87a : #5ab06a, 1 - lp * lp))
          }
        }
        if isDruid && catDo == "yarn" {
          // fireflies, for the treant: they lead him on, just over his head
          for k in range(4) {
            let fa = T * (1.1 + k * 0.3) + k * 1.7
            let big = k == 0 ? 1 : 0.6
            let ffx = yarnX + yarnDir * 2 * mpx + cos(fa) * (k == 0 ? 2 : 7) * mpx
            let ffy = yarnY - 10 * mpx + sin(fa * 1.4) * (k == 0 ? 2 : 5) * mpx
            let lit = 0.55 + 0.45 * sin(T * 3 + k * 2)
            circle(ffx, ffy, 5 * mpx * big, fill: radial(ffx, ffy, 5 * mpx * big, [alpha(#e8ff8a, 0.55 * lit), alpha(#e8ff8a, 0)]))
            circle(ffx, ffy, 1.1 * mpx * big, fill: alpha(#fbffd0, 0.4 + 0.6 * lit))
          }
        } else if catDo == "yarn" {
          // a ball of yarn to chase''')
rep('text(str.purr, catX', 'text(isDruid ? str.rustle : str.purr, catX')
# ---- the last two trophies, on the shelf
before("""            } else if id == "sage" {
              // the Sage's star""", """            } else if id == "elder" {
              // the Elder's antlers
              for sd in [-1, 1] {
                path([[cx2 + sd * 0.6 * mpx, by2 - 0.5 * mpx], [cx2 + sd * 2.6 * mpx, by2 - 3 * mpx], [cx2 + sd * 2.8 * mpx, by2 - 6.5 * mpx]], stroke: #8af0e0, width: mpx)
                line(cx2 + sd * 2.6 * mpx, by2 - 3 * mpx, cx2 + sd * 4 * mpx, by2 - 4.5 * mpx, stroke: #8af0e0, width: mpx * 0.8)
              }
            } else if id == "nameless" {
              // the Nameless Beast's mask
              path([[cx2 - 3 * mpx, by2 - 6.5 * mpx], [cx2 + 3 * mpx, by2 - 6.5 * mpx], [cx2 + 2.4 * mpx, by2 - 2.8 * mpx], [cx2, by2], [cx2 - 2.4 * mpx, by2 - 2.8 * mpx]], closed: true, fill: #e8e4d4)
              rect(cx2 - 2 * mpx, by2 - 4.8 * mpx, 1.4 * mpx, mpx, fill: #3a4a8a)
              rect(cx2 + 0.6 * mpx, by2 - 4.8 * mpx, 1.4 * mpx, mpx, fill: #3a4a8a)
""")
# ---- what another class did doesn't pay the druid's way
after('      spLabel: "SP"\n', '      deedOther: "Deeds pay the mage and the Archer"\n')
rep("""                    if done && indexOf(deeds, dd.id) < 0 {
""", """                    if done && isDruid {
                      say = {at: T, text: str.deedOther, color: #c4ccf4}
                    } else if done && indexOf(deeds, dd.id) < 0 {
""")
rep("""                  text: str.claim
                  color: done ? #ffe070 : #8a90b8
                  onTap: {
                    if done && isDruid {""", """                  text: str.claim
                  color: done && !isDruid ? #ffe070 : #8a90b8
                  onTap: {
                    if done && isDruid {""")
FRESH = """// today's quests begin again; what's limited a day stays used up
daily = merge(daily, {base: merge(stats, {train: get(daily.base ?? {}, "train", 0), study: get(daily.base ?? {}, "study", 0)})})
"""
for ind, old in ((24, """                        phoenix = held.phoenix
                      }
"""), (18, """                  phoenix = held.phoenix
                  nirvana = 0
""")):
    head, tail = old.split('\n', 1)
    rep(old, head + '\n' + ''.join(' ' * ind + l + '\n' for l in FRESH.strip().split('\n')) + tail)
rep('(it.kind != "item" || ethers < 3)', '(it.kind != "item" || ethers < 3) && (it.kind != "incense" || incense < 3)')
# ---- he never strikes a blow, at home either: the golem leaps at it
m = re.search(r"        circle\(fbx, fby, fbr, fill: radial\(fbx, fby, fbr, \[alpha\(#ffe080, 0\.8\)[^\n]*\n        sprite\(floor\(T \* 12\)[^\n]*\n", s)
s = s[:m.start()] + """        if isDruid {
          circle(fbx, fby, 12 * mpx, fill: radial(fbx, fby, 12 * mpx, [alpha(elCol.rock, 0.5), alpha(elCol.rock, 0)]))
          translate(fbx, fby - 6 * mpx) {
            scale(sv.tx < hx ? -1 : 1, 1, 0, 0) {
              sprite(golemS, -8 * mpx, 0, mpx, palette: beasts[0].pal)
            }
          }
        } else {
""" + ''.join('  ' + l + '\n' for l in m.group(0).rstrip('\n').split('\n')) + "        }\n" + s[m.end():]
rep('(elCol[sv.el] ?? #d8c8a0) : k % 2 == 0 ? #ffd860', '(elCol[sv.el] ?? #d8c8a0) : isDruid ? elCol.rock : k % 2 == 0 ? #ffd860')
open(p, 'w').write(s); print('ok', len(s.split('\n')))
