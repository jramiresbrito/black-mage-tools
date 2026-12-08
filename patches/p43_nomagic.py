t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]); t=t.replace(a,b)
# ---- the Knight casts nothing
# a Fire thrown before a reload or a change of class, its time coming round again
rep('  let sv = D.shot.u != null','  let sv = isKnight ? {at: -100, tx: 0, ty: 0, crit: false} : D.shot.u != null')
# the sparks and flash of opening the menu
rep('  let crystalCast = T >= castAt','  let crystalCast = !isKnight && T >= castAt')
# trying out spells when he's idle
rep('roll < 0.58 ? "spell" : isFish','roll < 0.58 ? (cls == "knight" ? "look" : "spell") : isFish')
# Fire at the crystal as an event starts, and his magic flowing into it after
rep('firstMin ? "fire" : live','firstMin && cls != "knight" ? "fire" : live')
rep('      if mode == "live" {\n','      if mode == "live" && !isKnight {\n')
# and for anyone, a Fire left over from before a reload is forgotten
rep('  let kTrain = isKnight && mode == "room"','  when D.T == null && shot.at > T + 1 { shot = merge(shot, {at: -100}) }\n  let kTrain = isKnight && mode == "room"')
open('w90.owl','w').write(t)
