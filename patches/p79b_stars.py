# the stars come out by the clock, 19:00 to 04:00, whatever the weather. usage: p79b_stars.py in.owl out.owl
import sys
t=open(sys.argv[1]).read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),n,a[:160]); t=t.replace(a,b)
rep('  let clearSky = !rainy && !snowy\n','  let clearSky = !rainy && !snowy\n  // the stars are out, whatever the weather: it\'s real, and a rainy month shouldn\'t keep him from them\n  let starry = hour >= 19 || hour < 4\n')
rep('  let starOn = nightSky && clearSky && starK < 1','  let starOn = starry && starK < 1')
rep('if nightSky && clearSky {','if starry {',2)
rep('        } else if clearSky {\n','        } else if clearSky && !nightSky {\n')
rep('          if !nightSky {\n            say = {at: T, text: str.tooBright, color: #c4ccf4}\n          } else if !clearSky {\n            say = {at: T, text: str.cloudy, color: #c4ccf4}\n','          if !starry {\n            say = {at: T, text: str.tooBright, color: #c4ccf4}\n')
rep('      tooBright: "too bright for stars"\n      cloudy: "clouds in the way…"\n','      tooBright: "stars come out from 19:00 to 04:00"\n')
rep('zHint: "Each clear night, the telescope on the roof finds a shard.','zHint: "Each night from 19:00 to 04:00, the telescope on the roof finds a shard.')
rep("Each clear night, the roof's telescope finds","Each night from 19:00 to 04:00, the roof's telescope finds"); rep('finds a new star on a clear night, shooting','finds a new star each night, shooting')
for a,b in (('every 18 s on a clear night','every 18 s at night'),('a star for each clear night at','a star for each night at'),('telescope on a clear night: once','telescope: once'),('the telescope: a clear night shows','the telescope: the night shows')): rep(a,b)
open(sys.argv[2],'w').write(t)
