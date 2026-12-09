# Stargazer takes three nights, like the Astral Sage, not seven. usage: p81_stargazer.py in.owl out.owl
import sys
t=open(sys.argv[1]).read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),n,a[:160]); t=t.replace(a,b)
rep('d: str.dStarD(7), v: get(stats, "stars", 0), n: 7, g: 250','d: str.dStarD(3), v: get(stats, "stars", 0), n: 3, g: 250')
rep('str.n905e, str.n905f]}','str.n905e, str.n905f, str.n905g]}')
x='      n905f: "Small tiles have a door too, so you can go to a dungeon from two rows up."\n'
rep(x,x+'      n905g: "The Stargazer deed takes three nights, not seven."\n')
open(sys.argv[2],'w').write(t)
