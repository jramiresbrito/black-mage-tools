# no replaying: the drawing reads T again, a value, so the launcher doesn't keep what it drew. Frames are cheap now, and
# keeping costs a burst about once a second, which is what trips the launcher's 4 ms. usage: p73_flat.py in.owl out.owl
import re,sys
t=open(sys.argv[1]).read(); i=t.index('\n  Box {\n  Canvas {'); e=t.index('\n  screen {',i); d=t[i:e]
d=d.replace('(D.T ?? time)','T').replace('(floor(T * 12) / 12)','Tq')
# and without the groups that only kept things apart
n=d.count('translate(0 * time, 0) {')
def strip(d):
    while True:
        m=re.search(r'\n *translate\(0 \* time, 0\) \{\n',d)
        if not m: return d
        k=m.end(); dep=1; instr=False
        while dep:
            c=d[k]
            if instr:
                if c=='\\': k+=1
                elif c=='"': instr=False
            elif c=='"': instr=True
            elif d[k:k+2]=='//': k=d.index('\n',k)
            elif c=='{': dep+=1
            elif c=='}': dep-=1
            k+=1
        a=d.rindex('\n',0,k-1); assert d[a:k].strip()=='}',d[a:k]
        d=d[:m.start()]+'\n'+d[m.end():a]+d[k:]
d=strip(d); left=re.findall(r'.*\btime\b.*',re.sub(r'//.*','',d)); print(n,'groups;','time left:',left)
t=t[:i]+d+t[e:]
a='''  // A let out here changes only when its answer does, so what it draws is
  // replayed until then: his pose, and the dungeon's tiles as it scrolls.
'''; assert t.count(a)==1
t=t.replace(a,'''  // His pose, and the dungeon's tiles as it scrolls. The Canvas reads T, not
  // `time`, so the launcher draws every frame anew: cheap enough, and steadier
  // than keeping what it drew, which it learns again about once a second.
'''); open(sys.argv[2],'w').write(t)
