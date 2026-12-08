# 9.0.4: scenes that play once, and heroes that walk forward. usage: p74_v904.py w903.owl w904.owl (w903 is Simon's, from main)
# A scene was "since when", by the launcher's clock. That clock starts over when the widget loads again, and the widget's screen
# has one of its own, so a scene could play again long after, or not when it should. Now each counts the seconds it's been shown.
import re,sys
t=open(sys.argv[1]).read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),n,a[:160]); t=t.replace(a,b)
# ---- the states
rep('  state rebirthAt = -100\n  state transAt = -100\n','  // scenes: the seconds each has been shown, below 0 while it waits, -100 when it\'s off. Not since when: the\n  // clock starts over on a reload, and the screen has its own, so a scene would play again, or never\n  state rebirthT = -100\n  state transT = -100\n')
rep("  // when the credits roll began; a time from before a reload is dropped on load\n  state creditsAt = -100\n",'  state creditsT = -100\n')
rep('  state lvlUpAt = -100\n','  state lvlUpT = -100\n')
rep('  state zFound = {at: -100, k: 0}\n','  state zSign = 0\n  state zFoundT = -100\n')
rep('  state zEndAt = -100\n','  state zEndT = -100\n')
rep('  on now first { creditsAt = -100 }\n','')
# ---- the stopwatches
rep("  // 60 fps while he's out on an adventure","  // the scenes' stopwatches go by the clock where it runs on, as dt stops at 0.1 and battery saver draws slower\n  // than that; where the clock jumps, by dt\n  state frameAt = 0\n  every frame {\n    let d = T > frameAt && T - frameAt < 1 ? T - frameAt : dt\n    frameAt = T\n"+''.join(f'    if {v} > -100 {{ {v} = {v} + d < {n} ? {v} + d : -100 }}\n' for v,n in (('rebirthT',5),('transT',2),('lvlUpT','2.5'),('zFoundT',7),('zEndT',18),('creditsT',24)))+"  }\n  // 60 fps while he's out on an adventure")
# ---- reborn, another class, a level
rep('rebirthAt = T\n','rebirthT = 0\n',3)
rep('transAt = T\n','transT = 0\n',2)
rep('on level { if value > old && (T - transAt > 1 || transAt > T) { lvlUpAt = T } }','on level { if value > old && (transT == -100 || transT > 1) { lvlUpT = 0 } }')
rep('let lvlFlash = T >= lvlUpAt && T - lvlUpAt < 2.5','let lvlFlash = lvlUpT >= 0')
rep('let lp = (q_T - lvlUpAt) / 2.5','let lp = lvlUpT / 2.5')
rep('if q_T >= transAt && q_T - transAt < 2 {','if transT >= 0 {'); rep('let tt = (q_T - transAt) / 2\n','let tt = transT / 2\n')
rep('if q_T >= rebirthAt && q_T - rebirthAt < 5 {\n        let rbt = q_T - rebirthAt\n','if rebirthT >= 0 {\n        let rbt = rebirthT\n')
# ---- the zodiac
rep('zFound = {at: gazeAt, k: sign}','zSign = sign\n        zFoundT = T - gazeAt')
rep('if q_T >= zFound.at && q_T - zFound.at < 7 {','if zFoundT >= 0 {'); rep('let zt = q_T - zFound.at\n','let zt = zFoundT\n'); t=t.replace('zFound.k','zSign')  # a new name, as a reload keeps states by name
rep('zEndAt = max(T + 0.5, zFound.at > T - 7 && zFound.at < T + 60 ? zFound.at + 7 : 0)','zEndT = 0 - max(0.5, zFoundT > -60 ? 7 - zFoundT : 0)')
rep("  // a scene from before a reload can lie ahead of the clock\n  when D.T == null && zEndAt > T + 80 { zEndAt = -100 }\n",'')
rep('let zEnding = T >= zEndAt && T - zEndAt < 18','let zEnding = zEndT >= 0'); rep('if T - zEndAt > 2 { zEndAt = -100 }','if zEndT > 2 { zEndT = -100 }'); rep('let zt = q_T - zEndAt\n','let zt = zEndT\n'); rep('zEndAt = T + 0.6','zEndT = -0.6')
# ---- the credits
rep('let rolling = T >= creditsAt && T - creditsAt < 24','let rolling = creditsT >= 0'); rep('creditsAt = T + 4\n','creditsT = -4\n',3); rep('        creditsAt = -100\n','        creditsT = -100\n'); rep('let ct = q_T - creditsAt\n','let ct = creditsT\n'); rep('creditsAt = T + 0.6','creditsT = -0.6')
assert not re.search(r'\b(rebirthAt|transAt|lvlUpAt|zEndAt|creditsAt|zFound)\b',t),re.findall(r'.*(?:rebirthAt|transAt|lvlUpAt|zEndAt|creditsAt|zFound\.).*',t)
# ---- the walk: a foot lifted on its way back and slid forward, so its frames play the other way around
rep('["S0", "S1", "S2", "S3"][chQ]','["S0", "S3", "S2", "S1"][chQ]'); rep('[7, 8, 9, 10][floor(T * 8) % 4]','[7, 10, 9, 8][floor(T * 8) % 4]'); rep('q_walking ? 2 + floor(q_T * 8) % 4','q_walking ? 5 - floor(q_T * 8) % 4')
# ---- 9.0.4
rep('version: "9.0.3"','version: "9.0.4"')
rep('    {v: "9.0.2", date: str.d8dec,','    {v: "9.0.4", date: str.d8dec, items: [str.n904a, str.n904b]},\n    {v: "9.0.2", date: str.d8dec,')
rep('      n902a: "','      n904a: "Scenes such as the rebirth play when they should, and no longer again out of nowhere."\n      n904b: "All four heroes and the panther walk forward. Look closely: they had been moonwalking."\n      n902a: "')
open(sys.argv[2],'w').write(t)
