import sys, re
p = sys.argv[1]
s = open(p).read()

def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        raise SystemExit(f"anchor count {c} != {n}: {old[:100]!r}")
    s = s.replace(old, new)

def resub(pat, fn, n):
    global s
    r = re.compile(pat)
    c = len(r.findall(s))
    if c != n:
        raise SystemExit(f"regex count {c} != {n}: {pat[:80]!r}")
    s = r.sub(fn, s)

def art(rows, w):
    for r in rows:
        if len(r) != w:
            raise SystemExit(f"art row {len(r)} != {w}: {r!r}")
    return "[\n" + ",\n".join(f'    "{r}"' for r in rows) + "\n  ]"

# =====================================================================================
# strings
# =====================================================================================
rep('''      redMage: "Red Mage"
''', '''      redMage: "Red Mage"
      archerJob: "Archer"
      rangerJob: "Ranger"
      scoutJob: "Scout"
      wardenJob: "Sylvan Warden"
      jobArcher: "ARCHER"
      jobRanger: "RANGER"
      jobScout: "SCOUT"
      jobWarden: "SYLVAN WARDEN"
      cloakOwn: "Hunter's green"
      cloakAutumn: "Autumn cloak"
      cloakSnow: "Snow cloak"
      cloakShadow: "Shadow cloak"
      itemFalcon: "Falcon"
      itemYew: "Yew Longbow"
      itemQuiver: "Big Quiver"
      itemBracer: "Leather Bracer"
      itemHawkeye: "Hawkeye Charm"
      itemElven: "Elven Bow"
      itemAim: "Focus (skill)"
      itemVolley: "Volley (skill)"
      itemSnare: "Snare (skill)"
      stoneFire: "Fire stone"
      stoneIce: "Ice stone"
      stoneBolt: "Thunder stone"
      stoneHoly: "Holy stone"
      stoneStock: (g, n) => "${g} G · ${n}/9"
      elPlain: "Plain"
      elFire: "Fire"
      elIce: "Ice"
      elBolt: "Thunder"
      elHoly: "Holy"
      weakTo: e => "weak to ${e}"
      weakHit: "Weak spot!"
      resisted: "Resisted…"
      noArrows: "out of arrows!"
      noWood: "no wood: grow trees"
      quiverFull: "the quiver is full"
      fletched: n => "+${n} arrows"
      woodGot: "+2 wood"
      treeGrowing: n => "growing… ${n}%"
      elFletched: e => "+5 ${e} arrows"
      needStone: e => "needs a ${e} stone"
      stoneGot: e => "a ${e} stone!"
      ammoNow: e => "${e} arrows"
      focusUp: "Focus: the next arrow hits 3x"
      volleyGo: "Volley!"
      snareGo: "Snared!"
      rainGo: "Verdant Rain!"
      rainSpent: "the Rain is spent this trip"
      skillOnce: "already used"
      dunEclipse: "Eclipse Gate"
      bossEclipse: "The Eclipse"
      dunBlight: "Hollow Grove"
      bossBlight: "Hollow King"
      eclipseShut: "Eclipsed!"
      eclipseFall: "the sun returns… a new life calls"
      rebirthTitle: "a new life"
      rebirthText: "The Eclipse is broken. The mage can be reborn as an Archer: a new class from level 1, with arrows grown from trees, element stones, a falcon and a fox. His mage's level and wardrobe are kept."
      rebirthGo: "Be reborn as an Archer"
      rebirthSure: "Tap again to be reborn"
      reborn: "REBORN"
      rebornSub: "the Archer"
      wardenReady: "the World Tree blooms…"
      wardenWon: "the forest chose him: Sylvan Warden!"
      blightFall: "the Hollow King falls… a sealed path glimmers"
      nextPath: "the path beyond"
      nextPathText: "Past the archer, a new path waits. It is sealed… for now."
      recArrows: "Arrows"
      recElArrows: "Element arrows"
      recWood: "Wood"
      recStones: "Stones"
      recShot: "Arrow power"
      recWarden: "Warden's trial"
      elCounts: (a, b, c, d) => "F${a} I${b} T${c} H${d}"
      wardenTrial: (b, i, q) => "bosses ${b}/7 · shop ${i} · quests ${q}/10"
      dFletch: "Fletcher"
      dFletchD: n => "Fletch ${n} arrows"
      dWeak: "Weak spots"
      dWeakD: n => "Land ${n} weak-spot hits"
      dWood: "Forester"
      dWoodD: n => "Harvest ${n} trees"
      dBlight: "The Hollow King"
      dBlightD: "Defeat the Hollow King"
''')

# =====================================================================================
# state
# =====================================================================================
rep('''  state sageStars = [] persist
''', '''  state sageStars = [] persist
  // ---- the second life: the Archer -----------------------------------------------
  // "mage" or "archer"; the mage's level, job and robe are kept at the rebirth
  state cls = "mage" persist
  state mageXp = 0 persist
  state mageJob = "black" persist
  state mageRobe = "default" persist
  // his arrows: plain ones, and of each element; wood from his trees, element stones
  state arrows = 0 persist
  state earr = {} persist
  state wood = 0 persist
  state stones = {} persist
  // the three trees of his orchard, by when each was planted
  state grove = [] persist
  // which arrows he shoots: "plain", "fire", "ice", "bolt" or "holy"
  state ammo = "plain" persist
  // the archer's own trophies
  state atro = [] persist
  state rebirthAsk = -100
  state rebirthAt = -100
''')

# =====================================================================================
# art: the falcon, the Hollow King
# =====================================================================================
falconA = art([
    "W............W",
    "WW..........WW",
    ".WWW..kk..WWW.",
    "..WWWkHHkWWW..",
    "....kHeeHk....",
    "....kHHHHk....",
    ".....kyyk.....",
    "....kHHHHk....",
    ".....k..k.....",
], 14)
falconB = art([
    "..............",
    "..............",
    "......kk......",
    ".....kHHk.....",
    "...WkHeeHkW...",
    ".WWWkHHHHkWWW.",
    "WWW..kyyk..WWW",
    "W...kHHHHk...W",
    ".....k..k.....",
], 14)
blightArt = art([
    "..k.....k......k....k...",
    "...k...k.k....k.k..k....",
    "....k.k...k..k...kk.....",
    ".....kkk...kk...kk......",
    "......kBBkkBBkkBBk......",
    ".....kBbBBbBBbBBbBk.....",
    "....kBBbbBBBBBBbbBBk....",
    "....kBbBBBBBBBBBBbBk....",
    "...kBBBBkkBBBBkkBBBBk...",
    "...kBBBkeekBBkeekBBBk...",
    "...kBBBkeekBBkeekBBBk...",
    "...kBBBBkkBBBBkkBBBBk...",
    "...kBbBBBBBkkBBBBBbBk...",
    "....kBBBBkHHHHkBBBBk....",
    "....kBbBkHHHHHHkBbBk....",
    "....kBBBBkHHHHkBBBBk....",
    ".....kBBBBkkkkBBBBk.....",
    ".....kBbBBBBBBBBbBk.....",
    "....kBBBBBBBBBBBBBBk....",
    "...kBBkBBBkBBkBBBkBBk...",
    "..kBk.kBk..kk..kBk.kBk..",
    ".kk...kk....kk...kk..kk.",
], 24)
rep('''  // the Sage's crescent, on the tip of his hat''', f'''  // the archer's falcon, wings up and down
  let falconA = {falconA}
  let falconB = {falconB}
  // the Hollow King: a dead tree with a hollow for a mouth
  let blightArt = {blightArt}
  // the Sage's crescent, on the tip of his hat''')

