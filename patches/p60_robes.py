# a robe shows on the hidden classes too; each is won in its own colors
t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:150]); t=t.replace(a,b)
rep('let robePal = job == "sage" || job == "warden" || job == "elder" ? {} : robe == "dusk"','let robePal = robe == "dusk"')
for j in('sage','warden','elder'):
    i=t.index('job = "%s"\n'%j); assert t.count('job = "%s"\n'%j)==1; b=t.rindex('\n',0,i)+1; ind=t[b:i]; assert not ind.strip()
    t=t[:i]+'job = "%s"\n%srobe = "default"\n'%(j,ind)+t[i+len('job = "%s"\n'%j):]
open('w90.owl','w').write(t)
