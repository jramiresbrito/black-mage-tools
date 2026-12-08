# calendar events no longer keep him from anything: the countdown is only what he does when left alone
import sys
p=sys.argv[1]; t=open(p).read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]); t=t.replace(a,b)
rep('(D.room != null || T >= room.at && T < room.until) && !(firstMin || live || soon) && advPhase == ""','(D.room != null || T >= room.at && T < room.until) && advPhase == ""')
i=t.index('  let mode = D.mode ?? ('); j=t.index('\n',i)+1
t=t[:j]+'''  // free to be sent off: an event's countdown or cheer waits for him
  let canGo = mode == "free" || mode == "go" || mode == "vigil" || mode == "live" || mode == "fire" || mode == "victory"
'''+t[j:]
i=t.index('      // the crystal calls him home for an event; a chest left shut, he goes anyway\n'); j=t.index('      if (adv.bDeadAt ?? -100) > -50',i)
assert t[i:j].count('\n')==5; t=t[:i]+t[j:]
k=t.index('  let canGo = '); k=t.index('\n',k)
head,t2=t[:k],t[k:]
a='mode == "free" || mode == "go" || mode == "dance"'; assert t2.count(a)==3,t2.count(a); t2=t2.replace(a,'canGo || mode == "dance"')
b='(mode == "free" || mode == "go")'; print('gates',t2.count(b)); t2=t2.replace(b,'canGo')
t=head+t2
open(p,'w').write(t)
