# No "LEVEL UP!" over the store's pictures, which set his XP. usage: p82_flash.py in.owl out.owl
import sys
t=open(sys.argv[1]).read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),n,a[:160]); t=t.replace(a,b)
rep('  let lvlFlash = lvlUpT >= 0\n','  // not in a preview, where setting his XP would show it\n  let lvlFlash = lvlUpT >= 0 && D.T == null\n')
open(sys.argv[2],'w').write(t)
