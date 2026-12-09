# the pet at home walks to where it's going. At his heels, it was put at his side every frame, sitting down.
# usage: p78_pet.py in.owl out.owl
import sys,re
t=open(sys.argv[1]).read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),n,a[:160]); t=t.replace(a,b)
rep('    follow: [mageX + sprW - 2 * cs, mageY','    follow: [heelL ? mageX - 8 * cs : mageX + sprW - 2 * cs, mageY')
rep('  let ownPos = {\n','  // which side of him it keeps to: behind him\n  state heelL = false\n  let ownPos = {\n')
i=t.index('  let catWalk = catDo == cOwn'); j=t.index('  let catTo = ',i); k=t.index('\n',j)+1; e=t.index('  let catLeft = ',k); e=t.index('\n',e)+1
to=t[j:k].rstrip('\n'); print(to[-160:])
t=t[:i]+to+'''
  // where it is: it walks there, faster from afar, at whatever it's busy with. At first, and while he's out, it's there.
  state catAt = {x: 0, y: 0, t: -100, v: 0, left: false}
  every frame {
    let dx = catTo[0] - catAt.x
    let dy = catTo[1] - catAt.y
    let far = sqrt(dx * dx + dy * dy)
    let d = T - catAt.t
    if walking && abs(walkDX) > 4 && heelL != (walkDX > 0) { heelL = walkDX > 0 }
    if catAt.t < 0 || d < 0 || d > 2 || mode == "adventure" {
      catAt = {x: catTo[0], y: catTo[1], t: T, v: 0, left: false}
    } else {
      let v = far < 1 ? 0 : min(130, 12 + far * 3)
      let k = far < 1 ? 1 : min(1, v * d / far)
      catAt = {x: catAt.x + dx * k, y: catAt.y + dy * k, t: T, v: v, left: abs(dx) > 1 ? dx < 0 : catAt.left}
    }
  }
  let catNew = catAt.t < 0
  let catX = catNew ? catTo[0] : catAt.x
  let catY = catNew ? catTo[1] : catAt.y
  // walking, curled up, or sitting up
  let catPose = !catNew && catAt.v > 18 || catDo == "yarn" ? "walk" : catDo == "bed" || catDo == "hearth" ? "loaf" : "sit"
  let catLeft = !catNew && catAt.left
'''+t[e:]
t,n=re.subn(r'  let cOwnPrev = .*\n','',t); assert n==1
open(sys.argv[2],'w').write(t)
