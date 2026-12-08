# the weapons, smaller: shrunk round the grip, so they stay in his hand
import re
t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:140]); t=t.replace(a,b)
rep('  let kTrain = isKnight && mode','  // how big his sword, staff or bow is drawn\n  let wpK = 0.8\n  let kTrain = isKnight && mode')
def wrap(rx,piv,n=2):
    global t
    L=list(re.finditer(rx,t)); assert len(L)==n,(len(L),rx)
    for q in reversed(L):
        ind=re.match(r' *',q[0])[0]
        t=t[:q.start()]+ind+'scale(wpK, wpK, %s) {\n'%piv+''.join('  '+l+'\n' for l in q[0].splitlines())+ind+'}\n'+t[q.end():]
# the sword and its arc
wrap(r' +if kEl != "" \{ line\(hdx, hdy, hdx \+ bvx \* bl(?:.*\n)+?(?= +// his arm, down from)','hdx, hdy')
wrap(r' +path\(range\(10\)\.map\(q => lerp\(sw0, swp.*\n','hdx, hdy')
# the staffs: in hand, then mid-blow
wrap(r' +line\(18 \* mpx, bodyY \+ 15 \* mpx, 22 \* mpx, headY \+ 5 \* mpx(?:.*\n)(?: +(?:line|circle|rect)\(.*\n){4}','18.9 * mpx, bodyY + 9.7 * mpx',4)
wrap(r' +rotate\(sa5, sx5, sy5\) \{\n(?:.*\n){4} +\}\n','sx5, sy5',4)
t,n=re.subn(r'(sin\(rad\(sa5 - k \* 15\)\)|cos\(rad\(sa5 - k \* 15\)\)) \* 15 \* mpx',r'\1 * 15 * wpK * mpx',t); assert n==8,n
# the bow: at his side, then drawn
wrap(r' +for w5 in \[0, 1\] \{\n(?:.*\n)+?(?= +\} else \{\n +translate\(-3\.6)'.replace('(?:.*\\n)+?','(?:.*\\n)+?(?= +\\}\\n +\\} else \\{\\n +translate\\(-3)').replace('(?= +\\} else \\{\\n +translate\\(-3\\.6)',''),'bx5, by5')
L=list(re.finditer(r'( +)translate\(-3\.6 \* mpx, 2 \* mpx\) \{\n((?: +(?:path|line)\(.*\n){3})',t)); assert len(L)==2
for q in reversed(L): t=t[:q.start(2)]+q[1]+'  scale(wpK, wpK, 22 * mpx, bodyY + 7 * mpx) {\n'+q[2]+q[1]+'  }\n'+t[q.end():]
open('w90.owl','w').write(t)