# =====================================================================================
# the dungeons: element weaknesses, and the two last bosses
# =====================================================================================
for did, weak, res in [("ruins", "fire", "ice"), ("caves", "ice", "bolt"), ("keep", "ice", "fire"), ("shrine", "bolt", "ice"), ("tower", "bolt", "fire"), ("rift", "holy", "bolt"), ("throne", "holy", "fire")]:
    rep(f'''    {{id: "{did}", name:''', f'''    {{id: "{did}", weak: "{weak}", res: "{res}", name:''')
rep('''sh: #ffe0f0}
  ]''', '''sh: #ffe0f0},
    {id: "eclipse", who: "mage", name: str.dunEclipse, boss: str.bossEclipse, kind: "eclipse", hp: 3.0, wind: 0.65, lv: 20, f1: #1a1424, f2: #241a30, w: #120c1a, b1: #fff0b0, b2: #ffb020, b3: #3a1a0a, fl: [#ffd060, #fff4c0, #a06010], sh: #ffe08a},
    {id: "blight", who: "archer", weak: "fire", res: "*", name: str.dunBlight, boss: str.bossBlight, kind: "blight", hp: 3.2, wind: 0.75, lv: 20, f1: #1e2a16, f2: #26341c, w: #141c0e, b1: #d8ffb0, b2: #6a4a2a, b3: #2a1a0e, fl: [#8ad85a, #e0ffb0, #3a6a1a], sh: #c8ff8a}
  ]''')
rep('''  let openDg = dungeons.filter(d => (D.lv ?? level) >= d.lv)''',
    '''  // the class's own dungeons: the Eclipse once he's the Sage, the Hollow Grove once the Warden
  let classDg = dungeons.filter(d => (d.who ?? cls) == cls && (d.id != "eclipse" || indexOf(owned, "sage") >= 0) && (d.id != "blight" || indexOf(owned, "warden") >= 0))
  let openDg = classDg.filter(d => (D.lv ?? level) >= d.lv)''')
rep('''  let dgNamed = dungeons.filter(d => d.id == (av.dg ?? "") && (D.lv ?? level) >= d.lv)''',
    '''  let dgNamed = classDg.filter(d => d.id == (av.dg ?? "") && (D.lv ?? level) >= d.lv)''')
rep('''    let three = bossKind == "wyrm" || chaosWoke''', '''    let three = bossKind == "wyrm" || chaosWoke || bossKind == "eclipse" || bossKind == "blight"''')
rep('''  let bGuard = bossLive && bossKind == "golem" && !bWind && (T - (av.bAt ?? 0)) % 5 < 2.2''',
    '''  // Snare pins the boss: no guard, no swell, for five seconds
  let snared = T < (av.snUntil ?? -100)
  // the Eclipse closes over itself a while in every seven seconds; nothing gets through
  let eclShut = bossLive && bossKind == "eclipse" && !bWind && (T - (av.bAt ?? 0)) % 7 < 2.5
  let bGuard = bossLive && !snared && (bossKind == "golem" && !bWind && (T - (av.bAt ?? 0)) % 5 < 2.2 || eclShut)''')

# =====================================================================================
# the archer's lets
# =====================================================================================
rep('''  let isSage = job == "sage"
''', '''  let isSage = job == "sage"
  // ---- the archer -------------------------------------------------------------------
  let isArcher = cls == "archer"
  let hasWarden = indexOf(owned, "warden") >= 0
  let quiverCap = indexOf(owned, "quiver") >= 0 ? 80 : 40
  let arrowDmg = (indexOf(owned, "elven") >= 0 ? 3 : indexOf(owned, "yew") >= 0 ? 2 : 1) + (job == "warden" ? 1 : 0)
  let critP = isArcher && indexOf(owned, "hawkeye") >= 0 ? 0.3 : 0.15
  let elIds = ["fire", "ice", "bolt", "holy"]
  let elCol = {plain: #d8c8a0, fire: #ff6a2a, ice: #8ae0ff, bolt: #ffe040, holy: #fff6d0, "*": #8a90b8}
  let elName = {plain: str.elPlain, fire: str.elFire, ice: str.elIce, bolt: str.elBolt, holy: str.elHoly}
  let ammoN = get(earr, ammo, 0)
  let anyEl = elIds.filter(e => get(earr, e, 0) > 0)
  // what the next arrow is: the chosen element while there are some, else plain, else any element left
  let shotEl = ammo != "plain" && ammoN > 0 ? ammo : arrows > 0 ? "plain" : len(anyEl) > 0 ? anyEl[0] : "none"
  // the Hollow King changes its weak spot each third of its HP, and shrugs off the rest
  let blightEl = ["fire", "holy", "bolt"][min(2, floor((1 - av.bHp / max(av.bMax ?? 1, 1)) * 3))]
  let bWeak = bossKind == "blight" ? blightEl : dg.weak ?? ""
  let bRes = dg.res ?? ""
  let elMul = shotEl == bWeak ? 2.5 : bRes == "*" || shotEl == bRes ? 0.5 : 1
  let aimed = isArcher && av.aim == true
''')
rep('''  let fireDmg = hasFiraga || isSage ? 4 : hasFira ? 2 : 1''', '''  let fireDmg = isArcher ? arrowDmg : hasFiraga || isSage ? 4 : hasFira ? 2 : 1''')
rep('''  let maxMp = 10 + level * 5 + (indexOf(owned, "staff") >= 0 ? 10 : 0) + (indexOf(owned, "mythril") >= 0 ? 20 : 0)''',
    '''  let maxMp = cls == "archer" ? 6 + level * 3 + (indexOf(owned, "warden") >= 0 ? 20 : 0) : 10 + level * 5 + (indexOf(owned, "staff") >= 0 ? 10 : 0) + (indexOf(owned, "mythril") >= 0 ? 20 : 0)''')
rep('''  let advMaxHp = 3 + floor(level / 3) + (indexOf(owned, "cape") >= 0 ? 1 : 0) + (indexOf(owned, "ribbon") >= 0 ? 1 : 0)''',
    '''  let advMaxHp = 3 + floor(level / 3) + (cls == "archer" ? (indexOf(owned, "bracer") >= 0 ? 1 : 0) : (indexOf(owned, "cape") >= 0 ? 1 : 0) + (indexOf(owned, "ribbon") >= 0 ? 1 : 0))''')
rep('''  let hasStaff = D.gear ?? indexOf(owned, "staff") >= 0
  let hasCape = D.gear ?? indexOf(owned, "cape") >= 0
  let hasBoots = D.gear ?? indexOf(owned, "boots") >= 0''', '''  let hasStaff = cls == "mage" && (D.gear ?? indexOf(owned, "staff") >= 0)
  let hasCape = cls == "mage" && (D.gear ?? indexOf(owned, "cape") >= 0)
  let hasBoots = cls == "mage" && (D.gear ?? indexOf(owned, "boots") >= 0)''')
rep('''  let hasCure = indexOf(owned, "cure") >= 0''', '''  let hasCure = cls == "mage" && indexOf(owned, "cure") >= 0''')
rep('''  let hasFira = indexOf(owned, "fira") >= 0
  let hasFiraga = indexOf(owned, "firaga") >= 0''', '''  let hasFira = cls == "mage" && indexOf(owned, "fira") >= 0
  let hasFiraga = cls == "mage" && indexOf(owned, "firaga") >= 0''')
