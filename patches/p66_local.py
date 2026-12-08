# the values the big Canvas reads over and over: read once a frame, into locals. A global's read goes through
# Compose's tracking; a local's doesn't. usage: p66_local.py in.owl out.owl
import re,sys
t=open(sys.argv[1]).read()
HOT='mpx W camX camB camC camV camP bossGateX fy fx forest T Tq av spikesUp topW startX winR winX winY awake mode stoneY pondR pondX pondY floorH floorW sceneH isArcher isDruid isKnight boardX boardY doing roomy sv potR potX potY walking atkT vlAt hdPx bodyY cs cpx trY dg vials hqX hqY heartStep catDo catPose wild hbX sprW sprH mageX mageY hX hW wall'.split()
i=t.index('\n  Canvas {',t.index('\n  Box {\n  Canvas {')+20)          # the animated one
e=t.find('\n  // the HUD: over',i)
if e<0: e=t.index('\n  screen {',i)
body=t[i:e]; L=body.split('\n')
# past its handlers: the first drawing line at the Canvas's own depth
k=2
while True:
    l=L[k]
    if re.match(r'    \w+: ?',l) or re.match(r'    on\w+',l):
        if l.rstrip().endswith('{') or '{ ' in l and l.count('{')>l.count('}'):
            k+=1
            while not re.match(r'    \}',L[k]): k+=1
        k+=1; continue
    if l.strip()=='' or l.strip().startswith('//'): k+=1; continue
    break
print('drawing starts at canvas line',k,':',L[k][:100])
head,draw='\n'.join(L[:k]),'\n'.join(L[k:])
code=re.sub(r'//.*','',draw)
bound=set(re.findall(r'\blet (\w+)',code))|set(re.findall(r'\bfor (\w+)',code))|set(re.findall(r'\bfor \w+, (\w+) in',code))|set(re.findall(r'(\w+) =>',code))|{x for g in re.findall(r'\(([\w, ]+)\) =>',code) for x in g.replace(' ','').split(',')}
glob=set(re.findall(r'(?m)^  (?:let|state) (\w+)',t))
hot=[h for h in HOT if h in glob and h not in bound]; print('skipped:',[h for h in HOT if h not in hot])
# not after a dot, not a key (x:), outside plain strings but inside ${...}
def sub(code):
    out=[];p=0
    for m in re.finditer(r'//[^\n]*|"(?:[^"\\$]|\\.|\$(?!\{)|\$\{[^}]*\})*"',code):
        out.append(names(code[p:m.start()])); s=m[0]
        out.append(s if s.startswith('//') else re.sub(r'\$\{([^}]*)\}',lambda q:'${'+names(q[1])+'}',s)); p=m.end()
    out.append(names(code[p:])); return ''.join(out)
pat=re.compile(r'(?<![.\w#])('+'|'.join(hot)+r')\b(?!\s*:(?!:)(?![^\n]*\?))(?!\w)')
key=re.compile(r'[{,(]\s*(\w+)(?=:)')
def names(s):
    spans={m.start(1) for m in key.finditer(s)}
    return re.sub(r'(?<![.\w#])('+'|'.join(hot)+r')\b',lambda m:m[0] if m.start() in spans else 'q_'+m[0],s)
draw=sub(draw)
used=[h for h in hot if 'q_'+h in draw]
t=t[:i]+head+'\n'+''.join('    let q_%s = %s\n'%(h,h) for h in used)+draw+t[e:]
open(sys.argv[2],'w').write(t); print(len(used),'locals')
