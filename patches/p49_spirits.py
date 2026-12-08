# the Druid's spirit beasts in fine pixels
import json,re
from beasts import PALS
t=open('w90.owl').read(); F=json.load(open('beasts.json'))
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:140]); t=t.replace(a,b)
rows=lambda a:'[\n'+',\n'.join('      "%s"'%(r.rstrip('.') or '.') for r in a)+'\n    ]'
P=lambda d:'{'+', '.join('%s: %s'%q for q in d.items())+'}'
for s in 'golemS turtleS hippoS fireS lionS eagleA eagleB wolfS unicornS'.split():
    t,n=re.subn(r'  let %s = \[\n(?:    ".*\n)+  \]\n'%s,'',t); assert n==1,s
rep('  let hoodSides = [\n','''  // the spirit beasts, 80x56 with their feet on row 54: S stands, A and B walk, X strikes
  let spArt = {
%s
  }
  let spPal = {
%s
  }
  let hoodSides = [
'''%(',\n'.join('    %s: %s'%(k,rows(v)) for k,v in F.items()),',\n'.join('    %s: %s'%(k,P(v)) for k,v in PALS.items())))
for i in PALS:
    a='w: 50, h: 48, art: coArt.birdB' if i=='eagle' else 'w: 80, h: 56, art: spArt.%sS'%i
    t,n=re.subn(r'(\{id: "%s", el: .*?)art: \w+, pal: \{.*?\}\}'%i,r'\1%s, pal: spPal.%s}'%(a,i),t); assert n==1,i
