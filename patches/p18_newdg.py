# a newly opened dungeon becomes the one the door leads to
import sys
p=sys.argv[1]; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
rep('  state dgPick = "" persist\n','''  state dgPick = "" persist
  // the dungeons each class has seen open, so a new one can be told apart
  state dgSeen = {} persist
''')
rep('  // the trip\'s dungeon, named when it began; else the next in turn\n','''  let openIds = classDg.filter(d => level >= d.lv).map(d => d.id)
  let newDg = classDg.filter(d => level >= d.lv && indexOf(get(dgSeen, cls, openIds), d.id) < 0)
  // the trip's dungeon, named when it began; else the next in turn
''')
rep('  on cls { mp = min(mp, maxMp) }\n','''  on cls { mp = min(mp, maxMp) }
  // a dungeon opens: the door leads there next, until the map says otherwise.
  // What a save or a class already had open when first seen isn't new.
  when nowS > 0 && get(dgSeen, cls, null) == null { dgSeen = set(dgSeen, cls, openIds) }
  when nowS > 0 && len(newDg) > 0 {
    let opened = newDg[len(newDg) - 1]
    dgPick = opened.id
    say = {at: T + 2, text: str.dgOpened(opened.name), color: #ffe070}
    dgSeen = set(dgSeen, cls, openIds)
  }
''')
rep('      mapHint: "Pick where the door leads, or let him take turns."\n','''      mapHint: "Pick where the door leads, or let him take turns."
      dgOpened: d => "New: ${d}!"
''')
i=t.index('      n80d: "'); j=t.index('\n',i)+1
t=t[:j]+'      n80e: "When a new dungeon opens, the door leads there next. The map in the Quest tab still has the last word."\n'+t[j:]
rep('str.n80c, str.n80d]','str.n80c, str.n80d, str.n80e]')
open(p,'w').write(t)
