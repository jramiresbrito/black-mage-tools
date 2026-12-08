# the Archer picks his arrows at home too
import sys
p=sys.argv[1]; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:100]); t=t.replace(a,b)
i=t.index('          // the quiver: the next kind of arrow he has\n'); j=t.index('        } else if mode == "adventure" && isArcher && !adv.fainted && abs(y - skY)',i)
t=t[:i]+'          // the quiver: the next kind of arrow he has\n          ammoNext = true\n'+t[j:]
rep('  state ammo = "plain" persist\n','  state ammo = "plain" persist\n  // the quiver tapped, out there or at home\n  state ammoNext = false\n')
rep('  // an Ether drunk\n  when drink >= 0 {','''  when ammoNext {
    ammoNext = false
    let kinds = ["plain"] + elIds
    let cur = indexOf(kinds, ammo)
    let nxt = range(1, 6).map(k => kinds[(cur + k) % 5]).filter(e => e == "plain" ? arrows > 0 : get(earr, e, 0) > 0)
    if len(nxt) > 0 {
      ammo = nxt[0]
      say = {at: T, text: str.ammoNow(elName[nxt[0]]), color: elCol[nxt[0]]}
    }
  }
  // an Ether drunk
  when drink >= 0 {''')
rep('  let shX = fx + (job == "sage" ? 94 : 64)\n','''  let shX = fx + (job == "sage" ? 94 : 64)
  // the Archer's quiver at home, where "go home" is out there
  let hqW = 44
  let hqX = W - wall - hqW - 4
  let hqY = 5
''')
a='      } else if isDruid && mode == "adventure" && foeTap && tapX'
rep(a,'''      } else if isArcher && mode != "adventure" && x >= hqX - 4 && y <= hqY + 26 {
        // the quiver, at home
        ammoNext = true
        haptic()
'''+a)
rep('el: isArcher ? "plain" : ""}','el: isArcher ? (shotEl == "none" ? "plain" : shotEl) : ""}')
rep('          // the dummy: Fire for practice, a point of XP a hit, twenty a day\n','          // the dummy: Fire or any arrow (it comes back) for practice, a point of XP a hit, twenty a day\n')
a='      if T >= rebirthAt && T - rebirthAt < 5 {\n'
rep(a,'''      if isArcher {
        // the quiver: the arrow he'll shoot, and how many he has
        let hqC = elCol[shotEl] ?? #8a90b8
        rect(hqX, hqY, hqW, 22, radius: 5, fill: #f4f4fc)
        rect(hqX + 1.2, hqY + 1.2, hqW - 2.4, 19.6, radius: 4, fill: #1a1430)
        line(hqX + 7, hqY + 16, hqX + 16, hqY + 7, stroke: hqC, width: 2)
        path([[hqX + 19, hqY + 4], [hqX + 17.5, hqY + 9.5], [hqX + 13.5, hqY + 5.5]], closed: true, fill: hqC)
        text(shotEl == "none" ? "0" : shotEl == "plain" ? "${arrows}" : "${get(earr, shotEl, 0)}", hqX + 31, hqY + 11, size: 12, color: shotEl == "none" ? #ff8a7a : hqC, align: center, font: pixfont)
      }
'''+a)
rep('      n82b: "','      n82c: "The Archer changes arrows at home too: tap the quiver at the top right. The training dummy takes whichever he picked, and never uses one up."\n      n82b: "')
rep('items: [str.n82a, str.n82b]}','items: [str.n82a, str.n82b, str.n82c]}')
open(p,'w').write(t)
