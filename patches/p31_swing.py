t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:100]); t=t.replace(a,b)
# the dummy: he walks up and strikes it
rep('''          if T - sv.at > 0.7 || sv.at > T {
            if isArcher || mpNow >= fireCost {
              let trained''','''          if isKnight ? T >= swing.at + 0.8 : T - sv.at > 0.7 || sv.at > T {
            if isArcher || mpNow >= fireCost {
              let trained''')
rep('''              shot = {at: T, tx: dumCX, ty: dumCY, crit: random() < 0.15,''','''              let sx1 = clamp(dumX - sprW + 2 * mpx, x0, rx1)
              let sy1 = clamp(dumY + 30 * mpx - sprH, y0, y1)
              let strikeAt = T + (isKnight ? sqrt(pow(sx1 - roomPX, 2) + pow(sy1 - roomPY, 2)) / 70 : 0)
              if isKnight {
                // up to it first, then the sword
                if strikeAt > T + 0.05 { rw = {at: T, fx: roomPX, fy: roomPY, tx: sx1, ty: sy1} }
                swing = {at: strikeAt, left: false}
              } else { shot = {at: T, tx: dumCX, ty: dumCY, crit: random() < 0.15,''')
rep('''el: isArcher ? (shotEl == "none" ? "plain" : shotEl) : ""}
              stats = set(stats, "train"''','''el: isArcher ? (shotEl == "none" ? "plain" : shotEl) : ""} }
              stats = set(stats, "train"''')
for w in ('trainXp','trainDone'): rep('say = {at: T + 0.7, text: str.%s'%w,'say = {at: strikeAt + (isKnight ? 0.2 : 0.7), text: str.%s'%w)
rep('let dk2 = T >= sv.at + 0.6 && T - sv.at < 1.6 ?','let dk2 = isKnight ? (T >= swing.at + 0.15 && T - swing.at < 1.15 ? sin((T - swing.at - 0.15) * 14) * (1.15 - (T - swing.at)) * 10 : 0) : T >= sv.at + 0.6 && T - sv.at < 1.6 ?')
# no Fire at the boss in any case, and he faces what he strikes
rep('        } else if bossLive && pow(tapX - bossCX, 2)','        } else if !isKnight && bossLive && pow(tapX - bossCX, 2)')
rep('    let flip = walking ?','    let flip = isKnight && T >= swing.at && T - swing.at < 0.5 ? swing.left : walking ?')
# the blade's trail
import re
pat=re.compile(r'( +)  rotate\(ks >= 0 \? lerp\(-50, 100, ks\)')
ms=list(pat.finditer(t)); assert len(ms)==2
for m in reversed(ms):
    i=m.group(1)+'  '
    b=f'''{i}if ks >= 0 {{
{i}  path(range(9).map(q => [20 * mpx + cos(rad(-140 + 150 * ks * q / 8)) * 15 * mpx, bodyY + 7 * mpx + sin(rad(-140 + 150 * ks * q / 8)) * 15 * mpx]), stroke: alpha(kEl != "" ? elCol[kEl] : #ffffff, 0.85 * (1 - ks)), width: 3 * mpx)
{i}}}
'''
    t=t[:m.start()]+b+t[m.start():]
open('w90.owl','w').write(t)