rep('''  let hasMoogle = indexOf(owned, "moogle") >= 0''', '''  let hasMoogle = cls == "archer" ? indexOf(owned, "falcon") >= 0 : indexOf(owned, "moogle") >= 0''')

# =====================================================================================
# the look: a hood, a tunic, a bow and a quiver
# =====================================================================================
rep('''  let jobPal = job == "sage" ?''', '''  let jobPal = job == "archer" ? {H: #3e7e3a, h: #2c602a, d: #1a3e1a, f: #f2cda4, e: #2a1a10, R: #4a8a3a, r: #7ab060, B: #2a4a1e, y: #8a5a2a, g: #8a5a2a} : job == "ranger" ? {H: #6a4a2a, h: #4e3420, d: #2e1e12, f: #f2cda4, e: #2a1a10, R: #3a5a2a, r: #5a8040, B: #1e3416, y: #c8a040, g: #6a4426} : job == "scout" ? {H: #2e2e3a, h: #20202a, d: #121218, f: #e8c098, e: #2a1a10, R: #4a4a5a, r: #6a6a80, B: #24242e, y: #a83030, g: #3a3a46} : job == "warden" ? {H: #2e8a5a, h: #1e6a46, d: #0e3a26, f: #f2cda4, e: #2a7a4a, R: #1e6a46, r: #5ad8a0, B: #0e3a26, y: #e8c860, g: #5a4024} : job == "sage" ?''')
rep('''  let robePal = job == "sage" ? {} :''', '''  let robePal = job == "sage" || job == "warden" ? {} : robe == "autumn" ? {R: #b8642a, r: #e0904a, B: #6a3010} : robe == "snow" ? {R: #dfe6ee, r: #ffffff, B: #98a4b4} : robe == "shadow" ? {R: #2a2a34, r: #4a4a5a, B: #121218} :''')
rep('''  let head = job == "white" ? headWhite :''', '''  let head = isArcher || job == "white" ? headWhite :''')
rep('''  let jobName = job == "sage" ? str.jobSage :''', '''  let jobName = job == "archer" ? str.jobArcher : job == "ranger" ? str.jobRanger : job == "scout" ? str.jobScout : job == "warden" ? str.jobWarden : job == "sage" ? str.jobSage :''')
rep('''{id: "sage", name: str.sageMage}].filter(j => indexOf(owned, j.id) >= 0)''',
    '''{id: "sage", name: str.sageMage}].filter(j => indexOf(owned, j.id) >= 0 && !isArcher) + [{id: "archer", name: str.archerJob}, {id: "ranger", name: str.rangerJob}, {id: "scout", name: str.scoutJob}, {id: "warden", name: str.wardenJob}].filter(j => indexOf(owned, j.id) >= 0 && isArcher)''')
rep('''{id: "night", name: str.robeNight}].filter(r => indexOf(owned, r.id) >= 0)''',
    '''{id: "night", name: str.robeNight}].filter(r => indexOf(owned, r.id) >= 0 && !isArcher) + [{id: "default", name: str.cloakOwn}, {id: "autumn", name: str.cloakAutumn}, {id: "snow", name: str.cloakSnow}, {id: "shadow", name: str.cloakShadow}].filter(r => isArcher && (r.id == "default" || indexOf(owned, r.id) >= 0))''')
# the hood's sides, as the White Mage's
resub(r'(?P<i> +)if job == "white" \{\n(?P=i)  sprite\(hoodSides', lambda m: f'{m["i"]}if job == "white" || isArcher {{\n{m["i"]}  sprite(hoodSides', 3)

# the quiver on his back, before the body; the bow in front, where the staff is
archer_back = '''{I}if isArcher {{
{I}  rect(1.5 * mpx, bodyY - 1 * mpx, 3.4 * mpx, 11 * mpx, radius: mpx, fill: #6a4226)
{I}  rect(1.5 * mpx, bodyY + 2 * mpx, 3.4 * mpx, mpx, fill: #3a2414)
{I}  for k in range(3) {{
{I}    rect((1.6 + k * 1.1) * mpx, bodyY - 3.2 * mpx, mpx * 0.9, 2.4 * mpx, fill: [#e8e0d0, #c83a3a, #e8e0d0][k])
{I}  }}
{I}}}
'''
archer_front = '''{I}if isArcher {{
{I}  // the bow
{I}  path([[20.5 * mpx, bodyY - 3 * mpx], [23.6 * mpx, bodyY + 1 * mpx], [24.4 * mpx, bodyY + 6 * mpx], [23.6 * mpx, bodyY + 11 * mpx], [20.5 * mpx, bodyY + 15 * mpx]], stroke: indexOf(owned, "elven") >= 0 ? #e8d890 : indexOf(owned, "yew") >= 0 ? #8a4a22 : #a8743a, width: mpx * 1.1)
{I}  line(20.5 * mpx, bodyY - 3 * mpx, 20.5 * mpx, bodyY + 15 * mpx, stroke: alpha(#f4f0e0, 0.8), width: 1)
{I}  if job == "ranger" {{
{I}    path([[14 * mpx, headY - pop + 6 * mpx], [19 * mpx, headY - pop + 0.5 * mpx], [17 * mpx, headY - pop + 6.5 * mpx]], closed: true, fill: #d83a3a)
{I}  }}
{I}  if job == "scout" {{
{I}    rect(4 * mpx, bodyY + 0.6 * mpx, 16 * mpx, 0.9 * mpx, fill: #a83030)
{I}  }}
{I}  if job == "warden" {{
{I}    // a crown of leaves, and vines that glow
{I}    for k in range(5) {{
{I}      circle((6 + k * 3) * mpx, headY - pop + (3 + abs(k - 2) * 0.8) * mpx, 1.3 * mpx, fill: k % 2 == 0 ? #7ae08a : #3aa85a)
{I}    }}
{I}    for q in [[8, 7], [13, 9], [10, 11], [16, 8]] {{
{I}      rect(q[0] * mpx, bodyY + q[1] * mpx, mpx * 0.8, mpx * 0.8, fill: alpha(#b8ffcf, 0.3 + 0.7 * (0.5 + 0.5 * sin(T * 2 + q[0]))))
{I}    }}
{I}  }}
{I}}}
'''
resub(r'(?P<i> +)if hasCape \{\n', lambda m: archer_back.format(I=m['i']) + f'{m["i"]}if hasCape {{\n', 2)
resub(r'(?P<i> +)if job == "sage" \{\n(?P=i)  circle\(11\.5 \* mpx', lambda m: archer_front.format(I=m['i']) + f'{m["i"]}if job == "sage" {{\n{m["i"]}  circle(11.5 * mpx', 2)

# the falcon flies where the moogle would
resub(r'sprite\(floor\(T \* 5\) % 2 == 0 \? moogleA : moogleB, mgx, mgy, mpx \* 0\.85, palette: \{k: #3a2a3a, W: #fff8f4, p: #e03050, n: #f08aa8, w: #9a6ad0\}\)',
      lambda m: 'sprite(isArcher ? (floor(T * 6) % 2 == 0 ? falconA : falconB) : floor(T * 5) % 2 == 0 ? moogleA : moogleB, mgx, mgy, mpx * (isArcher ? 1.1 : 0.85), palette: isArcher ? {k: #2a1a10, W: #8a5a30, H: #e8dcc0, e: #1a1008, y: #ffb020} : {k: #3a2a3a, W: #fff8f4, p: #e03050, n: #f08aa8, w: #9a6ad0})', 1)

