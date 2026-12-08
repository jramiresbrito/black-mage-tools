t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:110]); t=t.replace(a,b)
import re
# the bench, where he lies, and the tap
rep('  // meditating: the seconds a level takes, and this one\n','''  // the Knight's bench press, over the pond
  let benchY = circY + 1 * mpx
  let kWork = isKnight && workAt > 0 && mode == "meditate" && roomy
  let kLift = kWork ? 0.5 - 0.5 * cos(T * 2.4) : 0
  // meditating: the seconds a level takes, and this one
''')
rep('abs(x - rugCX) < 12 * mpx && abs(y - circY) < 6 * mpx {\n        kAsk = "work"','abs(x - rugCX) < 22 * mpx && y >= benchY - 26 * mpx && y <= benchY + 3 * mpx {\n        kAsk = "bench"')
rep('    } else if ask == "work" {\n','    } else if ask == "work" || ask == "bench" {\n')
rep('''      } else if !outThere && !inRoom {
        go = {at: -100, fx: 0, fy: 0, tx: 0, ty: 0, hold: 0}
        workAt = nowS
        say = {at: T, text: str.kWorking, color: #ffe070}
      }''','''      } else if ask == "bench" && !outThere && !inRoom {
        // over to the bench first
        go = {at: T, fx: mageX, fy: mageY, tx: midX, ty: midY, hold: 60, work: true}
        haptic()
      } else if !outThere {
        room = {id: "", at: -100, until: -100}
        go = {at: -100, fx: 0, fy: 0, tx: 0, ty: 0, hold: 0}
        workAt = nowS
        say = {at: T, text: str.kWorking, color: #ffe070}
      }''')
rep('  // sent off, he stops working out','''  // he reaches the bench and lies down
  when isKnight && mode == "go" && go.work == true && gPhase >= 1 {
    go = {at: -100, fx: 0, fy: 0, tx: 0, ty: 0, hold: 0}
    workAt = nowS
    say = {at: T, text: str.kWorking, color: #ffe070}
  }
  // sent off, he stops working out''')
rep('let doingText = mode == "room"','let doingText = kWork ? str.kWorking : mode == "room"')
rep("      if mode == \"meditate\" {\n","      if mode == \"meditate\" && !kWork {\n")
# drawn: the bench behind everything that walks
m=list(re.finditer(r"( +)if roomy \{\n +// the study's notice board: letters",t)); assert len(m)==1
i=m[0].start()
t=t[:i]+'''      if isKnight && roomy {
        // the bench: its legs, the pad, the rack with the bar waiting on it
        translate(rugCX, benchY) { scale(1, 0.2, 0, 0) { circle(0, 0, 22 * mpx, fill: alpha(#000000, 0.35)) } }
        rect(rugCX - 15 * mpx, benchY - 7 * mpx, 2 * mpx, 7 * mpx, fill: #3a3e4a)
        rect(rugCX + 12 * mpx, benchY - 7 * mpx, 2 * mpx, 7 * mpx, fill: #3a3e4a)
        rect(rugCX - 18 * mpx, benchY - 9 * mpx, 35 * mpx, 3 * mpx, radius: mpx, fill: #8a2a30)
        rect(rugCX - 18 * mpx, benchY - 9 * mpx, 35 * mpx, mpx, radius: mpx, fill: #c04a50)
        rect(rugCX + 3 * mpx, benchY - 25 * mpx, 1.6 * mpx, 25 * mpx, fill: #5a6070)
        rect(rugCX + 1.4 * mpx, benchY - 25 * mpx, 4.8 * mpx, 1.4 * mpx, fill: #7a8294)
        if !kWork {
          circle(rugCX + 3.8 * mpx, benchY - 28 * mpx, 5.5 * mpx, fill: #23262e, stroke: #4a505e, width: mpx)
          circle(rugCX + 3.8 * mpx, benchY - 28 * mpx, 1.5 * mpx, fill: #c8ccd8)
        }
      }
'''+t[i:]
# drawn: him on it
k=t.index('      } else if !lying {\n        translate(mx + sprW / 2, my + sprH - mpx) {')
t=t[:k]+'''      } else if kWork {
        // on his back, pressing the bar
        let cx5 = rugCX - 1 * mpx
        let cy5 = benchY - 17 * mpx
        let py5 = cy5 - (12 + kLift * 8) * mpx
        rotate(-90, cx5, cy5) {
          sprite(head, cx5 - 12 * mpx, cy5 - 16 * mpx, mpx, palette: pal)
          sprite(bodyFront, cx5 - 12 * mpx, cy5, mpx, palette: kLift > 0.75 ? palShut : pal)
          sprite(hoodSides, cx5 - 12 * mpx, cy5, mpx, palette: pal)
        }
        for ox in [1, 7] {
          line(cx5 + ox * mpx, cy5 - 3 * mpx, cx5 + 4 * mpx, py5, stroke: #6a7488, width: 2.6 * mpx)
        }
        circle(cx5 + 4 * mpx, py5, 6.5 * mpx, fill: #23262e, stroke: #4a505e, width: mpx)
        circle(cx5 + 4 * mpx, py5, 1.6 * mpx, fill: #c8ccd8)
        // sweat, and how far he's got
        for k in range(3) {
          let dp = (T * 0.7 + k / 3) % 1
          rect(cx5 - (12 - k * 3) * mpx, cy5 - (6 - dp * 12) * mpx, mpx, 1.6 * mpx, fill: alpha(#9ad8ff, 1 - dp))
        }
        text(str.mpOf(floor(mpNow), maxMp), rugCX, benchY - 40 * mpx, size: 12, color: #ffb060, align: center, font: pixfont)
'''+t[k:]
open('w90.owl','w').write(t)
