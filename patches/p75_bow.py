# the Archer's bow stays in his hand as he walks. It was drawn at one place, where his hand is when he stands.
# The glove comes from chibi.json. usage: p75_bow.py in.owl out.owl [angle]
import sys,json
t=open(sys.argv[1]).read(); A=float(sys.argv[3]) if len(sys.argv)>3 else 62
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),n,a[:160]); t=t.replace(a,b)
# where the hand is, from the bodies' own numbers (chibi.py, body): x, y under bodyY, in old pixels; and the bow's tilt
import math
def hand(sx,sy,hx,hy):
    d=math.hypot(hx-sx,hy-sy); return round((hx+(hx-sx)/d*4.4)/3-2,2),round((hy+(hy-sy)/d*4.4)/3-2.667-16,2)
# the glove in the side views' art, drawn again over the grip: its box in the body's pixels
BODY=json.load(open('chibi.json'))[1]['tunic']
def box(n):
    q=[(x,y) for y,r in enumerate(BODY[n]) for x,c in enumerate(r) if c in 'PQ']; x=[a for a,_ in q]; y=[b for _,b in q]
    return min(x),min(y),max(x)-min(x)+1,max(y)-min(y)+1
P={}
for n,p in (('S0',0),('S1',.25),('S2',.5),('S3',.75)):
    c=math.cos(2*math.pi*p); sw=2.4*c; by=-1.4 if p in(.25,.75) else 0
    P[n]=(*hand(39,69+by,43-sw*1.4,79+by),round(A+9*c),*box(n))
F=hand(53.6,67,57.5,79); S=(18.68,9.2,7)      # standing, as it was
for v in 'FB':
    for n,st in (('W',1),('X',-1)):
        h=hand(53.6,67-1.2,57.5,79-1.2-st*1.6); P[v+n]=(round(S[0]+h[0]-F[0],2),round(S[1]+h[1]-F[1],2),7-st*2)
print(P)
g=lambda v:'['+', '.join(f'{x:g}' for x in v)+']'
a='  // his bow\'s tilt, in degrees down\n'
rep(a,'  // the bow when he isn\'t shooting: where his hand is in each pose, across and under bodyY, and its\n  // tilt; from the side, the box of his glove, drawn again over the grip\n  let bowAt = {'+', '.join(f'{k}: {g(v)}' for k,v in P.items())+'}\n'+a)
i=t.index('  let hF = max(0, indexOf(["F", "FW"'); t=t[:i]+'  let bwP = get(bowAt, chB, '+g(S)+')\n'+t[i:]
import re
bow='''{I}translate(bwP[0] * q_mpx, q_bodyY + bwP[1] * q_mpx) {
{I}  rotate(bwP[2], 0, 0) {
{I}    scale(0.4 * wpK * q_mpx, 0.4 * wpK * q_mpx, 0, 0) {
{I}      line(-10.5, -25.75, -10.5, 25.75, stroke: alpha(#f4f0e0, 0.85), width: 1 / (0.4 * q_mpx))
{I}      translate(-14.67, -28.33) { clip(0, 0, 19, 57) { image(wpBows, 0 - (indexOf(owned, "elven") >= 0 ? 2 : indexOf(owned, "yew") >= 0 ? 1 : 0) * 21 - 1, -1, 63, 59) } }
{I}    }
{I}  }
{I}}
{I}if chSide { translate(-2 * q_mpx, 14.933 * q_mpx) { scale(q_hdPx, q_hdPx, 0, 0) { clip(bwP[3], bwP[4], bwP[5], bwP[6]) { image(hBody, 0 - (hF % 7) * 61 - 1, 0 - floor(hF / 7) * 45 - 1, 427, 90) } } } }
'''
t,n=re.subn(r'( *)translate\(-5 \* q_mpx, 3 \* q_mpx\) \{\n *scale\(wpK, wpK, 22 .*\n *rotate\(7, .*\n *line\(19\.9 .*\n *clip\(18\.23 .*\n *\}\n *\}\n *\}\n',lambda m:bow.replace('{I}',m[1]),t); assert n==2,n
open(sys.argv[2],'w').write(t)