# the cat is a fox at the archer's: orange, a white chest and tail tip, dark eyes
rep('''        let cpal = {k: #16101c, y: shutC ? #16101c : #f0d040, p: #e88aa8, w: #f4f0ec}''',
    '''        let catK = isArcher ? #d8641e : #16101c
        let cpal = isArcher ? {k: #d8641e, y: shutC ? #d8641e : #2a1408, p: #2a1408, w: #f8f0e8} : {k: #16101c, y: shutC ? #16101c : #f0d040, p: #e88aa8, w: #f4f0ec}''')
# inside the cat's drawing, its body color follows
i0 = s.index('        let catK = isArcher')
i1 = s.index('if catDo == "pond" && T % 3 < 0.5 {', i0)
seg = s[i0:i1]
seg = seg.replace('fill: #16101c)', 'fill: catK)').replace('stroke: #16101c,', 'stroke: catK,').replace('fill: shutC ? #16101c : #f0d040)', 'fill: shutC ? catK : (isArcher ? #2a1408 : #f0d040))')
seg = seg.replace('''          line(catX + 8 * cs, cy2 + 9 * cs, catX + 11 * cs + tail, cy2 + 5 * cs, stroke: catK, width: cs * 1.2)''',
    '''          line(catX + 8 * cs, cy2 + 9 * cs, catX + 11 * cs + tail, cy2 + 5 * cs, stroke: catK, width: cs * (isArcher ? 2.6 : 1.2))
          if isArcher {
            circle(catX + 11 * cs + tail, cy2 + 5 * cs, cs * 1.3, fill: #f8f0e8)
          }''')
s = s[:i0] + seg + s[i1:]

# =====================================================================================
# the shop: the archer's own
# =====================================================================================
rep('''  let shop = [''', '''  let mageShop = [''')
rep('''    {id: "firaga", kind: "spell", name: str.itemFiraga, price: 1800}
  ]
''', '''    {id: "firaga", kind: "spell", name: str.itemFiraga, price: 1800}
  ]
  let archerShop = [
    {id: "autumn", kind: "robe", name: str.cloakAutumn, price: 150},
    {id: "snow", kind: "robe", name: str.cloakSnow, price: 220},
    {id: "shadow", kind: "robe", name: str.cloakShadow, price: 300},
    {id: "ranger", kind: "job", name: str.rangerJob, price: 450},
    {id: "scout", kind: "job", name: str.scoutJob, price: 550},
    {id: "falcon", kind: "pet", name: str.itemFalcon, price: 900},
    {id: "ether", kind: "item", name: str.itemEther, price: 60},
    {id: "stone-fire", kind: "stone", el: "fire", name: str.stoneFire, price: 150},
    {id: "stone-ice", kind: "stone", el: "ice", name: str.stoneIce, price: 150},
    {id: "stone-bolt", kind: "stone", el: "bolt", name: str.stoneBolt, price: 150},
    {id: "stone-holy", kind: "stone", el: "holy", name: str.stoneHoly, price: 200},
    {id: "yew", kind: "gear", name: str.itemYew, price: 400},
    {id: "quiver", kind: "gear", name: str.itemQuiver, price: 350},
    {id: "bracer", kind: "gear", name: str.itemBracer, price: 500},
    {id: "aim", kind: "spell", name: str.itemAim, price: 750},
    {id: "volley", kind: "spell", name: str.itemVolley, price: 900},
    {id: "hawkeye", kind: "gear", name: str.itemHawkeye, price: 1200},
    {id: "elven", kind: "gear", name: str.itemElven, price: 1500},
    {id: "snare", kind: "spell", name: str.itemSnare, price: 1800}
  ]
  let shop = cls == "archer" ? archerShop : mageShop
''')
rep('''  let shopAll = !any(shop.filter(i => i.kind != "item"), i => indexOf(owned, i.id) < 0)
  let sageQuest = shopAll && !hasSage''', '''  let shopAll = !any(shop.filter(i => i.kind != "item" && i.kind != "stone"), i => indexOf(owned, i.id) < 0)
  let sageQuest = cls == "mage" && shopAll && !hasSage
  // the Warden's trial: every dungeon's boss as an archer, the shop bought out, ten daily quests
  let arBosses = count(["ruins", "caves", "keep", "shrine", "tower", "rift", "throne"], d => indexOf(atro, d) >= 0)
  let arQuests = get(stats, "adaily", 0)
  let wardenReady = isArcher && !hasWarden && arBosses >= 7 && shopAll && arQuests >= 10
  let rebirthReady = cls == "mage" && indexOf(trophies, "eclipse") >= 0''')
rep('''            let have = it.kind != "item" && indexOf(owned, it.id) >= 0''', '''            let have = it.kind != "item" && it.kind != "stone" && indexOf(owned, it.id) >= 0''')
rep('''            let canBuy = gil >= it.price && (it.kind != "item" || ethers < 3)''', '''            let canBuy = gil >= it.price && (it.kind != "item" || ethers < 3) && (it.kind != "stone" || get(stones, it.el, 0) < 9)''')
rep(''': it.kind == "item" ? str.itemStock(it.price, ethers) : str.priceG(it.price);''', ''': it.kind == "item" ? str.itemStock(it.price, ethers) : it.kind == "stone" ? str.stoneStock(it.price, get(stones, it.el, 0)) : str.priceG(it.price);''')
rep('''                      if it.kind == "item" { ethers = ethers + 1 } else { owned = owned + [it.id] }''',
    '''                      if it.kind == "item" { ethers = ethers + 1 } else if it.kind == "stone" { stones = set(stones, it.el, get(stones, it.el, 0) + 1) } else { owned = owned + [it.id] }''')

# =====================================================================================
# shooting: an arrow instead of a Fire, for the archer
# =====================================================================================
resub(r'(?P<i> +)if mpNow >= fireCost \{\n(?P=i)  let crit = random\(\) < 0\.15\n',
      lambda m: f'{m["i"]}if isArcher ? shotEl != "none" : mpNow >= fireCost {{\n{m["i"]}  let crit = random() < critP\n', 2)
resub(r'(?P<i> +)let dmg = fireDmg \* \(crit \? 2 : 1\) \* \(echo \? 2 : 1\)\n(?P=i)mp = mpNow - \(echo \? 0 : fireCost\)\n',
      lambda m: f'''{m["i"]}let dmg = isArcher ? fireDmg * (crit ? 2 : 1) * (aimed ? 3 : 1) : fireDmg * (crit ? 2 : 1) * (echo ? 2 : 1)
{m["i"]}if isArcher {{
{m["i"]}  // an arrow from the quiver; the Warden's spirit arrows come back one time in four
{m["i"]}  if !(job == "warden" && random() < 0.25) {{
{m["i"]}    if shotEl == "plain" {{ arrows = arrows - 1 }} else {{ earr = set(earr, shotEl, get(earr, shotEl, 0) - 1) }}
{m["i"]}  }}
{m["i"]}  if aimed {{ adv = merge(adv, {{aim: false}}) }}
{m["i"]}}} else {{
{m["i"]}  mp = mpNow - (echo ? 0 : fireCost)
{m["i"]}}}
''', 2)
rep('''          shot = {at: T, tx: foePX + foeW / 2, ty: foePY + foeH / 2, crit: crit}''',
    '''          shot = {at: T, tx: foePX + foeW / 2, ty: foePY + foeH / 2, crit: crit, el: isArcher ? shotEl : ""}''')
