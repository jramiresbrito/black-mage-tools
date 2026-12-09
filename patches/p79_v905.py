# 9.0.5's version and news. usage: p79_v905.py in.owl out.owl
import sys
t=open(sys.argv[1]).read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),n,a[:160]); t=t.replace(a,b)
rep('version: "9.0.4"','version: "9.0.5"')
rep('    {v: "9.0.4", date: str.d8dec,','    {v: "9.0.5", date: str.d8dec, items: [str.n905a, str.n905b, str.n905c, str.n905d]},\n    {v: "9.0.4", date: str.d8dec,')
rep('      n904a: "','      n905a: "In a fight, everyone faces the enemy: up, down, left or right."\n      n905b: "Bows and staffs stay in the hand on the move."\n      n905c: "The pet at home walks at your heels, rather than sliding along sitting down."\n      n905d: "The stars come out every night from 19:00 to 04:00, even when it rains where you are."\n      n904a: "')
open(sys.argv[2],'w').write(t)
