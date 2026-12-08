t=open('w82j.owl').read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
rep('version: "8.2"; license','version: "8.3"; license')
rep('    {v: "8.2", date: str.d7dec, items: [str.n82a, str.n82b, str.n82c, str.n82d, str.n82e]},','    {v: "8.3", date: str.d7dec, items: [str.n83a, str.n83b]},\n    {v: "8.2", date: str.d7dec, items: [str.n82a, str.n82b, str.n82c]},')
rep('      n82d: "','      n83a: "'); rep('      n82e: "','      n83b: "')
rep('  // where the seventh star lands','  // where the mage\'s star lands'); rep('// the seventh star, fallen','// the mage\'s star, fallen')
open('w83.owl','w').write(t)