rep('''              shot = {at: T, tx: bossCX, ty: bossCY, crit: crit}''',
    '''              shot = {at: T, tx: bossCX, ty: bossCY, crit: crit, el: isArcher ? shotEl : ""}''')
# the boss: an element's weak spot, a resisted hit
rep('''              } else if adv.bHp - dmg <= 0 {
                let reward''', '''              } else if adv.bHp - dmg * (isArcher ? elMul : 1) <= 0 {
                let reward''')
rep('''              } else {
                adv = merge(adv, {bHp: adv.bHp - dmg, bHitAt: T + 0.6})
              }''', '''              } else {
                adv = merge(adv, {bHp: adv.bHp - dmg * (isArcher ? elMul : 1), bHitAt: T + 0.6})
                if isArcher && elMul > 1 {
                  stats = set(stats, "weak", get(stats, "weak", 0) + 1)
                  say = {at: T + 0.6, text: str.weakHit, color: elCol[shotEl]}
                } else if isArcher && elMul < 1 {
                  say = {at: T + 0.6, text: str.resisted, color: #8a90b8}
                }
              }''')
rep('''                adv = merge(adv, {gAt: T + 0.6})
                say = {at: T + 0.7, text: str.guarded, color: #c4ccf4}''', '''                adv = merge(adv, {gAt: T + 0.6})
                say = {at: T + 0.7, text: eclShut ? str.eclipseShut : str.guarded, color: #c4ccf4}''')
resub(r'(?P<i> +)\} else \{\n(?P=i)  say = \{at: T, text: str\.needMp, color: #ff8a7a\}\n(?P=i)  haptic\(\)\n',
      lambda m: f'{m["i"]}}} else {{\n{m["i"]}  say = {{at: T, text: isArcher ? str.noArrows : str.needMp, color: #ff8a7a}}\n{m["i"]}  haptic()\n', 2)

# the trophy and what a boss leaves: the archer's own shelf, an element stone, the two last bosses
KILL_TROPHY = 'if indexOf(trophies, dg.id) < 0 { trophies = trophies + [dg.id] }'
KILL_NEW = '''if isArcher {
                  if indexOf(atro, dg.id) < 0 { atro = atro + [dg.id] }
                  let dropEl = dg.res == "*" || (dg.res ?? "") == "" ? "holy" : dg.res
                  stones = set(stones, dropEl, min(9, get(stones, dropEl, 0) + 1))
                } else if indexOf(trophies, dg.id) < 0 { trophies = trophies + [dg.id] }
                if bossKind == "eclipse" { say = {at: T + 1.2, text: str.eclipseFall, color: #ffe08a} }
                if bossKind == "blight" {
                  stats = set(stats, "blight", get(stats, "blight", 0) + 1)
                  say = {at: T + 1.2, text: str.blightFall, color: #c8ff8a}
                }'''
c = s.count(KILL_TROPHY)
if c != 2:
    raise SystemExit(f"kill trophy sites {c}")
s = s.replace(KILL_TROPHY, KILL_NEW)
rep('''            if fv.kind == "gold" && indexOf(trophies, "gold") < 0 { trophies = trophies + ["gold"] }
            stats = merge(stats, {kill:''', '''            if fv.kind == "gold" && !isArcher && indexOf(trophies, "gold") < 0 { trophies = trophies + ["gold"] }
            if fv.kind == "gold" && isArcher && indexOf(atro, "gold") < 0 { atro = atro + ["gold"] }
            stats = merge(stats, {kill:''')

# the side chest: sometimes an element stone for the archer
rep('''    stats = set(stats, "chest", get(stats, "chest", 0) + 1)
    haptic()
  }''', '''    stats = set(stats, "chest", get(stats, "chest", 0) + 1)
    if isArcher && random() < 0.35 {
      let se = elIds[floor(random() * 4)]
      stones = set(stones, se, min(9, get(stones, se, 0) + 1))
      say = {at: T + 1, text: str.stoneGot(elName[se]), color: elCol[se]}
    }
    haptic()
  }''')

# the arrow in flight, for the archer; the Fire for the mage
rep('''      if T >= sv.at + 0.1 && T < sv.at + 0.7 {
        let fp = (T - sv.at - 0.1) / 0.6''', '''      if (sv.el ?? "") != "" && T >= sv.at && T < sv.at + 0.6 {
        // the arrow: a streak of its element, straight and fast
        let ap = clamp((T - sv.at) / 0.5, 0, 1)
        let ax0 = hx + 6 * mpx
        let ay0 = my + 12 * mpx
        let axn = lerp(ax0, sv.tx, ap)
        let ayn = lerp(ay0, sv.ty, ap)
        let adx = sv.tx - ax0
        let ady = sv.ty - ay0
        let al = max(sqrt(adx * adx + ady * ady), 1)
        let ec = elCol[sv.el] ?? #d8c8a0
        if sv.el != "plain" {
          line(axn - adx / al * 40, ayn - ady / al * 40, axn, ayn, stroke: alpha(ec, 0.45), width: 5)
        }
        line(axn - adx / al * 18, ayn - ady / al * 18, axn, ayn, stroke: #8a5a2a, width: 2)
        path([[axn + adx / al * 5, ayn + ady / al * 5], [axn - ady / al * 3, ayn + adx / al * 3], [axn + ady / al * 3, ayn - adx / al * 3]], closed: true, fill: sv.el == "plain" ? #c8c8d0 : ec)
        rect(axn - adx / al * 18 - 2, ayn - ady / al * 18 - 2, 4, 4, fill: ec)
      }
      if (sv.el ?? "") == "" && T >= sv.at + 0.1 && T < sv.at + 0.7 {
        let fp = (T - sv.at - 0.1) / 0.6''')
rep('''      if T >= sv.at + 0.7 && T < sv.at + 1.5 {
        let pp = (T - sv.at - 0.7) / 0.8
        for k in range(8) {
          let ang = rad(k * 45)
          circle(sv.tx + cos(ang) * pp * 20, sv.ty + sin(ang) * pp * 12, 3 + pp * 5, fill: alpha(k % 2 == 0 ? #ffd860 : #ff7a30, 0.8 * (1 - pp)))''', '''      if T >= sv.at + 0.7 && T < sv.at + 1.5 {
        let pp = (T - sv.at - 0.7) / 0.8
        for k in range(8) {
          let ang = rad(k * 45)
          circle(sv.tx + cos(ang) * pp * 20, sv.ty + sin(ang) * pp * 12, 3 + pp * 5, fill: alpha((sv.el ?? "") != "" ? (elCol[sv.el] ?? #d8c8a0) : k % 2 == 0 ? #ffd860 : #ff7a30, 0.8 * (1 - pp)))''')

