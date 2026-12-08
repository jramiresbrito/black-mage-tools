# 9.0.2's last touches: the frames it asks for, what he's told to do before what the calendar says, the news.
# usage: p72_v902.py in.owl out.owl
import re,sys
t=open(sys.argv[1]).read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:140]); t=t.replace(a,b)
m=re.search(r'(?m)^  // 60 fps on adventures[^\n]*\n  fps: [^\n]*\n',t)
rep(m[0],'''  // 60 fps on adventures and while he walks, 30 at home. Battery saver too: where a phone is slow, the launcher
  // halves this, and half of 60 still looks smooth
  fps: mode == "adventure" || advPhase != "" || walking ? 60 : 30
''')
# a workout or a meditation, once begun, isn't hidden by an event coming up
a=': live ? "live" : soon ? "vigil" : victory ? "victory" : cls == "druid" && medAt > 0 || cls == "knight" && workAt > 0 ? "meditate" : '
rep(a,': cls == "druid" && medAt > 0 || cls == "knight" && workAt > 0 ? "meditate" : live ? "live" : soon ? "vigil" : victory ? "victory" : ')
rep('version: "9.0.1"','version: "9.0.2"')
m=re.search(r'(?m)^      n90a: ',t); t=t[:m.start()]+'''      n902a: "Much smoother: out on adventures and when he walks, up to 60 frames a second. The number at the top right is how many you get."
      n902b: "The Archer's arrows have one button, the same at home and in a dungeon."
      n902c: "The Knight's workout and the Druid's meditation show even with an event coming up."
'''+t[m.start():]
rep('      d7dec: "7 Dec 2026"\n','      d7dec: "7 Dec 2026"\n      d8dec: "8 Dec 2026"\n')
rep('    {v: "9.0", date: str.d7dec','    {v: "9.0.2", date: str.d8dec, items: [str.n902a, str.n902b, str.n902c]},\n    {v: "9.0", date: str.d7dec')
open(sys.argv[2],'w').write(t)
