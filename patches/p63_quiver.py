# the Archer's quiver button: one, the same at home, in the rooms and out in a dungeon, only moved
import re
t=open('w902.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:140]); t=t.replace(a,b)
rep('''  // the Archer's quiver at home, where "go home" is out there
  let hqW = 44
  let hqX = W - wall - hqW - 4
  let hqY = 5
''','')
m=re.search(r'\n  let mode = .*\n',t); t=t[:m.end()]+'''  // the Archer's quiver, what he shoots next: a tap switches it. At home it's
  // where "go home" is out there, and out there it's by his Ethers
  let hqW = 44
  let hqH = 22
  let hqX = mode == "adventure" ? fx + 52 : W - wall - hqW - 4
  let hqY = mode == "adventure" ? 22 : 5
'''+t[m.end():]
# one tap
rep('''      } else if isArcher && mode != "adventure" && x >= hqX - 4 && y <= hqY + 26 {
        // the quiver, at home
''','''      } else if isArcher && x >= hqX - 6 && x <= hqX + hqW + 14 && y >= hqY - 6 && y <= hqY + hqH + 6 {
        // the quiver
''')
m=re.search(r'        \} else if mode == "adventure" && isArcher && x >= fx \+ 46 && x < fx \+ 86 && y >= 18 && y <= 44 \{\n((?:          .*\n)+)',t); print('old tap:',m[1]); t=t[:m.start()]+t[m.end():]
# one drawing
m=re.search(r'      if isArcher \{\n(?:        //.*\n)*        let hqC = .*\n(?:        .*\n)+      \}\n',t); home=m[0]; t=t[:m.start()]+t[m.end():]
m=re.search(r"      if isArcher \{\n        // the quiver: what he shoots next and how many; tap to switch\n(?:        .*\n)+      \}\n",t); t=t[:m.start()]+t[m.end():]
print(home)
home=home.replace('if isArcher {','if isArcher && !(zEnding && !outThere) && !((D.T ?? time) >= room.at && (D.T ?? time) - room.at < 0.5) {',1).replace('hqW, 22, radius: 5','hqW, hqH, radius: 5').replace('hqW - 2.4, 19.6, radius','hqW - 2.4, hqH - 2.4, radius')
a='      let fadeA = mode == "leave"'; assert t.count(a)==1; i=t.index(a); j=t.rindex('\n',0,i)+1
while t[:j].split('\n')[-2].strip().startswith('//'): j=t.rindex('\n',0,j-1)+1
t=t[:j]+home+t[j:]
open('w902.owl','w').write(t)
