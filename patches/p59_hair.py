# the mage's Boots no longer dye his hair; Starfall's button is a falling star, not Holy's
import re
t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:150]); t=t.replace(a,b)
i=t.index('  let chHead = {\n'); j=t.index('\n  }\n',i); h=t[i:j]
assert not re.search(r'"[^"\n]*[LMN][^"\n]*"',h)
t=t[:i]+re.sub(r'"([^"\n]+)"',lambda m:'"'+m[1].translate(str.maketrans('lmn','LMN'))+'"',h)+t[j:]
rep('  let chDark = job == "black"','  // his hair: L, M and N on the heads\n  let hairC = jobPal.s ?? #5a3420\n  let chDark = job == "black"')
rep('n: mix(pal.s, #ffffff, 0.25), P:','n: mix(pal.s, #ffffff, 0.25), L: mix(hairC, #000000, 0.5), M: hairC, N: mix(hairC, #ffffff, 0.25), P:')
rep('''        } else {
          path([[kx, trY - 8], [kx + 2.2, trY - 2.2]''','''        } else if k.id == "starfall" {
          // a star coming down, its tail behind it
          let sx7 = kx - 2.5
          let sy7 = trY + 3
          for a in [-3, 0, 3] { line(sx7 + 1.5 + max(0, a), sy7 - 1.5 + min(0, a) + max(0, a), kx + 7 + min(0, a) * 0.6, trY - 7 + max(0, a) * 1.2, stroke: alpha(kc, a == 0 ? 0.9 : 0.5), width: 1.5) }
          path(range(10).map(n => [sx7 + sin(rad(n * 36)) * (n % 2 == 0 ? 6 : 2.6), sy7 - cos(rad(n * 36)) * (n % 2 == 0 ? 6 : 2.6)]), closed: true, fill: kc, stroke: #1a2460, width: 0.8)
        } else {
          path([[kx, trY - 8], [kx + 2.2, trY - 2.2]''')
open('w90.owl','w').write(t)
