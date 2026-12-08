import sys
p = sys.argv[1]; s = open(p).read()
def rep(o, n):
    global s
    assert s.count(o) == 1, o[:80]
    s = s.replace(o, n)
rep('version: "6.0"', 'version: "7.0"')
rep('''      d5dec: "5 Dec 2026"''', '''      d5dec: "5 Dec 2026"
      d6dec: "6 Dec 2026"
      n70a: "The Eclipse waits past the Crystal Throne for a Sage of LV 20. It shuts its eye and turns your spells; strike while it's open. Beat it for the last trophy of the mage."
      n70b: "Then the mage is reborn as an Archer, in a grove of his own: grow trees, cut their wood at the fletching bench for arrows. Arrows, not MP, are what he fights with; MP is for his skills: Aim, Volley, Snare."
      n70c: "Every boss now has a weakness and a resistance. Element stones drop from bosses and the cellar's chest; set one on the shrine with wood for fire, ice, thunder or holy arrows. Tap the quiver to switch."
      n70d: "A falcon flies with him and a fox lives in the grove. New cloaks, bows and gear in the shop, and ten archer trophies."
      n70e: "Clear every boss, buy every piece and finish ten dailies, and the World Tree grows in the grove: tap it to become its Warden. The Hollow King waits then, and past it, a path not yet walked."''')
rep('''  let news = [
''', '''  let news = [
    {v: "7.0", date: str.d6dec, items: [str.n70a, str.n70b, str.n70c, str.n70d, str.n70e]},
''')
# asleep in the hammock: a leaf-green blanket, not the mage's red one
rep('''        rect(bedCX - sprH / 2 + 20.5 * mpx, bedCY - sprW * 0.38, sprH - 20.5 * mpx + 4, sprW * 0.76, radius: 4, fill: #8a2a3a)
        rect(bedCX - sprH / 2 + 20.5 * mpx, bedCY - sprW * 0.38, 4, sprW * 0.76, fill: #c84a5a)''', '''        rect(bedCX - sprH / 2 + 20.5 * mpx, bedCY - sprW * 0.38, sprH - 20.5 * mpx + 4, sprW * 0.76, radius: 4, fill: isArcher ? #3e6e32 : #8a2a3a)
        rect(bedCX - sprH / 2 + 20.5 * mpx, bedCY - sprW * 0.38, 4, sprW * 0.76, fill: isArcher ? #6aa04a : #c84a5a)''')
open(p, 'w').write(s); print("ok")
