# the mage's elements: Fire, and seven tomes; picked on the skill bar, cast with the same tap
import re
import elart as ea
t=open('w90.owl').read()
src=open('p54_creatures.py').read(); ns={}
exec('import base64,io\nfrom PIL import Image\n'+src[src.index('def asset('):src.index('W,H=cr.W')],ns)
asset,draw=ns['asset'],ns['draw']
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:150]); t=t.replace(a,b)
E=ea.ELS
rep('  let spSheet = {','  // the mage\'s elements, a row each: four frames of it in flight, then its icon\n'+asset('elSheet',[[ea.art(e,n) for n in range(5)] for e in E],ea.N,ea.N)+'  let spSheet = {')
rep('      itemFira: ','      mNames: ["Fire", "Blizzard", "Thunder", "Water", "Aero", "Stone", "Dark", "Holy"]\n      mTome: e => "${e} tome: a new element"\n      itemFira: ')
rep('  // which arrows he shoots:','  // the element the mage casts\n  state mEl = "fire" persist\n  // which arrows he shoots:')
# ---- what he knows, what he casts, and how each boss takes it
rep('  let bWeak = isDruid ? dWeak : ','''  // the mage's elements: Fire from the start, the rest from tomes. Each is one boss's weak spot, half again as hard; none shrugs off Fire
  let mEls = [%s]
  let mKnown = cls != "mage" ? [] : mEls.filter(e => e == "fire" || indexOf(owned, "m-" + e) >= 0)
  let mSpell = cls != "mage" ? "" : indexOf(mKnown, mEl) >= 0 ? mEl : "fire"
  let mNameOf = {fire: str.mNames[0], ice: str.mNames[1], bolt: str.mNames[2], water: str.mNames[3], wind: str.mNames[4], rock: str.mNames[5], dark: str.mNames[6], holy: str.mNames[7]}
  let mCol = mSpell == "" || mSpell == "fire" ? #ff9a3a : elCol[mSpell]
  let mWeakOf = {ruins: "fire", caves: "rock", keep: "water", shrine: "bolt", tower: "ice", rift: "wind", throne: "dark", eclipse: "holy"}
  let mResOf = {ruins: "ice", caves: "bolt", keep: "wind", shrine: "water", tower: "rock", rift: "dark", throne: "bolt", eclipse: "dark"}
  // with Fire alone, every fight is as it always was
  let mWeak = len(mKnown) > 1 ? get(mWeakOf, dg.id, "") : ""
  let mMul = mSpell == "" || mWeak == "" ? 1 : mSpell == mWeak ? 1.5 : mSpell == get(mResOf, dg.id, "") ? 0.5 : 1
  let mFoeWeak = {slime: "bolt", bat: "wind", goblin: "ice", zombie: "holy"}
  let bWeak = cls == "mage" ? mWeak : isDruid ? dWeak : '''%', '.join('"%s"'%e for e in E))
rep('  let fireCost = isKnight ? 1 : hasFiraga ? 10 : hasFira ? 6 : 4\n','  let fireBase = isKnight ? 1 : hasFiraga ? 10 : hasFira ? 6 : 4\n  let fireCost = fireBase + (mSpell == "" || mSpell == "fire" ? 0 : 2)\n')
# ---- the tomes; the Sage's quest doesn't ask for them
pr=dict(ice=600,bolt=600,water=600,wind=600,rock=600,dark=800,holy=800)
rep('    {id: "firaga", kind: "spell", name: str.itemFiraga, price: 1800}\n','    {id: "firaga", kind: "spell", name: str.itemFiraga, price: 1800},\n'+',\n'.join('    {id: "m-%s", kind: "spell", tome: true, name: str.mTome(str.mNames[%d]), price: %d}'%(e,E.index(e),p) for e,p in pr.items())+'\n')
rep('let shopAll = !any(shop.filter(i => ','let shopAll = !any(shop.filter(i => i.tome == null && ')
# ---- the bar: on a small tile one button that steps through them
rep('  let trList = !(cTrain || kTrain || mode == "adventure") ? [] : (isKnight ?','  let trList = !(cTrain || kTrain || mode == "adventure") ? [] : (len(mKnown) > 1 ? (hudTall ? mKnown : [mSpell]).map(e => {id: "m-" + e, el: e, c: elCol[e], cost: fireBase + (e == "fire" ? 0 : 2)}) : []) + (isKnight ?')
rep('      } else if isDruid && mode == "adventure" && !adv.fainted && (skHit == "howl"','''      } else if any(mKnown, e => skHit == "m-" + e) {
        // the element he casts from now on
        let pick = mKnown.find(e => skHit == "m-" + e)
        let nextEl = hudTall ? pick : mKnown[(indexOf(mKnown, pick) + 1) % len(mKnown)]
        mEl = nextEl
        say = {at: T, text: mNameOf[nextEl], color: elCol[nextEl]}
        haptic()
      } else if isDruid && mode == "adventure" && !adv.fainted && (skHit == "howl"''')
