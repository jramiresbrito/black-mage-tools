# his level and XP, always at the top middle; the sky's signs sit under it
import sys
p=sys.argv[1]; t=open(p).read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:110]); t=t.replace(a,b)
rep('      // ---- the menu window: the omen, his level and his MP ----\n','''      // ---- his level and the XP to the next, at the top middle ----
      // out there it goes under the hearts when they reach it
      let xpOut = mode == "adventure"
      let xpY = xpOut && fx + 2 + av.maxHp * heartStep > W / 2 - 60 ? 22 : 5
      if roomy && (hudTall || !xpOut) {
        let xpX = W / 2 - 54
        rect(xpX, xpY, 108, 18, radius: 5, fill: alpha(#0a0a24, 0.75))
        text(str.lvTight(level), xpX + 7, xpY + 9, size: 12, color: lvlFlash && floor(T * 8) % 2 == 0 ? #ffffff : #ffe070, align: start, font: pixfont)
        rect(xpX + 40, xpY + 6, 61, 6, radius: 2, fill: #26264e)
        rect(xpX + 40, xpY + 6, 61 * clamp((xp - prevXp) / (nextXp - prevXp), 0, 1), 6, radius: 2, fill: linear(xpX + 40, 0, xpX + 101, 0, [#ffb040, #ffe890]))
      }

      // ---- the menu window: the omen, his level and his MP ----
''')
rep('topW * 0.08 + q[1] * zu','max(26, topW * 0.2) + q[1] * zu',2)
rep('let zu = min(W * 0.01, topW * 0.045)','let zu = min(W * 0.01, topW * 0.034)')
rep('      n82d: "','      n82e: "His level and XP show at the top all the time."\n      n82d: "')
rep('str.n82c, str.n82d]}','str.n82c, str.n82d, str.n82e]}')
import re
t,n=re.subn(r'      (sageChart: "|sageStar: \()[^\n]*\n','',t); print('unused texts removed',n)
open(p,'w').write(t)
