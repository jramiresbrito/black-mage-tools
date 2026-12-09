# the mage's and the Druid's staff stays in the hand as they walk, as the Archer's bow does (p75_bow.py).
# usage: p76_staff.py in.owl out.owl [angle]
import sys,json,math,re
t=open(sys.argv[1]).read(); A=float(sys.argv[3]) if len(sys.argv)>3 else 45
BODY=json.load(open('chibi.json'))[1]['robe']
def box(n):                                   # the hand in the side views' art, in the body's pixels
    q=[(x,y) for y,r in enumerate(BODY[n]) for x,c in enumerate(r) if c in 'PQ']; x=[a for a,_ in q]; y=[b for _,b in q]
    return min(x),min(y),max(x)-min(x)+1,max(y)-min(y)+1
P={}
for n,p in (('S0',0),('S1',.25),('S2',.5),('S3',.75)):
    x,y,w,h=box(n)
    P[n]=(round(-2+(x+w/2)*.4,2),round(14.933+(y+h/2)*.4-16,2),round(A+5*math.cos(2*math.pi*p)),x,y,w,h)
S=(18.9,9.7,8.7)                              # standing, as it was
for v in 'FB':
    for n,st in (('W',1),('X',-1)): P[v+n]=(S[0],round(S[1]-.4-st*.533,2),S[2])
print(P)
g=lambda v:'['+', '.join(f'{x:g}' for x in v)+']'
a='  let hF = max(0, indexOf(["F", "FW"'; assert t.count(a)==1
t=t.replace(a,'  // the same for the staff\n  let stP = get({'+', '.join(f'{k}: {g(v)}' for k,v in P.items())+'}, chB, '+g(S)+')\n'+a)
def new(m):
    I,which=m[1],m[2]
    return '\n'.join(I+l for l in ('translate(stP[0] * q_mpx, q_bodyY + stP[1] * q_mpx) {','  rotate(stP[2], 0, 0) {','    scale(wpK, wpK, 0, 0) {',
      f'      translate(-5.33 * q_mpx, -20 * q_mpx) {{ clip(0, 0, 27 * (0.4 * q_mpx), 73 * (0.4 * q_mpx)) {{ image(wpStaffs, 0 - ({which} * 29 + 1) * (0.4 * q_mpx), 0 - (0.4 * q_mpx), 116 * (0.4 * q_mpx), 75 * (0.4 * q_mpx)) }} }}',
      '      circle(0, -15.3 * q_mpx, (5.4 + 0.5 * sin(q_T * 2.4)) * q_mpx, fill: radial(0, -15.3 * q_mpx, 6 * q_mpx, [alpha(wpTip, 0.4), alpha(wpTip, 0)]))',
      '    }','  }','}',
      'if chSide { translate(-2 * q_mpx, 14.933 * q_mpx) { scale(q_hdPx, q_hdPx, 0, 0) { clip(stP[3], stP[4], stP[5], stP[6]) { image(hBody, 0 - (hF % 7) * 61 - 1, 0 - floor(hF / 7) * 45 - 1, 427, 90) } } } }'))+'\n'
t,n=re.subn(r'( *)scale\(wpK, wpK, 18\.9 .*\n *rotate\(8\.7, .*\n *clip\(\(18\.9 - 5\.33\).*?- \((\([^()]*\)) \* 29 .*\n *circle\(18\.9 .*\n *\}\n *\}\n',new,t); assert n==4,n
open(sys.argv[2],'w').write(t)