rep('        let on6 = far ? (','        let on6 = k.id == "m-" + mSpell ? true : far ? (')
rep('k.el != null && k.el == dWeak ? 3 : 1.5)','k.el != null && k.el == bWeak ? 3 : 1.5)')
px='(1.5 * r6 / %d)'%ea.N
rep('        if k.ico != null {\n          clip(kx - 0.86 * r6','        if indexOf(mEls, k.el ?? "") >= 0 && k.ico == null {\n          layer(mpNow >= k.cost ? 1 : 0.4) { '+draw('elSheet',5,8,ea.N,ea.N,'4','indexOf(mEls, k.el)','kx - 0.75 * r6','trY - 0.75 * r6',px)+' }\n        } else if k.ico != null {\n          clip(kx - 0.86 * r6')
# ---- the cast: monsters, bosses, the dummy
rep('tx: foePX + foeW / 2, ty: foePY + foeH / 2, crit: crit, el: isArcher ? shotEl : ""}','tx: foePX + foeW / 2, ty: foePY + foeH / 2, crit: crit, el: isArcher ? shotEl : mSpell}')
rep('tx: bossCX, ty: bossCY, crit: crit, el: isArcher ? shotEl : ""}','tx: bossCX, ty: bossCY, crit: crit, el: isArcher ? shotEl : mSpell}')
rep('el: isArcher ? (shotEl == "none" ? "plain" : shotEl) : ""}','el: isArcher ? (shotEl == "none" ? "plain" : shotEl) : mSpell}')
a='          let dmg = isArcher ? fireDmg * (crit ? 2 : 1) * (aimed ? 3 : 1) : fireDmg * (crit ? 2 : 1) * (echo ? 2 : 1)\n'
i=t.index('      } else if skHit == "" && foeTap && tapX'); j=t.index(a,i); assert j-i<500
t=t[:j]+'          let sore = mSpell != "" && mSpell == get(mFoeWeak, fv.kind, "")\n'+a[:-1]+' * (sore ? 2 : 1)\n'+t[j+len(a):]
j=t.index('            say = {at: T + 0.3, text: str.echoCast, color: #c8f4ff}\n          }\n',j); k='            say = {at: T + 0.3, text: str.echoCast, color: #c8f4ff}\n          }'
t=t[:j]+k+' else if sore {\n            say = {at: T + 0.6, text: str.weakHit, color: elCol[mSpell]}\n          }'+t[j+len(k):]
rep('bHp: max(0, adv.bHp - dmg * (isArcher ? elMul : 1))','bHp: max(0, adv.bHp - dmg * (isArcher ? elMul : mMul))')
rep('''                  say = {at: T + 0.6, text: str.resisted, color: #8a90b8}
                }
              }
              haptic()
            } else {
              say = {at: T, text: isArcher ? str.noArrows''','''                  say = {at: T + 0.6, text: str.resisted, color: #8a90b8}
                } else if !isArcher && mMul != 1 && !echo {
                  say = {at: T + 0.6, text: mMul > 1 ? str.weakHit : str.resisted, color: mMul > 1 ? elCol[mSpell] : #8a90b8}
                }
              }
              haptic()
            } else {
              say = {at: T, text: isArcher ? str.noArrows''')
