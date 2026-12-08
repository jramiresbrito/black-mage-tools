import json,re
from pets import PP,FP,EP
t=open('w90.owl').read(); heads,bodies=json.load(open('chibi.json')); pets=json.load(open('pets.json'))
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]); t=t.replace(a,b)
rows=lambda a:'[\n'+',\n'.join('      "%s"'%(r.rstrip('.') or '.') for r in a)+'\n    ]'
obj=lambda d:'{\n'+',\n'.join('    %s: %s'%(k,rows(v)) for k,v in d.items())+'\n  }'
art='  // the mage, the Archer and the Druid in fine pixels: heads by hat and the way they face, bodies by what they do\n  let chHead = %s\n  let chRobe = %s\n  let chTunic = %s\n  // and who goes with them\n  let coArt = %s\n'%(obj(heads),obj(bodies['robe']),obj(bodies['tunic']),obj(pets))
P=lambda d:'{'+', '.join('%s: %s'%q for q in d.items())+'}'
art+='  let coPom = %s\n  let coFalcon = %s\n  let coEagle = %s\n'%(P(PP),P(FP),P(EP))
rep('  let hoodSides = [\n',art+'  let hoodSides = [\n')
# ---- colored from what he wears
i=t.index('  let palShut = set(pal, "e", pal.f)\n')
t=t[:i]+'''  let chDark = job == "black" || job == "sage"
  let chPal = merge({o: #0a0812, C: mix(pal.B, #000000, 0.35), D: mix(pal.B, pal.R, 0.5), E: pal.R, F: mix(pal.R, pal.r, 0.6), G: mix(pal.r, #ffffff, 0.12), U: mix(pal.d, #000000, 0.35), V: pal.d, W: pal.h, X: mix(pal.h, pal.H, 0.6), Y: pal.H, x: mix(pal.y, #000000, 0.45), y: pal.y, z: mix(pal.y, #ffffff, 0.5), l: mix(pal.s, #000000, 0.5), m: pal.s, n: mix(pal.s, #ffffff, 0.25), P: mix(pal.g, #000000, 0.4), Q: pal.g, p: pal.p ?? #fafafa, q: pal.q ?? #e8c050, j: pal.f, e: pal.e}, chDark ? {h: pal.f, i: pal.f, k: mix(pal.f, #403860, 0.35), w: mix(pal.e, #ffffff, 0.7), f: pal.e, b: pal.f, J: pal.f} : {h: mix(pal.f, #502010, 0.45), i: mix(pal.f, #a05030, 0.25), k: mix(pal.f, #ffffff, 0.3), w: #ffffff, f: mix(pal.e, #8a6a90, 0.4), b: #3a2214, J: #ee9c80})
  let chShut = merge(chPal, {e: pal.f, w: pal.f, f: chDark ? mix(pal.f, pal.e, 0.6) : #5a3828})
  let chSinged = merge(chPal, {U: #1e1812, V: #2e261e, W: #4a3e32, X: #5a4c3e, Y: #6a5a48})
'''+t[i:]
rep('  let jobName = {knight:','  let chKind = isArcher ? "cowl" : job == "red" ? "red" : isDruid || job == "white" ? "hood" : "hat"\n  let chSet = isArcher ? chTunic : chRobe\n  let jobName = {knight:')
rep('    let hdPx = 0.4 * mpx\n','''    let hdPx = 0.4 * mpx
    let chQ = floor(T * 8) % 4
    let chSide = poseKey == "sideA" || poseKey == "sideB"
    let chUp = walking && !casting && !chSide && walkDY < 0
    let chB = chSide ? (walking ? ["S0", "S1", "S2", "S3"][chQ] : poseKey == "sideA" ? "S0" : "S1") : chUp ? ["BW", "B", "BX", "B"][chQ] : poseKey == "sit" ? "T" : poseKey == "cast" || poseKey == "waveA" ? "C" : walking ? ["FW", "F", "FX", "F"][chQ] : "F"
    let chHd = get(chHead, chKind + (chSide ? "S" : chUp ? "B" : "F"))
    let chDy = indexOf(["S1", "S3", "FW", "FX", "BW", "BX"], chB) >= 0 ? -0.4 * mpx : 0
''')
dr=lambda b,h,x,y,hy,p,px='hdPx',m='mpx',hp=None:['sprite(%s, %s - 2 * %s, %s + %s * %s, %s, palette: %s)'%(b,x,m,y,14.933,m,px,p),'sprite(%s, %s - 2 * %s, %s - 2.667 * %s, %s, palette: %s)'%(h,x,m,hy,m,px,hp or p)]
t,n=re.subn(r' +if !isKnight \{ sprite\(head, kLean, headY - pop, mpx, palette: .*\) \}\n','',t); assert n==2
def both(m):
    return m[1]+'if !isKnight {\n'+''.join(m[1]+'  '+l+'\n' for l in dr('get(chSet, chB)','chHd','0','0','headY - pop + chDy','shut ? chShut : chPal',hp='shut ? chShut : singed ? chSinged : chPal'))+m[1]+'}\n'