# =====================================================================================
# the HUD out there: the quiver, the boss's weak spot, the skills
# =====================================================================================
rep('''      if isSage {
        // Starfall, ready once a trip''', '''      if isArcher {
        // the quiver: what he shoots next and how many; tap to switch
        let qx = fx + 52
        let qc = elCol[shotEl] ?? #8a90b8
        line(qx, 40, qx + 10, 24, stroke: #8a5a2a, width: 2)
        path([[qx + 12, 21], [qx + 7, 25], [qx + 12, 27]], closed: true, fill: qc)
        rect(qx - 1, 37, 4, 4, fill: qc)
        text(shotEl == "none" ? "0" : shotEl == "plain" ? "${arrows}" : "${get(earr, shotEl, 0)}", qx + 16, 33, size: 11, color: shotEl == "none" ? #ff8a7a : qc, align: start, font: pixfont)
        // the skills, under it
        let sk = [{id: "aim", on: indexOf(owned, "aim") >= 0, c: #ffe070}, {id: "volley", on: indexOf(owned, "volley") >= 0, c: #d8c8a0}, {id: "snare", on: indexOf(owned, "snare") >= 0, c: #7ae08a}, {id: "rain", on: hasWarden, c: #b8ffcf}].filter(k => k.on)
        for k, i in sk {
          let kx = fx + 12 + i * 28
          let ky = 58
          let cost = k.id == "aim" ? 8 : k.id == "volley" ? 14 : k.id == "snare" ? 12 : 25
          let ready = mpNow >= cost && !(k.id == "rain" && av.rain == true) && !(k.id == "aim" && av.aim == true)
          circle(kx, ky, 11, fill: alpha(#000020, 0.55))
          circle(kx, ky, 11, stroke: ready ? k.c : #5a6078, width: 1.5)
          if k.id == "aim" {
            circle(kx, ky, 5, stroke: ready ? k.c : #5a6078, width: 1.5)
            line(kx - 8, ky, kx + 8, ky, stroke: ready ? k.c : #5a6078, width: 1)
            line(kx, ky - 8, kx, ky + 8, stroke: ready ? k.c : #5a6078, width: 1)
          } else if k.id == "volley" {
            for a in [-4, 0, 4] {
              line(kx - 6, ky + 4 + a * 0.3, kx + 6, ky - 4 + a, stroke: ready ? k.c : #5a6078, width: 1.5)
            }
          } else if k.id == "snare" {
            circle(kx, ky, 4, stroke: ready ? k.c : #5a6078, width: 2)
            line(kx - 7, ky + 6, kx + 7, ky - 6, stroke: ready ? k.c : #5a6078, width: 1.5)
          } else {
            path([[kx, ky - 7], [kx + 5, ky], [kx, ky + 7], [kx - 5, ky]], closed: true, fill: ready ? k.c : #5a6078)
          }
          if av.aim == true && k.id == "aim" {
            circle(kx, ky, 14 + sin(T * 6) * 2, stroke: alpha(#ffe070, 0.6), width: 1)
          }
        }
      }
      if isArcher && T >= (av.vAt ?? -100) && T - av.vAt < 0.8 {
        // the Volley: a fan of arrows
        let vp = (T - av.vAt) / 0.6
        for k in range(5) {
          let vx = lerp(fx + 40, W * 0.8, clamp(vp - k * 0.05, 0, 1))
          let vy = lerp(sceneH * 0.6, sceneH * (0.3 + k * 0.08), clamp(vp - k * 0.05, 0, 1))
          line(vx - 16, vy + 3, vx, vy, stroke: elCol[av.vEl ?? "plain"] ?? #d8c8a0, width: 2)
        }
      }
      if isArcher && T >= (av.rAt ?? -100) && T - av.rAt < 1.8 {
        // the Verdant Rain: leaves and green arrows over everything
        let rt = T - av.rAt
        for k in range(18) {
          let rp = clamp((rt - hash(k, 601) * 0.6) / 0.9, 0, 1)
          if rp > 0 && rp < 1 {
            let rx = W * (0.1 + 0.85 * hash(k, 602)) + sin(rp * 6 + k) * 10
            let ry = lerp(-10, sceneH * (0.4 + 0.5 * hash(k, 603)), rp)
            if k % 2 == 0 {
              line(rx, ry - 14, rx, ry, stroke: #b8ffcf, width: 2)
            } else {
              circle(rx, ry, 4, fill: alpha(#5ad88a, 0.9))
            }
          }
        }
        if rt < 0.3 {
          rect(0, 0, width, sceneH, fill: alpha(#c8ffd8, 0.4 * (1 - rt / 0.3)))
        }
      }
      if isSage {
        // Starfall, ready once a trip''')
rep('''        text(bossName, px0, 30, size: 11, color: #ffb0a4, align: start, font: pixfont)''',
    '''        text(bossName, px0, 30, size: 11, color: #ffb0a4, align: start, font: pixfont)
        if isArcher && bWeak != "" {
          circle(px0 + len(bossName) * 6.4 + 10, 30, 4, fill: elCol[bWeak])
          text(str.weakTo(elName[bWeak]), px0 + len(bossName) * 6.4 + 17, 30, size: 9, color: elCol[bWeak], align: start, font: pixfont)
        }''')