# the buttons
rep('sprite(b.art, kx - len(b.art[0]) * 0.5 * r5 / 12, bbY - len(b.art) * 0.5 * r5 / 12, r5 / 12, palette: b.pal)','sprite(b.art, kx - 0.86 * r5, bbY - 0.86 * r5 * b.h / b.w, 1.72 * r5 / b.w, palette: b.pal)')
rep('sprite(k.art, kx - len(k.art[0]) * 0.5 * r6 / 12, trY - len(k.art) * 0.5 * r6 / 12, r6 / 12, palette: k.pal)','sprite(k.art, kx - 0.86 * r6, trY - 0.86 * r6 * k.h / k.w, 1.72 * r6 / k.w, palette: k.pal)')
rep('cost: b.cost, art: b.art, pal: b.pal}','cost: b.cost, art: b.art, pal: b.pal, w: b.w, h: b.h}')
# the golem he throws at the dummy and the monsters at home
rep('sprite(golemS, -8 * mpx * 1.15, -len(golemS) * mpx * 1.15, mpx * 1.15, palette: beasts[0].pal)','sprite(spArt.golemX, -40 * 0.36 * mpx, -54 * 0.36 * mpx, 0.36 * mpx, palette: spPal.golem)')
# beside a monster, not on it, and turned to it
rep('onFoe ? foePX + foeW / 2 : advPX + sprW / 2 + (flipBeast','onFoe ? foePX + foeW / 2 + (pack[0].x1 > foePX + foeW / 2 ? 15 : -15) * mpx : advPX + sprW / 2 + (flipBeast')
rep('left: aimX < b.x1 - 2 ? true : aimX > b.x1 + 2 ? false : b.left','left: (onBoss ? bossCX : onFoe ? foePX + foeW / 2 : aimX) < b.x1 - 2 ? true : (onBoss ? bossCX : onFoe ? foePX + foeW / 2 : aimX) > b.x1 + 2 ? false : b.left')
# on the field
i=t.index('          let art = b.id == "eagle" && floor(T * 5)'); j=t.index('          // a leap at it and back',i)
t=t[:i]+'''          let bird = b.id == "eagle"
          let bsc = mpx * (bird ? 0.5 : 0.36) * (b.big == true ? 1.35 : 1)
          let bh2 = (bird ? 48 : 46) * bsc
'''+t[j:]
i=t.index('          translate(pp.x, pp.y - mpx) {',j-200); j=t.index('        let smV = mode == "adventure"',i)
t=t[:i]+'''          let onGo = mode == "adventure" ? T - b.at < 1 && T >= b.at && abs(b.x1 - b.x0) + abs(b.y1 - b.y0) > 4 : trBT > 0.35 && trBT < 0.95
          let art = bird ? (lk > 0 ? coArt.birdD : [coArt.birdA, coArt.birdB, coArt.birdC, coArt.birdB][floor(T * 8) % 4]) : get(spArt, b.id + (lk > 0 ? "X" : onGo ? ["A", "S", "B", "S"][floor(T * 8) % 4] : "S"))
          let bc6 = elCol[b.el]
          let bcy = pp.y - bob - bh2 * 0.5
          translate(pp.x, pp.y - mpx) {
            scale(1, 0.26, 0, 0) {
              circle(0, 0, (bird ? 7 : 11) * mpx, fill: alpha(#000000, bird ? 0.25 : 0.42))
            }
          }
          // a spirit's light, and it lit up as it strikes
          circle(pp.x, bcy, 19 * mpx, fill: radial(pp.x, bcy, 19 * mpx, [alpha(bc6, (0.34 + 0.08 * sin(T * 3) + lk * 0.3) * bGo), alpha(bc6, 0.1 * bGo), alpha(bc6, 0)]))
          let bp6 = T - (av.pkAt ?? -100) < 0.2 && T >= (av.pkAt ?? -100) ? merge(bt.pal, {o: #ff5a5a}) : bt.pal
          for gh in lk > 0 ? [0.5, 0] : [0] {
            layer(gh > 0 ? 0.35 : 1) {
              translate(pp.x + lunge * (1 - gh), pp.y - bob - lk * 7 * mpx * (1 - gh)) {
                scale((b.left ? -1 : 1) * (1 + lk * 0.08) * bGo, (1 - lk * 0.05 + (onGo ? 0 : sin(T * 2.4) * 0.012)) * bGo, 0, 0) {
                  sprite(art, (bird ? -25 : -40) * bsc, (bird ? -46 : -54) * bsc, bsc, palette: bp6)
                }
              }
            }
          }
          // what comes off it: leaves, drops, embers, sparks…
          for k in range(6) {
            let pq = (T * (b.el == "dark" || b.el == "rock" ? 0.45 : 0.75) + hash(k, 751)) % 1
            let qx = pp.x + (hash(k, 752) - 0.5) * 26 * mpx + sin(pq * 6 + k) * 2 * mpx
            let qy = pp.y - bob - (b.el == "water" || b.el == "grass" ? 24 * (1 - pq) : 2 + pq * 24) * mpx
            let qa = sin(pq * 3.1416) * 0.9 * bGo
            if b.el == "fire" {
              path([[qx, qy - 2.4 * mpx], [qx + 1.1 * mpx, qy], [qx, qy + 1.1 * mpx], [qx - 1.1 * mpx, qy]], closed: true, fill: alpha(k % 2 == 0 ? #ffd860 : #ff7a20, qa))
            } else if b.el == "grass" {
              path([[qx - 1.6 * mpx, qy], [qx, qy - mpx], [qx + 1.6 * mpx, qy], [qx, qy + mpx]], closed: true, fill: alpha(k % 2 == 0 ? #b8f08a : #4ac04a, qa))
            } else if b.el == "water" {
              circle(qx, qy, 1.1 * mpx, fill: alpha(k % 2 == 0 ? #c8f0ff : #4a9aff, qa))
            } else if b.el == "bolt" {
              if hash(k, floor(T * 9)) > 0.55 { path([[qx, qy], [qx + 2 * mpx, qy + 2 * mpx], [qx + 0.4 * mpx, qy + 2.6 * mpx], [qx + 2.4 * mpx, qy + 5 * mpx]], stroke: alpha(k % 2 == 0 ? #ffffff : #ffe040, 0.9 * bGo), width: 0.7 * mpx) }
            } else if b.el == "holy" {
              path([[qx, qy - 2 * mpx], [qx + 0.4 * mpx, qy - 0.4 * mpx], [qx + 2 * mpx, qy], [qx + 0.4 * mpx, qy + 0.4 * mpx], [qx, qy + 2 * mpx], [qx - 0.4 * mpx, qy + 0.4 * mpx], [qx - 2 * mpx, qy], [qx - 0.4 * mpx, qy - 0.4 * mpx]], closed: true, fill: alpha(#fff6d0, qa))
            } else if b.el == "dark" {
              circle(qx, pp.y - bob - pq * 12 * mpx, (1.4 + pq * 2) * mpx, fill: alpha(#5a3a9a, qa * 0.5))
            } else if b.el == "wind" {
              path(range(4).map(n => [qx + cos(rad(n * 40 + T * 200)) * 2.6 * mpx, qy + sin(rad(n * 40 + T * 200)) * 2.6 * mpx]), stroke: alpha(#b8f0e0, qa), width: 0.8 * mpx)
            } else {
              rect(qx, qy, 1.5 * mpx, 1.5 * mpx, fill: alpha(k % 2 == 0 ? #b4ac98 : #ffb030, qa))
            }
          }
        }
'''+t[j:]
# it shows as it runs to the dummy
rep('hitAt: max(trHits.map(q => q <= T ? q : -100)), big: trBeast.big}]','hitAt: max(trHits.map(q => q <= T ? q : -100)), big: trBeast.big, at: trBeast.at, x0: 0, x1: 0, y0: 0, y1: 0}]')
open('w90.owl','w').write(t)