t,n=re.subn(r'( +)if !isKnight \{ sprite\(body, 0, bodyY, mpx, palette: .*\) \}\n',both,t); assert n==2
t,n=re.subn(r' +if job == "white" \|\| wild \{\n +sprite\(hoodSides, 0, bodyY, mpx, palette: pal\)\n +\}\n','',t); assert n==2,n
t,n=re.subn(r' +if petting && !isKnight \{\n +for e in \[6, 14\] \{\n(?:.*\n){3} +\}\n +\}\n','',t); assert n==1,n
# asleep, out cold
t,n=re.subn(r'( +)sprite\(head, -sprW / 2, -sprH / 2, mpx, palette: pal\)\n +sprite\(bodyFront, -sprW / 2, -sprH / 2 \+ 16 \* mpx, mpx, palette: palShut\)\n',lambda m:''.join(m[1]+l+'\n' for l in dr('chSet.F','get(chHead, chKind + "F")','-sprW / 2','-sprH / 2','-sprH / 2','chShut')),t); assert n==2
# Status
i=t.index('          sprite(head, 0, 0, 3, palette: pal)\n'); j=t.index('          }\n          }\n',i)+len('          }\n')
t=t[:i]+''.join('          '+l+'\n' for l in dr('live ? chSet.C : chSet.F','get(chHead, chKind + "F")','0','0','0','blink ? chShut : chPal','1.2','3'))+t[j:]
# ---- what he carries, moved to his hands
rep('line(21.5 * mpx, bodyY + 14 * mpx, 22.5 * mpx, headY + 4 * mpx, stroke: #6a4226, width: mpx * 1.2)','line(18 * mpx, bodyY + 15 * mpx, 22 * mpx, headY + 5 * mpx, stroke: #0a0812, width: mpx * 2)\n              line(18 * mpx, bodyY + 14.6 * mpx, 22 * mpx, headY + 5 * mpx, stroke: #7a5030, width: mpx * 1.2)',2)
rep('line(21.5 * mpx, bodyY + 14 * mpx, 22.5 * mpx, headY + 5 * mpx, stroke: #6a4a2a, width: mpx * 1.2)','line(18 * mpx, bodyY + 15 * mpx, 22 * mpx, headY + 5 * mpx, stroke: #0a0812, width: mpx * 2)\n              line(18 * mpx, bodyY + 14.6 * mpx, 22 * mpx, headY + 5 * mpx, stroke: #7a5a34, width: mpx * 1.2)',2)
t,n=re.subn(r'( +)(path\(\[\[20\.5 \* mpx, bodyY - 3 \* mpx\].*\n) +(line\(20\.5 \* mpx, bodyY - 3 \* mpx, .*\n)',r'\1translate(-3.6 * mpx, 2 * mpx) {\n\1  path([[20.5 * mpx, bodyY - 3 * mpx], [23.6 * mpx, bodyY + 1 * mpx], [24.4 * mpx, bodyY + 6 * mpx], [23.6 * mpx, bodyY + 11 * mpx], [20.5 * mpx, bodyY + 15 * mpx]], stroke: #0a0812, width: 2.6 * mpx)\n\1  \2\1  \3\1}\n',t); assert n==2,n
for a,b in (('rect(6 * mpx, headY - pop + 13.8 * mpx, 12 * mpx','rect(7.4 * mpx, headY - pop + 11 * mpx, 9.2 * mpx'),('headY - pop + 13.5 * mpx','headY - pop + 10.7 * mpx'),('rect(18 * mpx, headY - pop + 16 * mpx','rect(18 * mpx, headY - pop + 13.2 * mpx'),('headY - pop + 15.6 * mpx','headY - pop + 12.8 * mpx')): t=t.replace(a,b)
# ---- companions: in the layer home and dungeons share
i=t.index('      if hasMoogle && !isKnight {\n'); j=t.index('\n      }\n',i)+len('\n      }\n'); t=t[:i]+t[j:]
a='      if isKnight && hasMoogle && !(mode == "leave"'
rep(a,'''      if hasMoogle && !isKnight && !(mode == "leave" && T > av.at - 0.45 || mode == "return" && T < av.endAt + 0.5) {
        // Pom, the falcon or the eaglet: in the air by his shoulder, or off at what he sent it for
        let cpx2 = 0.34 * mpx * (isDruid ? (indexOf(dtro, "tower") >= 0 ? 1.25 : 0.85) : 1)
        let coW = 50 * cpx2
        let gk = !pnOn ? 0 : pnT < 0.35 ? pnT / 0.35 : pnT < 0.65 ? 1 : 1 - (pnT - 0.65) / 0.45
        let coX0 = mageX + 1 * mpx - coW + sin(T * 1.3) * 4
        let coY0 = mageY - 4 * mpx + sin(T * 2.2) * 2.5 * mpx
        let coX = lerp(coX0, pn.tx - coW / 2, gk)
        let coY = lerp(coY0, pn.ty - 30 * cpx2 - 8 * mpx, gk) - (isDruid || isArcher ? 1 : 0.5) * sin(gk * 3.1416) * 16 * mpx
        let coL = pnOn ? (pnT < 0.65 ? pn.tx < coX0 : pn.tx > coX0) : walking && walkDX < 0
        let coF = floor(T * (wild ? 8 : 6)) % 4
        translate(coX + coW / 2, lerp(mageY + sprH, pn.ty, gk) - mpx) {
          scale(1, 0.25, 0, 0) { circle(0, 0, coW * 0.25, fill: alpha(#000000, 0.28)) }
        }
        translate(coX + (coL ? coW : 0), coY) {
          scale(coL ? -1 : 1, 1, 0, 0) {
            sprite(wild ? (pnOn && pnT < 0.4 ? coArt.birdD : [coArt.birdA, coArt.birdB, coArt.birdC, coArt.birdB][coF]) : pnOn ? coArt.pomC : [coArt.pomA, coArt.pomB, coArt.pomC, coArt.pomB][coF], 0, 0, cpx2, palette: isDruid ? coEagle : isArcher ? coFalcon : coPom)
          }
        }
        if pnOn && pnT >= 0.33 && pnT < 0.85 {
          let hk = (pnT - 0.33) / 0.52
          let hcy = pn.ty - 12 * mpx
          if isDruid {
            // a gale
            for k in range(4) {
              circle(pn.tx, hcy, (4 + hk * 22 + k * 5) * mpx, stroke: alpha(k % 2 == 0 ? #8af0e0 : #e8fffa, (1 - hk) * 0.8), width: 2.5 - k * 0.4)
            }
          } else if isArcher {
            for k in [-1, 1] {
              line(pn.tx - 11 * mpx, hcy + (k * 4 - 9) * mpx, pn.tx + 11 * mpx, hcy + (k * 4 + 7) * mpx, stroke: alpha(#ffb020, 1 - hk), width: 2.4 * mpx)
              line(pn.tx - 11 * mpx, hcy + (k * 4 - 9) * mpx, pn.tx + 11 * mpx, hcy + (k * 4 + 7) * mpx, stroke: alpha(#ffffff, 1 - hk), width: mpx)
            }
          } else {
            // a burst of moogle magic
            circle(pn.tx, hcy, (6 + hk * 20) * mpx, fill: radial(pn.tx, hcy, (6 + hk * 20) * mpx, [alpha(#ffffff, 0.85 * (1 - hk)), alpha(#ff6a9a, 0.6 * (1 - hk)), alpha(#b08af0, 0)]))
            for k in range(8) {
              let ba = rad(k * 45 + 20)
              circle(pn.tx + cos(ba) * hk * 24 * mpx, hcy + sin(ba) * hk * 20 * mpx, (2.4 - hk * 1.6) * mpx, fill: alpha(k % 2 == 0 ? #ff8ab0 : #d8b8ff, 1 - hk))
            }
          }
        }
      }
'''+a)
# ---- their skills
rep('      pnPurr: "prrr…"\n','''      pnPurr: "prrr…"
      coNames: ["Moogle Blast", "Falcon Dive", "Eagle Gale"]
      coWait: "your companion is resting"
''')
for pet,idn,k in (('{id: "moogle", kind: "pet", name: str.itemMoogle, price: 900},','pom-blast',0),('{id: "falcon", kind: "pet", name: str.itemFalcon, price: 900},','falcon-dive',1),('{id: "eaglet", kind: "pet", name: str.itemEaglet, price: 900},','eagle-gale',2)):
    rep('    '+pet+'\n','    '+pet+'\n    {id: "%s", kind: "spell", after: "%s", name: str.coNames[%d], price: 1000},\n'%(idn,pet.split('"')[1],k))