# ---- which weak spot, in the fight and on the map
rep('        if wild && bWeak != "" {\n          let weakT = str.weakTo(elName[bWeak])','        if bWeak != "" && (wild || cls == "mage") {\n          let weakT = str.weakTo(wild ? elName[bWeak] : mNameOf[bWeak])')
rep('                if isArcher && open && (d.weak ?? "") != "" {','                if len(mKnown) > 1 && open && get(mWeakOf, d.id, "") != "" {\n                  Text { text: str.weakTo(mNameOf[get(mWeakOf, d.id, "")]); font: pixfont; fontSize: 11; color: elCol[get(mWeakOf, d.id, "")] }\n                }\n                if isArcher && open && (d.weak ?? "") != "" {')
# ---- how it looks: the staff's glow and sweep, what's drawn in to it, what flies, what it does
rep('isSage ? #8ae0ff : #ff9a3a\n','isSage ? #8ae0ff : mCol\n'); rep('isSage ? #c8f4ff : #ff9a3a\n','isSage ? #c8f4ff : mCol\n',2); rep('stroke: alpha(#ff9a3a, 0.6 * (1 -','stroke: alpha(mCol, 0.6 * (1 -',2)
rep('fill: alpha(k % 2 == 0 ? #ffd860 : #ff7a30, 1 - gk * 0.7))','fill: alpha(k % 2 == 0 ? mix(mCol, #ffffff, 0.5) : mCol, 1 - gk * 0.7))')
rep('el: isArcher ? sv.el ?? "plain" : isDruid ? "rock" : "fire", q:','el: isArcher ? sv.el ?? "plain" : isDruid ? "rock" : (sv.el ?? "") == "" ? "fire" : sv.el, q:')
rep('''        } else if fp > 0 {
          // a ball of fire,''','''        } else if fp > 0 && indexOf(mEls, sv.el ?? "fire") > 0 {
          // another element: what it trails, its light, and itself
          let eRow = indexOf(mEls, sv.el)
          let ec6 = elCol[sv.el]
          let exN = lerp(ox, atkX, fp)
          let eyN = lerp(oy, atkY, fp) - sin(fp * 3.1416) * 14
          for k in [8, 7, 6, 5, 4, 3, 2, 1] {
            let q = fp - k * 0.045
            if q > 0 {
              let jy = (hash(k, floor(T * 14)) - 0.5) * fr * 1.5
              let tx6 = lerp(ox, atkX, q)
              let ty6 = lerp(oy, atkY, q) - sin(q * 3.1416) * 14
              let ts = fr * (0.5 - k * 0.045)
              let ta = 0.75 - k * 0.07
              if sv.el == "water" {
                circle(tx6, ty6 + jy * 0.6 + k * 0.3 * mpx, ts, fill: alpha(k % 2 == 0 ? #9ad0ff : #2a74e0, ta))
              } else if sv.el == "dark" {
                circle(tx6, ty6 + jy * 0.4, ts * 1.7, fill: alpha(k % 2 == 0 ? #1c0c34 : #42206e, ta))
              } else if sv.el == "wind" {
                line(tx6 - atkD * fr, ty6 + jy, tx6 + atkD * fr * 0.8, ty6 + jy, stroke: alpha(#c8fff0, ta * 0.8), width: 0.9 * mpx)
              } else if sv.el == "bolt" {
              } else {
                // splinters of ice, chips of stone, sparks of light
                path([[tx6, ty6 + jy - ts * 1.3], [tx6 + ts * 0.8, ty6 + jy], [tx6, ty6 + jy + ts * 1.3], [tx6 - ts * 0.8, ty6 + jy]], closed: true, fill: alpha(k % 2 == 0 ? mix(ec6, #ffffff, 0.5) : sv.el == "rock" ? #6e5e48 : ec6, ta))
              }
            }
          }
          if sv.el == "bolt" {
            // the staff still feeds it
            let zz6 = range(7).map(n => [lerp(ox, exN, n / 6), lerp(oy, eyN, n / 6) + (n == 0 || n == 6 ? 0 : (hash(n, floor(T * 22)) - 0.5) * 16 * mpx)])
            path(zz6, stroke: alpha(#ffe040, 0.8), width: 2 * mpx)
            path(zz6, stroke: #ffffff, width: 0.8 * mpx)
          }
          if sv.el != "rock" { circle(exN, eyN, fr * 2.6, fill: radial(exN, eyN, fr * 2.6, [alpha(mix(ec6, #ffffff, sv.el == "dark" ? 0 : 0.3), 0.65), alpha(ec6, 0.25), alpha(ec6, 0)])) }
          translate(exN, eyN) { scale(atkD, 1, 0, 0) { @@ } }
        } else if fp > 0 {
          // a ball of fire,'''.replace('@@',draw('elSheet',5,8,ea.N,ea.N,'floor(T * 16) % 4','eRow','-1.2 * fr','-1.2 * fr','(2.4 * fr / %d)'%ea.N)))
open('w90.owl','w').write(t)
