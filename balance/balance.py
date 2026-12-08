# whole druid trips, simulated: corridor then boss, by level and Nirvana, with the gear of that stage
import random, sys
NH=5.2
DG=[('ruins',1,1,'golem',0),('caves',1.15,1,'turtle',1),('keep',1.3,6,'hippo',1),('shrine',1.4,9,'turtle',1),('tower',1.8,12,'lion',1),('rift',2.1,15,'eagle',1),('throne',2.4,18,'wolf',1),('nameless',NH,22,'lion',1)]
def rules(new,lv,nv,g):
    if new: sp=45+lv+nv*15+(20 if 'heartwood' in g else 0); dm=1+nv*.35+lv*.04+('totem' in g)
    else:   sp=30+nv*20+(20 if 'heartwood' in g else 0); dm=1+nv*.5+('totem' in g)
    return sp,dm,(.28 if 'drum' in g else .4)
def trip(new,d,lv,nv,g,miss,weak=True,corr=45):
    n,hpk,_,b,w=d; sp,dm,dr=rules(new,lv,nv,g); elder=n=='nameless'
    if elder: sp+=20; dm+=1
    s=sp; hearts=3+lv//3+('antlers' in g); golem=True
    cost=lambda b:6 if b=='golem' else 10
    touch=lambda b:((1 if b=='golem' else 3) if new else (2 if b=='golem' else 4))
    s-=6; t=0; fhp=0; nxt=1.5; kills=0
    while t<corr and s>0:                       # corridor: the golem meets each monster
        t+=1; s-=dr
        if fhp<=0:
            nxt-=1
            if nxt<=0: fhp=random.choice([1,1,1,3]); close=2
        else:
            close-=1
            if close<=0:
                if t%2==0: fhp-=dm
                if random.random()<.5:
                    s-=touch('golem')
                    if new: fhp-=1
            if fhp<=0: kills+=1; nxt=random.uniform(1.5,3.5)
    b=b if weak else 'golem'; s-=cost(b); bhp=int((8+lv)*hpk); t=0; fhp=0; nxt=4; bn=4; nv0=nv; fdist=0
    while bhp>0 and s>0 and hearts>0 and t<240:
        t+=1; s-=dr*(2 if elder else 1); dm=rules(new,lv,nv,g)[1]+(1 if elder else 0)
        k=2.5 if weak and w else 1
        if elder: k=1.3                          # it turns every 6 s: half weak, half resisted
        every=1 if b=='eagle' else 2
        if t>=3 and t%every==0 and not(n=='tower' and (t%5)<2.2): bhp-=dm*k*(.6 if new and b=='eagle' else 1)*(1.6 if elder else 1)
        if elder and t%7==0: s-=10
        if fhp<=0:
            nxt-=1
            if nxt<=0: fhp=random.choice([1,1,1,3]); fdist=3
        else:
            fdist-=1
            if fdist<=0:
                s-=touch(b); fdist=1.5
                if new:
                    fhp-=1
                    if fhp<=0: nxt=random.uniform(4,7); kills+=1
        bn-=1
        if bn<=0:
            bn=4.5
            if random.random()<miss: hearts-=1; nv=max(0,nv-1); s=min(s,rules(new,lv,nv,g)[0]+(20 if elder else 0))
    return bhp<=0,t,s/sp,nv0-nv,kills
def row(new,d,lv,nv,g,miss=.3,weak=True,N=1500):
    r=[trip(new,d,lv,nv,g,miss,weak) for _ in range(N)]; win=[x for x in r if x[0]]
    return f"{100*len(win)//N:3d}% {sum(x[1] for x in win)/max(1,len(win)):4.0f}s"
G=lambda lv:['totem']*(lv>=6)+['antlers']*(lv>=6)+['drum']*(lv>=12)+['heartwood']*(lv>=18)
for new in (0,1):
    print('\nNEW' if new else '\nOLD',' win rate and boss time   [N1 bare | N2 bare | N2 gear | N5 gear | N0 gear | N5 gear, +10 levels | golem only N3 gear]')
    for d in DG:
        lv=d[2]; g=G(lv)
        print(f'{d[0]:9}L{lv:<2}',' | '.join([row(new,d,lv,1,[]),row(new,d,lv,2,[]),row(new,d,lv,2,g),row(new,d,lv,5,g),row(new,d,lv,0,g),row(new,d,lv+10,5,g),row(new,d,lv,3,g,weak=False)]))
print('\nNEW, clumsy (hit by 6 in 10 throws) [N0 bare|N2 gear|N5 gear], and Spirit left at N2 gear, N5 gear')
for d in DG:
    lv=d[2]; g=G(lv); f=lambda nv:sum(x[2] for x in [trip(1,d,lv,nv,g,.3) for _ in range(800)] if x[0])/800
    print(f'{d[0]:9}',row(1,d,lv,0,[],.6),'|',row(1,d,lv,2,g,.6),'|',row(1,d,lv,5,g,.6),f'   left {f(2):.0%} {f(5):.0%}')
