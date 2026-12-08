from panther import A,B
t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:110]); t=t.replace(a,b)
import re
# ---- the bench: on the open floor, clear of the hearth
rep('  let benchY = circY + 1 * mpx\n','  let benchX = min(midX + sprW / 2 + 36 * mpx, altarX - 20 * mpx)\n  let benchY = circY + 8 * mpx\n')
rep('abs(x - rugCX) < 22 * mpx && y >= benchY','abs(x - benchX) < 20 * mpx && y >= benchY')
i=t.index('      if isKnight && roomy {\n        // the bench:'); j=t.index("        // the study's notice board: letters",i); t=t[:i]+t[i:j].replace('rugCX','benchX')+t[j:]
i=t.index('      } else if kWork {\n        // on his back'); j=t.index('      } else if !lying {\n',i); t=t[:i]+t[i:j].replace('rugCX','benchX').replace('benchY - 40 * mpx','benchY - 48 * mpx')+t[j:]
rep('tx: midX, ty: midY, hold: 60, work: true}','tx: clamp(benchX - sprW / 2, x0, x1), ty: clamp(benchY - sprH + 2 * mpx, y0, y1), hold: 60, work: true}')
# ---- the panther
fmt=lambda n,a:'  let %s = [\n%s\n  ]\n'%(n,',\n'.join('    "%s"'%r for r in a))
def collar(s):
    g=[list(r) for r in s]
    for x,y in ((24,8),(25,9),(25,10),(26,11)):
        if g[y][x]!='.': g[y][x]='c'
    g[12][26]='R' if g[12][26]!='.' else '.'
    return [''.join(r) for r in g]
i=t.index('  let pantherArt = ['); j=t.index('  ]\n',i)+4
sit=["......kkkkk..",".....kBBBBBk.","....kEBBBBBk.","....kEBBeBBkk","....kEBBBBWWn",".....kEBBWWWk",".....kRRRRkk.","....kBBBWWk..","...kBBBBWWk..","..kBBBBBWWk..","..kBBBBkBWk..","..kkkkkkkkk.."]
w=["..........kkkk..",".k.......kEBBBk.","kBk......kEBeBkk",".kBkkkkkkkEBBWWn","..kBBBBBBBRBWWk.","..kBBBBBBBRRkk..","..kBBBBBBBWk....","..kBBkkkkBWk....","..kBk...kBk.....","..kkk...kkk....."]
w2=w[:8]+["...kBk.kBk......","...kkk.kkk......"]
lf=["..........kkkk.","..kkkkkkkkEBBk.",".kBBBBBBBkEBkkk","kBBBBBBBBREBWWn","kBBBBBBBBWWWWWk",".kkkkkkkkkkkkk."]
for s in (sit,w,w2,lf): assert len({len(r) for r in s})==1,s
t=t[:i]+fmt('pantherA',collar(A))+fmt('pantherB',collar(B))+fmt('dogSit',sit)+fmt('dogWalkA',w)+fmt('dogWalkB',w2)+fmt('dogLoaf',lf)+t[j:]
k=t.index('        sprite(isKnight ? pantherArt : '); e=t.index('\n',k)
line=t[k:e].replace('isKnight ? pantherArt : ','').replace('isKnight ? {k: #1a1626, y: #ffe040} : ','')
t=t[:k]+'''        if isKnight {
          // the panther, at his heel, on the ground
          let pnS = 0.95 * mpx
          let pnL = flip && kS < 0
          let pnX = mode == "adventure" ? mageX + (pnL ? 18 : -30) * mpx : clamp(mageX + (pnL ? 18 : -30) * mpx, fx + 1, W - wall - 36 * pnS)
          let pnY = mageY + sprH + 2 * mpx - 20 * pnS
          translate(pnX + 18 * pnS, pnY + 19.6 * pnS) {
            scale(1, 0.22, 0, 0) { circle(0, 0, 14 * pnS, fill: alpha(#000000, 0.45)) }
          }
          translate(pnX + (pnL ? 36 * pnS : 0), pnY) {
            scale(pnL ? -1 : 1, 1, 0, 0) {
              sprite(walking && floor(T * 6) % 2 == 0 ? pantherB : pantherA, 0, 0, pnS, palette: {S: #6a62a8, L: #3a3564, D: #1d1a30, k: #0b0916, o: #05040a, y: T % 5 < 0.15 ? #1d1a30 : #ffd23a, n: #8a6478, c: #e8b840, R: #e03048})
            }
          }
        } else {
  '''+line+'\n        }'+t[e:]
# ---- the dog, in the cat's place
rep('        if isDruid {\n          sprite(treantS','''        if isKnight {
          let dS = cs * 1.15
          let dArt = catPose == "loaf" ? dogLoaf : catPose == "walk" ? (floor(T * 8) % 2 == 0 ? dogWalkA : dogWalkB) : dogSit
          let dPal = {k: #3a2010, B: #c8853e, E: #7a4a20, W: #f8ecd8, n: #1a1010, e: shutC ? #c8853e : #1a1010, R: #c83038}
          let dW = len(dArt[0]) * dS
          if catPose == "sit" {
            // his tail, wagging
            line(catX + 3 * dS, cy2 + 11 * cs - 2 * dS, catX - 0.5 * dS, cy2 + 11 * cs - (4 + sin(T * (petC ? 18 : 7)) * 2) * dS, stroke: #c8853e, width: 1.6 * dS)
          }
          translate(catX + (catLeft && catPose == "walk" ? dW : 0), cy2 + 11 * cs - len(dArt) * dS) {
            scale(catLeft && catPose == "walk" ? -1 : 1, 1, 0, 0) { sprite(dArt, 0, 0, dS, palette: dPal) }
          }
          if catPose == "loaf" {
            let zp = (T * 0.3) % 1
            text(str.zee, catX + 13 * cs + zp * 8, catY + 3 * cs - zp * 14, size: 7 + zp * 4, color: alpha(#c8d4ff, 0.8 * (1 - zp)), font: pixfont)
          }
        } else if isDruid {
          sprite(treantS''')
rep('text(isDruid ? str.rustle : str.purr','text(isKnight ? str.woof : isDruid ? str.rustle : str.purr')
rep('      stLabel: "ST"\n','      stLabel: "ST"\n      woof: "woof!"\n')
open('w90.owl','w').write(t)
