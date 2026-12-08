# the mage's cape drawn for each of his poses, as a picture; the Christmas pompom on the tip of his hat
import re
import capeart as ca
from chibi import K
t=open('w90.owl').read()
src=open('p54_creatures.py').read(); ns={}
exec('import base64,io\nfrom PIL import Image\n'+src[src.index('def asset('):src.index('W,H=cr.W')],ns)
asset,draw=ns['asset'],ns['draw']
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:150]); t=t.replace(a,b)
C=7; fr=ca.frames(); ks=list(fr); w,h=ca.PW,ca.PH-ca.BR
grid=[]
for i in range(0,len(ks),C):
    for l in(0,1): grid.append([ca.img(fr[n][l]) for n in ks[i:i+C]])
pom=K(); pom.ball(6,6,5,0,'s'); pom=pom.render(10,10)
rep('  let spSheet = {','  // the mage\'s cape for each pose: a row of what hangs behind him, then one of what lies over him\n'+asset('cpSheet',grid,w,h)+'  let cpFrame = {%s}\n  let xPom = [%s]\n  let spSheet = {'%(', '.join('%s: %d'%(n,i) for i,n in enumerate(ks)),', '.join('"%s"'%r for r in pom)))
rep('    let chHd = get(chHead,','    let cpF = get(cpFrame, chB, 0)\n    let chHd = get(chHead,')
d=lambda l:draw('cpSheet',C,len(grid),w,h,'cpF %% %d'%C if 0 else 'cpF % 7','floor(cpF / 7) * 2 + %d'%l,'-2 * mpx','14.933 * mpx','hdPx')
t,n=re.subn(r'( +)if hasCape && !isKnight && !chUp \{\n(?:.*\n){3} +\}\n',lambda m:m[1]+'if hasCape && !isKnight { '+d(0)+' }\n',t); assert n==2,n
t,n=re.subn(r'( +)if hasCape && chUp \{\n(?:.*\n){3} +\}\n',lambda m:m[1]+'if hasCape { '+d(1)+' }\n',t); assert n==2,n
rep('rect(11.5 * mpx, headY - pop - mpx, 3 * mpx, 3 * mpx, radius: mpx, fill: #ffffff)','sprite(xPom, (chUp ? 9 : 16.4) * mpx - 5 * hdPx, headY - pop + chDy + 1.8 * mpx - 5 * hdPx, hdPx, palette: {o: #2a2438, A: #8a88a8, B: #a8a6c4, C: #c8c8dc, D: #dcdcec, E: #ececf6, F: #f8f8ff, G: #ffffff})')
open('w90.owl','w').write(t)
