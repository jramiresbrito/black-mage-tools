# how many frames a second the game gets, at the top right
t=open('w902.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:140]); t=t.replace(a,b)
rep('      freeBonus: "free time ×1.5"\n','      freeBonus: "free time ×1.5"\n      fpsLine: n => "${n} fps"\n')
rep('  // 60 fps on adventures and 30 at home','''  // the frames drawn in the last second, by the clock: dt stops at 0.1, so it can't tell 10 fps from 5.
  // After a while off screen it starts over
  state fpsNow = 0
  state fpsN = 0
  state fpsAt = 0
  every frame {
    fpsN = fpsN + 1
    if T < fpsAt || T - fpsAt > 2 {
      fpsN = 0
      fpsAt = T
    } else if T - fpsAt >= 1 {
      fpsNow = round(fpsN / (T - fpsAt))
      fpsN = 0
      fpsAt = T
    }
  }
  // 60 fps on adventures and 30 at home''')
rep('        let xpX = W / 2 - 54\n','''        if fpsNow > 0 {
          text(str.fpsLine(fpsNow), W - wall - 5, 72, size: 13, color: alpha(#000000, 0.7), align: end, font: pixfont)
          text(str.fpsLine(fpsNow), W - wall - 6, 71, size: 13, color: #f8f8ff, align: end, font: pixfont)
        }
        let xpX = W / 2 - 54
''')
open('w902.owl','w').write(t)
