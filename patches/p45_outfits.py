import re
t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]); t=t.replace(a,b)
rep('      jobKnight: "KNIGHT"\n','''      jobKnight: "KNIGHT"
      jobKDark: "DARK KNIGHT"
      jobKGold: "GOLDEN KNIGHT"
      kDark: "Dark Knight"
      kGold: "Golden Knight"
      kCapes: ["Crimson cape", "Azure cape", "Emerald cape", "Violet cape"]
''')
rep('  let knightShop = [\n','''  let knightShop = [
    {id: "kn-azure", kind: "robe", name: str.kCapes[1], price: 150},
    {id: "kn-emerald", kind: "robe", name: str.kCapes[2], price: 220},
    {id: "kn-violet", kind: "robe", name: str.kCapes[3], price: 300},
    {id: "kn-dark", kind: "job", name: str.kDark, price: 450},
    {id: "kn-gold", kind: "job", name: str.kGold, price: 550},
''')
rep('.filter(j => isDruid && indexOf(owned, j.id) >= 0)\n','.filter(j => isDruid && indexOf(owned, j.id) >= 0) + [{id: "knight", name: str.classKnight}, {id: "kn-dark", name: str.kDark}, {id: "kn-gold", name: str.kGold}].filter(j => isKnight && (j.id == "knight" || indexOf(owned, j.id) >= 0))\n')
rep('.filter(r => isDruid && (r.id == "default" || indexOf(owned, r.id) >= 0))\n','.filter(r => isDruid && (r.id == "default" || indexOf(owned, r.id) >= 0)) + [{id: "default", name: str.kCapes[0]}, {id: "kn-azure", name: str.kCapes[1]}, {id: "kn-emerald", name: str.kCapes[2]}, {id: "kn-violet", name: str.kCapes[3]}].filter(r => isKnight && (r.id == "default" || indexOf(owned, r.id) >= 0))\n')
rep('let jobName = {knight: str.jobKnight,','let jobName = {knight: str.jobKnight, "kn-dark": str.jobKDark, "kn-gold": str.jobKGold,')
rep('  let jobPal = job == "knight" ?','  let jobPal = cls == "knight" ?')
# ---- his armor by job, his cape by what he wears over it
i=t.index('  let hdPal = {'); e=t.index('\n',i); base=t[i+len('  let hdPal = '):e]
t=t[:i]+'''  let hdPal = merge(%s,
    job == "kn-dark" ? {A: #08080e, B: #15151f, C: #242432, D: #38384a, E: #525268, F: #7a7a96, G: #b8b8d8, a: #08080c, b: #14141a, c: #242432, d: #3c3c4c, x: #4a0e18, y: #a8303a, z: #ff6a60, e: #e02030, w: #ffd0c0, f: #8a1020, r: #14060a, s: #2a0c14, t: #4a1420, u: #6e1e2a, v: #9a2e38} : job == "kn-gold" ? {A: #3a2408, B: #6a4410, C: #98681a, D: #c8942c, E: #e8b848, F: #ffd870, G: #fff8d0, x: #66708a, y: #c4d0e4, z: #ffffff, r: #7a7a90, s: #a8a8bc, t: #d0d0de, u: #ececf4, v: #ffffff} : {},
    robe == "kn-azure" ? {r: #0a1a4a, s: #142e7a, t: #1e48a8, u: #3468cc, v: #5c94ec} : robe == "kn-emerald" ? {r: #0a3018, s: #125028, t: #1c743a, u: #329a50, v: #5cc878} : robe == "kn-violet" ? {r: #280c4a, s: #421a7a, t: #6028a8, u: #8044cc, v: #ac74ec} : {})'''%base+t[e:]
# his arms, drawn apart, in the same metal
for a,b,n in (('[hdx, hdy]], stroke: #555d74','[hdx, hdy]], stroke: hdPal.C',2),('circle(elX, elY, 1.35 * m, fill: #555d74)','circle(elX, elY, 1.35 * m, fill: hdPal.C)',2),('hdy - 0.5 * m]], stroke: #a2acc0','hdy - 0.5 * m]], stroke: hdPal.E',2),('circle(hdx, hdy, 1.9 * m, fill: #7c869e','circle(hdx, hdy, 1.9 * m, fill: hdPal.D',2),('0.7 * m, fill: #c8d0de)','0.7 * m, fill: hdPal.F)',2),('stroke: #98a2b4, width: 3 * mpx','stroke: hdPal.D, width: 3 * mpx',1),('3.6 * mpx, radius: mpx, fill: #6a7488','3.6 * mpx, radius: mpx, fill: hdPal.C',1)): rep(a,b,n)
# the companions' skills came after the quests that ask for the whole shop: those don't count them
rep('let shopAll = !any(shop.filter(i => i.kind != "item"','let shopAll = !any(shop.filter(i => indexOf(["pom-blast", "falcon-dive", "eagle-gale"], i.id) < 0 && i.kind != "item"')
open('w90.owl','w').write(t)