# taps out there: the quiver switches, the skills
KILLB = '''{I}if adv.bHp - {D} <= 0 {{
{I}  let reward = floor((50 + 4 * level + floor(random() * 25)) * (1 + 0.3 * tier) * (adv.bonus ?? 1))
{I}  gil = gil + reward
{I}  xp = xp + 30
{I}  wins = wins + 1
{I}  if indexOf(atro, dg.id) < 0 {{ atro = atro + [dg.id] }}
{I}  let dropEl = dg.res == "*" || (dg.res ?? "") == "" ? "holy" : dg.res
{I}  stones = set(stones, dropEl, min(9, get(stones, dropEl, 0) + 1))
{I}  stats = merge(stats, {{boss: get(stats, "boss", 0) + 1, flawless: get(stats, "flawless", 0) + (adv.hurtAt < adv.at ? 1 : 0), blight: get(stats, "blight", 0) + (bossKind == "blight" ? 1 : 0)}})
{I}  if bossKind == "blight" {{ say = {{at: T + 1.2, text: str.blightFall, color: #c8ff8a}} }}
{I}  adv = merge(adv, {{bHp: 0, bDeadAt: T + 0.9, bReward: reward, gil: adv.gil + reward, kills: adv.kills + 1}})
{I}}} else {{
{I}  adv = merge(adv, {{bHp: adv.bHp - {D}, bHitAt: T + 0.9}})
{I}}}
'''
KILLF = '''{I}if foeLive && fv.adv == true {{
{I}  stats = merge(stats, {{kill: get(stats, "kill", 0) + 1, golds: get(stats, "golds", 0) + (fv.kind == "gold" ? 1 : 0)}})
{I}  if fv.kind == "gold" && indexOf(atro, "gold") < 0 {{ atro = atro + ["gold"] }}
{I}  adv = merge(adv, {{gil: adv.gil + fv.reward, kills: adv.kills + 1}})
{I}  gil = gil + fv.reward
{I}  wins = wins + 1
{I}  xp = xp + (fv.kind == "gold" ? 10 : 3)
{I}  foe = merge(foe, {{hp: 0, deadAt: T + 0.9, x: foePX, y: foePY}})
{I}}}
'''
I = '            '
skill_taps = f'''        }} else if mode == "adventure" && isArcher && x >= fx + 46 && x <= fx + 86 && y >= 18 && y <= 44 {{
          // the quiver: the next kind of arrow he has
          let kinds = ["plain"] + elIds
          let cur = indexOf(kinds, ammo)
          let nxt = range(1, 6).map(k => kinds[(cur + k) % 5]).filter(e => e == "plain" ? arrows > 0 : get(earr, e, 0) > 0)
          if len(nxt) > 0 {{
            ammo = nxt[0]
            say = {{at: T, text: str.ammoNow(elName[nxt[0]]), color: elCol[nxt[0]]}}
          }}
        }} else if mode == "adventure" && isArcher && !adv.fainted && y >= 46 && y <= 70 && x >= fx && x <= fx + 12 + 4 * 28 {{
          let sk = ["aim", "volley", "snare", "rain"].filter(k => k == "rain" ? hasWarden : indexOf(owned, k) >= 0)
          let si = floor((x - fx) / 28)
          let kid = si < len(sk) ? sk[si] : ""
          let cost = kid == "aim" ? 8 : kid == "volley" ? 14 : kid == "snare" ? 12 : 25
          if kid == "" {{
          }} else if kid == "rain" && adv.rain == true {{
            say = {{at: T, text: str.rainSpent, color: #c4ccf4}}
          }} else if kid == "aim" && adv.aim == true {{
            say = {{at: T, text: str.skillOnce, color: #c4ccf4}}
          }} else if mpNow < cost {{
            say = {{at: T, text: str.needMp, color: #ff8a7a}}
          }} else if kid == "aim" {{
            mp = mpNow - cost
            adv = merge(adv, {{aim: true}})
            say = {{at: T, text: str.focusUp, color: #ffe070}}
            haptic()
          }} else if kid == "snare" {{
            mp = mpNow - cost
            adv = merge(adv, {{snUntil: T + 5, bNext: max(adv.bNext, T + 5)}})
            say = {{at: T, text: str.snareGo, color: #7ae08a}}
            haptic()
          }} else if kid == "volley" {{
            if shotEl == "none" {{
              say = {{at: T, text: str.noArrows, color: #ff8a7a}}
            }} else {{
              // three arrows at once: every monster, and the boss for three shots of the arrow's element
              mp = mpNow - cost
              if shotEl == "plain" {{ arrows = arrows - 1 }} else {{ earr = set(earr, shotEl, get(earr, shotEl, 0) - 1) }}
              adv = merge(adv, {{vAt: T, vEl: shotEl}})
              say = {{at: T, text: str.volleyGo, color: elCol[shotEl]}}
{KILLF.format(I=I)}              if bossLive && !bGuard {{
{KILLB.format(I=I + '  ', D='arrowDmg * 3 * elMul')}              }}
              haptic()
            }}
          }} else if kid == "rain" {{
            // the Warden's Verdant Rain: everything, five arrows' worth, never resisted
            mp = mpNow - cost
            adv = merge(adv, {{rain: true, rAt: T}})
            say = {{at: T, text: str.rainGo, color: #b8ffcf}}
{KILLF.format(I=I)}            if bossLive {{
{KILLB.format(I=I + '  ', D='arrowDmg * 5 * max(elMul, 1)')}            }}
            haptic()
          }}
        }} else if mode == "adventure" && isSage && !adv.fainted && x >= fx + 50'''
rep('''        } else if mode == "adventure" && isSage && !adv.fainted && x >= fx + 50''', skill_taps)

# =====================================================================================
# the Eclipse and the Hollow King, drawn
# =====================================================================================
rep('''            let art = bossKind == "golem" ? golemArt : bossKind == "wyrm" ? wyrmArt : chaosArt''',
    '''            let art = bossKind == "golem" ? golemArt : bossKind == "wyrm" ? wyrmArt : bossKind == "blight" ? blightArt : chaosArt''')
rep('''            let apal = hitB ?''', '''            let apal = bossKind == "blight" && !hitB ? {k: alpha(#120a06, fadeB), B: alpha(#4a3424, fadeB), b: alpha(#2e2018, fadeB), e: alpha(elCol[blightEl], fadeB), H: alpha(mix(#1a0a06, elCol[blightEl], 0.25 + 0.15 * sin(T * 4)), fadeB)} : hitB ?''')
rep('''          if bossKind != "bomb" {
            // its art, scaled to the bomb's size; white for a moment when hit''', '''          if bossKind == "eclipse" {
            // the Eclipse: a dark sun; its corona turns while open, and closes over it
            let open = !eclShut
            if open {
              for k in range(12) {
                let ra = rad(k * 30 + T * 25)
                let r1 = rr * 1.05
                let r2 = rr * (1.55 + 0.12 * sin(T * 5 + k))
                path([[bossCX + cos(ra - 0.12) * r1, bossCY + sin(ra - 0.12) * r1], [bossCX + cos(ra) * r2, bossCY + sin(ra) * r2], [bossCX + cos(ra + 0.12) * r1, bossCY + sin(ra + 0.12) * r1]], closed: true, fill: alpha(hitB ? #ffffff : #ffc040, 0.85 * fadeB))
              }
              circle(bossCX, bossCY, rr * 1.2, fill: radial(bossCX, bossCY, rr * 1.2, [alpha(#fff0b0, 0.7 * fadeB), alpha(#ffb020, 0)]))
            }
            circle(bossCX, bossCY, rr, fill: alpha(hitB ? #ffffff : #0a0612, fadeB))
            circle(bossCX, bossCY, rr, stroke: alpha(open ? #ffe08a : #6a5a8a, fadeB), width: 2.5)
            circle(bossCX + rr * 0.15, bossCY - rr * 0.1, rr * 0.22, fill: alpha(bWind ? #ff4040 : open ? #ffb020 : #8a2a4a, fadeB))
            circle(bossCX + rr * 0.15, bossCY - rr * 0.1, rr * 0.09, fill: alpha(#fff8e0, fadeB))
          } else if bossKind != "bomb" {
            // its art, scaled to the bomb's size; white for a moment when hit''')
rep('''          if chaosWoke && !dead {''', '''          if bossKind == "blight" && !dead {
            // the Hollow King's aura, in the color of its weak spot
            circle(bossCX, bossCY, rr * 1.7, fill: radial(bossCX, bossCY, rr * 1.7, [alpha(elCol[blightEl], 0.25 + 0.1 * sin(T * 3)), alpha(elCol[blightEl], 0)]))
          }
          if snared && !dead {
            for k in range(4) {
              let va = rad(k * 90 + T * 40)
              path([[bossCX + cos(va) * rr * 1.3, bossCY + sin(va) * rr * 1.3], [bossCX + cos(va + 0.8) * rr * 0.6, bossCY + sin(va + 0.8) * rr * 0.6], [bossCX + cos(va + 1.6) * rr * 1.3, bossCY + sin(va + 1.6) * rr * 1.3]], stroke: #5ad88a, width: 2.5)
            }
          }
          if chaosWoke && !dead {''')

# =====================================================================================
# trophies: ten each; the archer's on his own shelf
# =====================================================================================
rep('''  let trophyIds = ["ruins", "caves", "keep", "shrine", "gold", "tower", "rift", "throne", "sage"]''',
    '''  let trophyIds = cls == "archer" ? ["ruins", "caves", "keep", "shrine", "gold", "tower", "rift", "throne", "warden", "blight"] : ["ruins", "caves", "keep", "shrine", "gold", "tower", "rift", "throne", "sage", "eclipse"]
  let troShown = D.trophies ?? (cls == "archer" ? atro : trophies)''')
