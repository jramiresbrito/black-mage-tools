# druid trips: fight everything on the way, or dodge it; by stage
import random
D=dict(ruins=(1,'golem',1),caves=(1.15,'turtle',2.5),keep=(1.3,'hippo',2.5),shrine=(1.4,'turtle',2.5),tower=(1.8,'lion',2.5),rift=(2.1,'eagle',3),throne=(2.4,'wolf',2.5),nameless=(5.2,'x',2.1))
P=dict(base=20,lv=2,nv=18,drain=.8,drum=.55,tg=1,to=3)
def trip(dg,lv,nv,g,fight,miss=.3,P=P):
    hpk,b,k=D[dg]; eld=dg=='nameless'; mx=lambda n:P['base']+P['lv']*lv+P['nv']*n+20*('heartwood' in g)+20*eld
    dm=lambda n:1+.35*n+.04*lv+('totem' in g)+eld
    dr=P['drum'] if 'drum' in g else P['drain']; s=mx(nv); hearts=3+lv//3+('antlers' in g); n=nv; kills=0
    if fight:
        s-=6; t=0; f=0; nx=2
        while t<35 and s>0:
            t+=1; s-=dr
            if f<=0:
                nx-=1
                if nx<=0: f=random.choice([1,1,1,3]); cl=3
            else:
                cl-=1
                if cl<=0:
                    if t%2==0: f-=dm(n)
                    if random.random()<.5: s-=P['tg']; f-=1
                if f<=0: kills+=1; nx=random.uniform(1.5,3.5)
        s=max(s,0)
    else:
        for _ in range(random.randint(2,4)):
            if random.random()<.22: hearts-=random.choice([1,1,1,2]); n=max(0,n-1); s=min(s,mx(n))
    c=6 if b=='golem' else 10
    if s<c+1 or hearts<=0: return False,kills,0
    s-=c*(2 if eld else 1); hp=int((8+lv)*hpk); t=0; bn=4; nx=4; f=0; fd=0
    while hp>0 and s>0 and hearts>0:
        t+=1; s-=dr*(2 if eld else 1)
        if t>=3 and t%2==0 and not(dg=='tower' and t%5<2.2): hp-=dm(n)*k
        if eld and t%7==0: s-=10
        if f<=0:
            nx-=1
            if nx<=0: f=random.choice([1,1,1,3]); fd=3
        else:
            fd-=1
            if fd<=0:
                s-=P['tg'] if b=='golem' else P['to']; f-=1; fd=1.5
                if f<=0: nx=random.uniform(4,7); kills+=1
        bn-=1
        if bn<=0:
            bn=4.5
            if random.random()<miss: hearts-=1; n=max(0,n-1); s=min(s,mx(n))
    return hp<=0,kills,t
def w(*a,**k):
    r=[trip(*a,**k) for _ in range(1000)]; return f'{sum(x[0] for x in r)/10:3.0f}%'
def table(P):
    print(P); print('             bare N0     bare N2     gear N0     gear N2     gear N4     gear N5 +6LV   (fight|dodge)')
    A=['totem']; B=A+['antlers']; C=B+['drum']; E=C+['heartwood']
    for d,lv,g in [('ruins',1,A),('ruins',3,A),('caves',3,A),('keep',6,B),('shrine',9,B),('tower',12,C),('rift',15,C),('throne',18,E),('nameless',22,E)]:
        c=[(lv,0,[]),(lv,2,[]),(lv,0,g),(lv,2,g),(lv,4,g),(lv+6,5,g)]
        print(f'{d:9}L{lv:<2}','   '.join(w(d,a,b,e,True,P=P)+'|'+w(d,a,b,e,False,P=P) for a,b,e in c))
if __name__=='__main__':
    for q in (dict(),dict(base=22,lv=2,nv=14,drain=1.0,drum=.7),dict(base=18,lv=1.5,nv=14,drain=1.2,drum=.85)): table(P|q)
    r=[trip('ruins',1,0,[],True)[1] for _ in range(1000)]; print('kills on a first trip',sum(r)/1000)
