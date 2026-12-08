# each class sees its own deeds and the shared ones
import sys,re
p=sys.argv[1]; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:90]); t=t.replace(a,b)
for i,w in (('trophy','mage'),('sage','mage'),('fletch','archer'),('weak','archer'),('wood','archer'),('blight','archer')):
    a='    {id: "%s", t: str.d'%i; rep(a,'    {id: "%s", who: "%s", t: str.d'%(i,w))
rep('  let deedsReady = count(deedList, dd =>','''  // the ones for his class; the Druid has none, since other classes may have earned them
  let deedShown = cls == "druid" ? [] : deedList.filter(dd => (dd.who ?? cls) == cls)
  let deedsReady = count(deedShown, dd =>''')
rep('          for dd in deedList {','          for dd in deedShown {')
i=t.index('        // the deeds: goals for the long run\n        Column {\n'); j=t.index('\n      if tab == "shop" {',i)
blk=t[i:j]; end=blk.rindex('      }\n')          # closes the Quest tab
body=blk[:end]; lines=body.split('\n')
assert lines[-2]=='        }',lines[-3:]
new=[lines[0],'        if len(deedShown) > 0 {']+['  '+l for l in lines[1:-1]]+['        }','']
t=t[:i]+'\n'.join(new)+blk[end:]+t[j:]
rep('''color: done && !isDruid ? #ffe070 : #8a90b8''','''color: done ? #ffe070 : #8a90b8''')
m=re.search(r'if done && isDruid \{\n\s*say = \{at: T, text: str\.deedOther, color: #c4ccf4\}\n\s*\} else if done',t); assert m
t=t[:m.start()]+'if done'+t[m.end():]
rep('      deedOther: "Deeds pay the mage and the Archer"\n','')
rep('version: "8.1"','version: "8.2"')
rep('    {v: "8.1", date: str.d7dec,','    {v: "8.2", date: str.d7dec, items: [str.n82a]},\n    {v: "8.1", date: str.d7dec,')
rep('      n81a: "','      n82a: "The Quest tab lists only the deeds his class can do: the Archer\'s wait for the Archer."\n      n81a: "')
open(p,'w').write(t)