rep('''          for k in range(9) {
            let id = trophyIds[k]
            let cx2 = k < 5 ? tcX0 + tw * (k + 0.5) / 5 : tcX0 + tw * (k - 5 + 0.5) / 4''', '''          for k in range(10) {
            let id = trophyIds[k]
            let cx2 = k < 5 ? tcX0 + tw * (k + 0.5) / 5 : tcX0 + tw * (k - 5 + 0.5) / 5''')
rep('''            let got = indexOf(D.trophies ?? trophies, id) >= 0''', '''            let got = indexOf(troShown, id) >= 0''')
rep('''            } else if id == "sage" {''', '''            } else if id == "eclipse" {
              // the broken eclipse: a dark disc in a gold ring
              circle(cx2, by2 - 3.5 * mpx, 3.4 * mpx, fill: #ffc040)
              circle(cx2, by2 - 3.5 * mpx, 2.6 * mpx, fill: #140c1a)
            } else if id == "warden" {
              // a leaf of the World Tree
              path([[cx2, by2 - 7 * mpx], [cx2 + 2.8 * mpx, by2 - 3.5 * mpx], [cx2, by2], [cx2 - 2.8 * mpx, by2 - 3.5 * mpx]], closed: true, fill: #5ad88a)
              line(cx2, by2 - 6.5 * mpx, cx2, by2 - 0.5 * mpx, stroke: #2a7a4a, width: 1)
            } else if id == "blight" {
              // the Hollow King's seed
              circle(cx2, by2 - 3 * mpx, 3 * mpx, fill: #4a3424)
              rect(cx2 - 3 * mpx, by2 - 6.5 * mpx, 6 * mpx, 2 * mpx, radius: mpx, fill: #6a4a2a)
              circle(cx2, by2 - 3 * mpx, 1 * mpx, fill: #c8ff8a)
            } else if id == "sage" {''')
rep('''          let tro = D.trophies ?? trophies''', '''          let tro = troShown''')
rep('''            let cx2 = tcX0 + tw * 2.5 / 4''', '''            let cx2 = tcX0 + tw * 2.5 / 5''')
rep('''[str.recTrophies, str.trophyCount(len(trophies), len(trophyIds))]''', '''[str.recTrophies, str.trophyCount(len(troShown), len(trophyIds))]''')

# the map: only the class's dungeons, each with its weak spot for the archer
rep('''          for d in dungeons {
            let open = level >= d.lv
            let beat = indexOf(trophies, d.id) >= 0''', '''          for d in classDg {
            let open = level >= d.lv
            let beat = indexOf(troShown, d.id) >= 0''')
rep('''                Text { text: open ? d.boss : str.mapLocked(d.lv); font: pixfont; fontSize: 11; color: open ? #ffb0a4 : #8a90b8 }''',
    '''                Text { text: open ? d.boss : str.mapLocked(d.lv); font: pixfont; fontSize: 11; color: open ? #ffb0a4 : #8a90b8 }
                if isArcher && open && (d.weak ?? "") != "" {
                  Text { text: str.weakTo(d.id == "blight" ? str.elFire + " → " + str.elHoly + " → " + str.elBolt : elName[d.weak]); font: pixfont; fontSize: 11; color: elCol[d.weak] }
                }''')

# =====================================================================================
# deeds, dailies
# =====================================================================================
rep('''    {id: "sage", t: str.dSage, d: str.dSageD, v: get(stats, "starKill", 0), n: 1, g: 1500, x: 300}''', '''    {id: "sage", t: str.dSage, d: str.dSageD, v: get(stats, "starKill", 0), n: 1, g: 1500, x: 300},
    {id: "fletch", t: str.dFletch, d: str.dFletchD(200), v: get(stats, "fletch", 0), n: 200, g: 300, x: 80},
    {id: "weak", t: str.dWeak, d: str.dWeakD(50), v: get(stats, "weak", 0), n: 50, g: 400, x: 100},
    {id: "wood", t: str.dWood, d: str.dWoodD(30), v: get(stats, "wood", 0), n: 30, g: 300, x: 80},
    {id: "blight", t: str.dBlight, d: str.dBlightD, v: get(stats, "blight", 0), n: 1, g: 2500, x: 500}''')
rep('''                      stats = set(stats, "daily", get(stats, "daily", 0) + 1)''', '''                      stats = set(stats, "daily", get(stats, "daily", 0) + 1)
                      if isArcher { stats = set(stats, "adaily", get(stats, "adaily", 0) + 1) }''')

# =====================================================================================
# the Status page: the rebirth, the archer's record, the path beyond
# =====================================================================================
rep('''      if tab == "status" {
        Column {''', '''      if tab == "status" && rebirthReady {
        Column {
          gap: 8
          padding: 14
          background: linear(0, 0, 0, 1, [#ffd060, #b8602a, #3a1a0a])
          border: 2
          borderColor: #fff4c0
          radius: 6
          Text { text: str.rebirthTitle; font: pixfont; fontSize: 14; color: #fff8e0 }
          Text { text: str.rebirthText; font: pixfont; fontSize: 11; color: #fff4e0 }
          Button {
            text: T - rebirthAsk < 6 && rebirthAsk <= T ? str.rebirthSure : str.rebirthGo
            color: #fff8e0
            onTap: {
              if T - rebirthAsk < 6 && rebirthAsk <= T {
                // a new life: the mage's own is kept, the archer begins
                mageXp = xp
                mageJob = job
                mageRobe = robe
                xp = 0
                cls = "archer"
                job = "archer"
                robe = "default"
                owned = owned + ["archer"]
                arrows = 30
                wood = 3
                grove = [nowS - 3000, nowS - 1500, nowS]
                ammo = "plain"
                mp = 9
                rebirthAt = T
                tab = "status"
                close()
                haptic()
              } else {
                rebirthAsk = T
              }
            }
          }
        }
      }
      if tab == "status" && isArcher && indexOf(atro, "blight") >= 0 {
        Column {
          gap: 6
          padding: 14
          background: linear(0, 0, 0, 1, [#2a4a2a, #121c12])
          border: 2
          borderColor: #c8ff8a
          radius: 6
          Text { text: str.nextPath; font: pixfont; fontSize: 14; color: #c8ff8a }
          Text { text: str.nextPathText; font: pixfont; fontSize: 11; color: #e0ffd0 }
        }
      }
      if tab == "status" {
        Column {''')
rep('''[str.recFire, str.fireCostLine(fireCost)], [str.recEthers, str.etherCount(ethers)], [str.recPhoenix, "${phoenix}/1"]] + (sageQuest ? [[str.recSage, "${len(sageStars)}/7"]] : [])''',
    '''[isArcher ? str.recShot : str.recFire, isArcher ? "${arrowDmg}" : str.fireCostLine(fireCost)], [str.recEthers, str.etherCount(ethers)], [str.recPhoenix, "${phoenix}/1"]] + (sageQuest ? [[str.recSage, "${len(sageStars)}/7"]] : []) + (isArcher ? [[str.recArrows, "${arrows}/${quiverCap}"], [str.recElArrows, str.elCounts(get(earr, "fire", 0), get(earr, "ice", 0), get(earr, "bolt", 0), get(earr, "holy", 0))], [str.recWood, "${wood}"], [str.recStones, str.elCounts(get(stones, "fire", 0), get(stones, "ice", 0), get(stones, "bolt", 0), get(stones, "holy", 0))]] : []) + (isArcher && !hasWarden ? [[str.recWarden, str.wardenTrial(arBosses, shopAll ? "✓" : "…", arQuests)]] : [])''')

open(p, 'w').write(s)
print("ok")
