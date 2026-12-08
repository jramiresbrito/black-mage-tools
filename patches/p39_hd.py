import json
from panther2 import PAL
t=open('w90.owl').read(); F=json.load(open('panther2.json'))
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:110]); t=t.replace(a,b)
# ---- a swing from before a reload can lie ahead of the clock: it's over, wherever it's read
rep('  let swg = merge({at: -100, left: false, ux: 1, uy: 0}, swing)\n','  let swg = merge({at: -100, left: false, ux: 1, uy: 0}, (swing.at ?? -100) > T + 8 ? {at: -100} : swing)\n')
# ---- no petting: she nuzzles him by herself, at home only
rep('  state pnPet = {at: -100, n: 0}\n',''); rep('; when he last asked for it; and her being petted','; and when he last asked for it')
pet='''isKnight && hasMoogle && %s && pnDo == "" && x >= pnHX && x <= pnHX + 36 * pnS && y >= pnHY && y <= pnHY + 21 * pnS {
        pnPet = {at: T, n: pnPet.n + 1}
        haptic()
      } else if '''
for c in ('mode == "room"','!outThere'): rep(pet%c,'')
i=t.index('  let pnP = T - pnPet.at\n'); j=t.index('  let pnHit =',i)
t=t[:i]+'''  let pnP = T % 45
  let pnNuz = isKnight && mode == "free" && !walking && pnP < 3
'''+t[j:]
rep('      pnRoar: "ROAR!"\n','')
# ---- the art
i=t.index('  let pantherA = ['); e=t.index('  let dogSit = [',i)
keys=dict(Sit='pnSit',Stand='pnStand',W0='pnW0',W1='pnW1',W2='pnW2',W3='pnW3',Leap='pnLeap',Lie='pnLay')
art=''
for k,n in keys.items(): art+='  let %s = [\n%s\n  ]\n'%(n,',\n'.join('    "%s"'%r.rstrip('.').ljust(1,'.') for r in F[k]))
pal=lambda: '{'+', '.join('%s: %s'%(k if k.isalpha() else '"%s"'%k,v) for k,v in PAL.items())+'}'
art+='  let pnPal = %s\n  let pnPalShut = merge(pnPal, {y: #12121c, w: #12121c})\n'%pal()
t=t[:i]+art+t[e:]
# ---- drawn: she sits when he stands still, walks when he walks
rep('  let pnS = 0.95 * mpx\n','  let pnS = 0.52 * mpx\n')
rep('lerp(20, -30, pnK * pnK * (3 - 2 * pnK)) * mpx\n  let pnHY = mageY + sprH + 2 * mpx - 20 * pnS\n','lerp(19, -38, pnK * pnK * (3 - 2 * pnK)) * mpx\n  let pnHY = mageY + sprH + 2 * mpx - 53 * pnS\n')
i=t.index('        let pnW = 36 * pnS\n'); j=t.index('        // her claws\n',i)
t=t[:i]+'''        let pnW = 84 * pnS
        let gk = !pnOn ? 0 : pnT < 0.35 ? pnT / 0.35 : pnT < 0.65 ? 1 : 1 - (pnT - 0.65) / 0.45
        let near = pnNuz ? sin(pnP / 3 * 3.1416) : 0
        let toHim = pnHX < mageX ? 1 : -1
        let pnX = lerp(pnHX, pn.tx - pnW * (pn.tx > pnHX + pnW / 2 ? 0.8 : 0.2), gk) + toHim * near * (5 + sin(T * 5) * 1.5) * mpx
        let air = sin(gk * 3.1416) * 14 * mpx
        let pnF = lerp(pnHY, pn.ty - 53 * pnS, gk)
        let pnY = pnF - air
        let pnL = pnOn ? (pnT < 0.65 ? pn.tx < pnHX + pnW / 2 : pn.tx > pnHX + pnW / 2) : walking ? walkDX < 0 : toHim < 0
        let pnLie = !walking && (mode == "sleep" || mode == "meditate")
        let pnArt = pnOn ? (pnT >= 0.35 && pnT < 0.65 ? pnStand : pnLeap) : walking ? [pnW0, pnW1, pnW2, pnW3][floor(T * 8) % 4] : pnLie ? pnLay : mode == "adventure" ? pnStand : pnSit
        translate(pnX + pnW / 2, pnF + 52 * pnS) {
          scale(1, 0.2, 0, 0) { circle(0, 0, (air > mpx ? 22 : 31) * pnS, fill: alpha(#000000, air > mpx ? 0.3 : 0.45)) }
        }
        translate(pnX + (pnL ? pnW : 0), pnY) {
          scale(pnL ? -1 : 1, 1, 0, 0) {
            sprite(pnArt, 0, 0, pnS, palette: pnNuz || pnLie || T % 5 < 0.15 ? pnPalShut : pnPal)
          }
        }
        if pnNuz {
          let hp5 = pnP / 3
          sprite(heart, pnX + (pnL ? 14 : 60) * pnS, pnY - (2 + hp5 * 12) * mpx, mpx * 0.7, palette: {k: alpha(#4a0a1a, 1 - hp5), H: alpha(#ffd0dc, 1 - hp5), h: alpha(#ff4a7a, 1 - hp5)})
          text(str.pnPurr, pnX + pnW / 2, pnY - 4 * mpx, size: 11, color: #ffe0f0, align: center, font: pixfont)
        }
'''+t[j:]
open('w90.owl','w').write(t)