rep('  state bashAt = -100\n','  // he sends his companion\n  state coAsk = false\n  state bashAt = -100\n')
rep('  let pnHit = isKnight && hasMoogle && pnOn','  let pnHit = hasMoogle && pnOn')
rep('  let kTrain = isKnight && mode == "room"','''  // the companion's skill: Pom's, the falcon's or the eaglet's, and its button
  let coK = isDruid ? 2 : isArcher ? 1 : 0
  let coCost = [12, 10, 10][coK]
  let hasCo = !isKnight && hasMoogle && indexOf(owned, ["pom-blast", "falcon-dive", "eagle-gale"][coK]) >= 0
  let cbX = W - wall - 18
  let cbY = hudTall ? 92 : 62
  let kTrain = isKnight && mode == "room"''')
rep('  when pnHit {\n','''  when coAsk {
    coAsk = false
    let prey = foeLive && fv.adv == true && fv.kind != "gold"
    if !hasCo || mode != "adventure" || adv.fainted {
    } else if !prey && !bossLive {
      say = {at: T, text: str.pnNone, color: #c4ccf4}
    } else if !pnReady {
      say = {at: T, text: str.coWait, color: #c4ccf4}
    } else if mpNow < coCost {
      say = {at: T, text: needText, color: #ff8a7a}
    } else {
      // no element, so nothing resists it: two Fires, three arrows or three beasts' blows
      mp = mpNow - coCost
      pnCd = T
      pounce = {at: T, tx: prey ? foePX + foeW / 2 : bossCX, ty: prey ? foePY + foeH : bossCY + 10 * mpx, dmg: isDruid ? beastDmg * 3 : isArcher ? arrowDmg * 3 : fireDmg * 2, boss: !prey, done: false, big: true, stun: isDruid}
      say = {at: T, text: str.coNames[coK], color: [#ff9ac0, #ffd060, #8af0e0][coK]}
      haptic()
    }
  }
  when pnHit {
''')
rep('        adv = merge(adv, {bHp: max(0, adv.bHp - pn.dmg), bHitAt: T})\n','        adv = merge(adv, {bHp: max(0, adv.bHp - pn.dmg), bHitAt: T, bNext: pn.stun == true ? max(adv.bNext, T + 2) : adv.bNext})\n')
rep('        // out there: go home, drink an Ether, open the chest\n        if isKnight','        // out there: go home, drink an Ether, open the chest\n        if hasCo && mode == "adventure" && pow(x - cbX, 2) + pow(y - cbY, 2) <= 256 {\n          coAsk = true\n        } else if isKnight')
rep("      // the Knight's skills: out there,",'''      if hasCo && mode == "adventure" {
        // his companion, ready to be sent
        let cok = pnReady && mpNow >= coCost
        circle(cbX, cbY, 14, fill: alpha(#000020, 0.6), stroke: cok ? [#ff9ac0, #ffd060, #8af0e0][coK] : #5a6078, width: 1.5)
        layer(cok ? 1 : 0.4) { sprite(wild ? coArt.birdB : coArt.pomB, cbX - 11.5, cbY - 11, 0.46, palette: isDruid ? coEagle : isArcher ? coFalcon : coPom) }
        if !pnReady { rect(cbX - 10, cbY + 16, 20 * clamp((T - pnCd) / 10, 0, 1), 2, fill: #ffd23a) }
      }
      // the Knight's skills: out there,''')
open('w90.owl','w').write(t)
