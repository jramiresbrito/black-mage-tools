# 9.0.2: frames that cost less. The launcher replays what a Canvas drew before instead of drawing it again, but only
# - in a Canvas that reads `time` itself: the drawing reads the clock, not T, a let;
# - where nothing that's read changes: poses are lets outside the Canvas, which change only when their answer does;
# - apart from what changes beside it: what's costly goes in a group of its own, `still`, which reads the clock (times 0)
#   so that the launcher takes it for a moving thing, and keeps what's in it on its own.
import re
t=open('w901.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:140]); t=t.replace(a,b)
L=t.split('\n')
a=next(i for i,l in enumerate(L) if l=='    let pulse = 0.5 + 0.5 * sin(Tq * (soon ? 3.4 : 1.3))' and i>7441)
b=next(i for i in range(a,len(L)) if L[i]=='  screen {')
# 1. his pose, out of the Canvas
UP='step fc dstep backfire sitting kS kAll kSide kBack kPush kLean kSpin poseKey body flip shut singed hop pop jitter bodyY headY hdPx chQ chSide atkP atkPull chUp chB cpF chHd chDy hdArt kSideW kUpW hdTurned'.split()
up=[]
for i in range(a,a+80):
    m=re.match(r'    let (\w+) = ',L[i])
    if m and m[1] in UP: up.append(L[i][2:]); L[i]=None
assert len(up)==len(UP),set(UP)-{re.match(r'  let (\w+)',l)[1] for l in up}
for i in range(a,b):
    if L[i] is not None and re.match(r' +let (bsh|hdShX|hdShY) = ',L[i]): L[i]=None
up+=['  let bsh = T >= bashAt && T - bashAt < 0.45 ? sin((T - bashAt) / 0.45 * 3.1416) : 0','  let hdShX = ((hdTurned ? 2.4 : 0.8) + bsh * 15) * mpx','  let hdShY = (sitting ? 21 : 18.5) * mpx']
# 2. the clock, read by the drawing itself
for i in range(a,b):
    if L[i] is not None and not L[i].strip().startswith('//'): L[i]=re.sub(r'(?<![\w.])T(?![\w:])','(D.T ?? time)',re.sub(r'(?<![\w.])Tq(?![\w:])','(floor(T * 12) / 12)',L[i]))
# 3. groups of their own
def block(i):
    ind=re.match(r' *',L[i])[0]; j=i+1
    while L[j] is None or not (L[j].startswith(ind+'}') ): j+=1
    assert L[j]==ind+'}',L[j]; return j
def group(i):
    ind=re.match(r' *',L[i])[0]
    if L[i].rstrip().endswith('{'): j=block(i); L[j]+='\n'+ind+'}'
    else: L[i]+='\n'+ind+'}'
    L[i]=ind+'translate(0 * time, 0) {\n'+L[i]
n=0
for i in range(a,b):
    l=L[i]
    if l is None or '\n' in l: continue
    s=l.strip()
    if re.match(r'sprite\((hdArt|chHd|get\(chSet, chB\)),',s) or re.match(r'if kSh > 0 && .* \{ sprite\(kSh',s) or s.startswith('rotate(-14, 4.5 * mpx, bodyY') or s.startswith('sprite(av.side == true ? chestOpen'): group(i); n+=1
print('art groups',n)
L=[l for l in L if l is not None]; t='\n'.join(L); L=t.split('\n')
def loop(head,k=1):
    hits=[i for i,l in enumerate(L) if l.strip()==head]; assert len(hits)==k,(head,len(hits))
    for i in hits: group(i)
loop('for i in range((ceil(W / tsz) + 2) * ceil(floorH / tsz)) {'); loop('for i in range(ceil(W / 150) + 2) {'); loop('for k in range(2) {') if 0 else None
i=next(i for i,l in enumerate(L) if l.strip()=='let spk = spikes[k]')-1; group(i)
loop('for i in range(heartsFit ? av.maxHp : 0) {'); loop('for i in range(ceil(W / 40) + 2) {')
t='\n'.join(L)
# 4. the dungeon scrolls under him, worked out a tile at a time
rep('      let c0 = floor(camX / tsz)\n','      let c0 = camC\n'); rep('let k = floor(camX / 150) + i','let k = camP + i'); rep('let k = floor(camX / 40) + i','let k = camV + i')
rep('''          rect(camX, by0 + 7, W, 1, fill: alpha(#000000, 0.45))
          rect(camX, by0, W, 1, fill: alpha(#ffffff, 0.12))
          for i in range(floor(W / 20) + 2) {
            rect(floor(camX / 20) * 20 + i * 20 - (r % 2) * 10, by0, 1, 7, fill: alpha(#000000, 0.45))
          }
        }
''','''          rect(camX, by0 + 7, W, 1, fill: alpha(#000000, 0.45))
          rect(camX, by0, W, 1, fill: alpha(#ffffff, 0.12))
        }
        translate(0 * time, 0) {
          for r in range(floor((topW - 4) / 8)) {
            for i in range(floor(W / 20) + 2) {
              rect(camB * 20 + i * 20 - (r % 2) * 10, 4 + r * 8, 1, 7, fill: alpha(#000000, 0.45))
            }
          }
        }
''')
new='''  // ---- what the drawing shows, worked out here rather than in the Canvas ---
  // A let out here changes only when its answer does, so what it draws is
  // replayed until then: his pose, and the dungeon's tiles as it scrolls.
  let camC = floor(camX / 32)
  let camB = floor(camX / 20)
  let camV = floor(camX / 40)
  let camP = floor(camX / 150)
'''+'\n'.join(up)+'\n'
k=t.index('\n  // ---- what the drawing shows') if '\n  // ---- what the drawing shows' in t else t.index('\n  Box {\n  Canvas {\n')
# above the comment that comes before the Box
while t[:k].split('\n')[-1].strip().startswith('//'): k=t.rindex('\n',0,k)
t=t[:k]+'\n'+new.rstrip('\n')+t[k:]
open('w902.owl','w').write(t)
# 5. cheaper frames, more of them: full speed where he's played, few where he idles on battery saver
t=open('w902.owl').read()
rep('  // idle at 20 fps, 30 on adventures, 10 in battery saver: the HD sprites make every frame heavy\n  fps: modes.saver ? 10 : mode == "adventure" || advPhase != "" ? 30 : 20\n','  // 60 fps on adventures and 30 at home; in battery saver 30 and 10\n  fps: mode == "adventure" || advPhase != "" ? (modes.saver ? 30 : 60) : modes.saver ? 10 : 30\n')
open('w902.owl','w').write(t)
