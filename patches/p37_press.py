t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:110]); t=t.replace(a,b)
# a rep: lowered slowly, a breath, pushed up with effort, held
rep('  let kLift = kWork ? 0.5 - 0.5 * cos(T * 2.4) : 0\n','''  let kRep = T % 3
  let kPush5 = kWork && kRep >= 1.4 && kRep < 2.4
  let kLift = !kWork ? 0 : kRep < 1.2 ? 1 - pow(kRep / 1.2, 2) * (3 - 2 * kRep / 1.2) : kRep < 1.4 ? 0 : kRep < 2.4 ? pow(kRep - 1.4, 1.6) : 1
''')
rep('abs(x - benchX) < 20 * mpx && y >= benchY - 26 * mpx','abs(x - benchX) < 22 * mpx && y >= benchY - 38 * mpx')
# the bench, head end up
i=t.index('      if isKnight && roomy {\n        // the bench:'); j=t.index("      if roomy {\n        // the study's notice board: letters",i)
t=t[:i]+'''      if isKnight && roomy {
        // the bench, from its foot: the pad, the rack, and the bar when he's not under it
        let bt = benchY - 34 * mpx
        translate(benchX, benchY) { scale(1, 0.22, 0, 0) { circle(0, 0, 17 * mpx, fill: alpha(#000000, 0.4)) } }
        rect(benchX - 7 * mpx, benchY - 3 * mpx, 2 * mpx, 4 * mpx, fill: #2a2e38)
        rect(benchX + 5 * mpx, benchY - 3 * mpx, 2 * mpx, 4 * mpx, fill: #2a2e38)
        rect(benchX - 8 * mpx, bt + 3 * mpx, 16 * mpx, 29 * mpx, radius: 2 * mpx, fill: #6a1c22)
        rect(benchX - 7 * mpx, bt + 3 * mpx, 14 * mpx, 28 * mpx, radius: 2 * mpx, fill: #a8343c)
        rect(benchX - 7 * mpx, bt + 3 * mpx, 14 * mpx, 1.2 * mpx, fill: #d8646a)
        rect(benchX - 6 * mpx, bt + 13 * mpx, 12 * mpx, mpx * 0.7, fill: #7a2028)
        for sd in [-1, 1] {
          rect(benchX + sd * 15 * mpx - mpx, bt + 4 * mpx, 2 * mpx, 24 * mpx, fill: #4a505e)
          rect(benchX + sd * 15 * mpx - mpx, bt + 4 * mpx, 0.7 * mpx, 24 * mpx, fill: #7a8294)
          rect(benchX + sd * 15 * mpx - 4 * mpx, bt + 27 * mpx, 8 * mpx, 2 * mpx, fill: #3a3e4a)
        }
        if !kWork {
          rect(benchX - 23 * mpx, bt + 3 * mpx, 46 * mpx, 1.5 * mpx, fill: #c8ccd8)
          for sd in [-1, 1] {
            rect(benchX + sd * 19.5 * mpx - 1.5 * mpx, bt - 3.5 * mpx, 3 * mpx, 14 * mpx, radius: mpx, fill: #23262e)
            rect(benchX + sd * 22 * mpx - mpx, bt - 1.5 * mpx, 2 * mpx, 10 * mpx, radius: mpx, fill: #8a2a30)
          }
        }
      }
'''+t[j:]
# him under it
i=t.index('      } else if kWork {\n        // on his back'); j=t.index('      } else if !lying {\n',i)
t=t[:i]+'''      } else if kWork {
        // on his back, head away from us, the bar over his chest
        let bt = benchY - 34 * mpx
        let shk = kPush5 ? sin(T * 50) * 0.45 * mpx : 0
        let bx5 = benchX + shk
        let by5 = bt + (22.5 - kLift * 11) * mpx
        let bs = 1 + kLift * 0.14
        let dip = kLift > 0.95 ? 1 : kPush5 ? 2 : 1.4
        sprite(head, benchX - 12 * mpx, bt, mpx, palette: pal)
        sprite(bodyFront, benchX - 12 * mpx, bt + 16 * mpx, mpx, palette: kPush5 || blink ? palShut : pal)
        sprite(hoodSides, benchX - 12 * mpx, bt + 16 * mpx, mpx, palette: pal)
        rect(benchX - 6 * mpx, bt + 11.6 * mpx, 12 * mpx, 1.6 * mpx, fill: #e8eef8)
        if kPush5 {
          // red in the face, teeth set
          rect(benchX - 6 * mpx, bt + 18.6 * mpx, 2.4 * mpx, 1.2 * mpx, fill: alpha(#ff5a4a, 0.7))
          rect(benchX + 3.6 * mpx, bt + 18.6 * mpx, 2.4 * mpx, 1.2 * mpx, fill: alpha(#ff5a4a, 0.7))
          rect(benchX - 1.5 * mpx, bt + 18.8 * mpx, 3 * mpx, mpx, fill: #f8f8f8)
        }
        // the bar's shadow on him, his arms, the bar bending under its plates
        rect(benchX - 9 * mpx, bt + 24 * mpx, 18 * mpx, 1.6 * mpx, fill: alpha(#000000, 0.4 - 0.2 * kLift))
        for sd in [-1, 1] {
          let el = [benchX + sd * (12.5 - kLift * 2.5) * mpx, lerp(bt + 25 * mpx, (by5 + bt + 23 * mpx) / 2, kLift)]
          path([[benchX + sd * 7 * mpx, bt + 22.5 * mpx], el, [bx5 + sd * 10 * mpx, by5 + mpx]], stroke: #0e0814, width: 4.4 * mpx)
          path([[benchX + sd * 7 * mpx, bt + 22.5 * mpx], el, [bx5 + sd * 10 * mpx, by5 + mpx]], stroke: #98a2b4, width: 3 * mpx)
        }
        path([[bx5 - 25 * bs * mpx, by5 + dip * mpx], [bx5 - 13 * bs * mpx, by5 + dip * 0.35 * mpx], [bx5, by5], [bx5 + 13 * bs * mpx, by5 + dip * 0.35 * mpx], [bx5 + 25 * bs * mpx, by5 + dip * mpx]], stroke: #d8dce8, width: 1.6 * mpx * bs)
        for sd in [-1, 1] {
          let px5 = bx5 + sd * 20 * bs * mpx
          let pdy = by5 + dip * 0.8 * mpx
          rect(px5 - 1.7 * bs * mpx, pdy - 7.5 * bs * mpx, 3.4 * bs * mpx, 15 * bs * mpx, radius: mpx, fill: #23262e)
          rect(px5 - 1.7 * bs * mpx, pdy - 7.5 * bs * mpx, mpx, 15 * bs * mpx, radius: mpx, fill: #4a505e)
          rect(px5 + sd * 2.8 * bs * mpx - bs * mpx, pdy - 5.5 * bs * mpx, 2.2 * bs * mpx, 11 * bs * mpx, radius: mpx, fill: #a8343c)
          // his gauntlets round it
          rect(bx5 + sd * 10 * mpx - 2 * mpx, by5 - 1.6 * mpx, 4 * mpx, 3.6 * mpx, radius: mpx, fill: #6a7488)
        }
        // sweat as he strains, a breath out at the top, and how far he's got
        for k in range(kPush5 ? 4 : 1) {
          let dp = (T * 1.1 + k / 4) % 1
          let ds = k % 2 == 0 ? -1 : 1
          rect(benchX + ds * (7 + dp * 6) * mpx, bt + (12 - sin(dp * 3.1416) * 5 + dp * 8) * mpx, 1.1 * mpx, 1.7 * mpx, fill: alpha(#9ad8ff, 1 - dp))
        }
        if kRep >= 2.4 {
          let bp5 = (kRep - 2.4) / 0.6
          circle(benchX, bt + (20 - bp5 * 4) * mpx, (1 + bp5 * 2.4) * mpx, fill: alpha(#ffffff, 0.6 * (1 - bp5)))
          text(str.plusRep, benchX + 14 * mpx, bt - bp5 * 10, size: 11, color: alpha(#ffe070, 1 - bp5), align: center, font: pixfont)
        }
        rect(benchX - 26, bt - 25, 52, 14, radius: 4, fill: alpha(#0a0a24, 0.7))
        text(str.mpOf(floor(mpNow), maxMp), benchX, bt - 18, size: 11, color: #ffb060, align: center, font: pixfont)
'''+t[j:]
rep('      stLabel: "ST"\n','      stLabel: "ST"\n      plusRep: "hup!"\n')
# the dog sits by the bench
rep('  let catDo = mode == "leave"','  let catDo = kWork ? "spot" : mode == "leave"')
rep('  let catTo = catDo == "door" ?','  let catTo = catDo == "spot" ? [benchX - 36 * mpx, benchY - 11 * cs] : catDo == "door" ?')
open('w90.owl','w').write(t)
