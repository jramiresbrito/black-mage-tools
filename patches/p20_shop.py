# a SHOP sign in the cellar, on the wall above the herb bed
import sys
p=sys.argv[1]; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:80]); t=t.replace(a,b)
rep('      tabShop: "Shop"\n','      tabShop: "Shop"\n      shopSign: "SHOP"\n')
rep('  let plY = floor(topW + 4 * mpx)\n','''  let plY = floor(topW + 4 * mpx)
  // the shop's sign, on the wall above the herb bed
  let signW = 20 * mpx
  let signH = 9 * mpx
  let signX = max(fx + stW + 4 * mpx, plX + plW / 2 - signW / 2)
  let signY = max(3 * mpx, topW - 20 * mpx)
''')
rep('''        // the Phoenix Down's vase at the shelf's east end, with the feather when he has one
        rect(pdX + 2.2''','''        // the shop's sign: a board on two chains
        for k in range(2) {
          let chX = signX + (k == 0 ? 3.5 : 15.5) * mpx
          rect(chX, signY - 4 * mpx, mpx, 4 * mpx, fill: #5a5a64)
          rect(chX - 0.5 * mpx, signY - 4.5 * mpx, 2 * mpx, mpx, fill: #8a8a94)
        }
        rect(signX + 2, signY + 3, signW, signH, radius: 1, fill: alpha(#000000, 0.45))
        rect(signX, signY, signW, signH, radius: 1, fill: #3a2414)
        rect(signX + mpx, signY + mpx, signW - 2 * mpx, signH - 2 * mpx, fill: #7a4e2c)
        rect(signX + mpx, signY + mpx, signW - 2 * mpx, 0.8 * mpx, fill: #9a6a3e)
        text(str.shopSign, signX + signW / 2, signY + signH / 2, size: 5.6 * mpx, color: #ffe070, align: center, font: pixfont)
        // the Phoenix Down's vase at the shelf's east end, with the feather when he has one
        rect(pdX + 2.2''')
rep('''          // up the stairs, out by the trapdoor
''','''          // up the stairs, out by the trapdoor
''')
a='        } else if roomId == "cellar" && x >= tblX - 6 && x <= tblX + tblW + 6 && y >= tblY'
rep(a,'''        } else if roomId == "cellar" && x >= signX - 2 * mpx && x <= signX + signW + 2 * mpx && y >= signY - 5 * mpx && y <= signY + signH + 3 * mpx {
          // the sign: the shop
          tab = "shop"
          screen()
          haptic()
'''+a)
open(p,'w').write(t)
