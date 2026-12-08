import re
t=open('w90.owl').read()
a="  // a swing: when, and which way (ux, uy)\n"; assert t.count(a)==1
# read the swing through one let, whole even if a reload kept an older one
t,n=re.subn(r'\bswing\.(ux|uy|at|left|all)\b',r'swg.\1',t)
b='  let kDX = foePX'; assert t.count(b)==1
i=t.index('  let isKnight = cls == "knight"\n')
t=t[:i]+'  let swg = merge({at: -100, left: false, ux: 1, uy: 0}, swing)\n'+t[i:]
print(n); open('w90.owl','w').write(t)
