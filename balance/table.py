# The Druid's win rates as a CSV: every dungeon, three sets of numbers, 1,000 simulated trips a cell. usage: table.py > druid.csv
# The game ships the second set. The model is balance2.py's: hand-written from the game's rules, not the game itself.
import random,csv,sys
from balance2 import trip,P
A=['totem']; B=A+['antlers']; C=B+['drum']; E=C+['heartwood']
SETS=[('first',{}),('shipped',dict(base=22,lv=2,nv=14,drain=1.0,drum=.7)),('harsher',dict(base=18,lv=1.5,nv=14,drain=1.2,drum=.85))]
o=csv.writer(sys.stdout); o.writerow(['numbers','dungeon','level','gear','Nirvana','on the way','wins out of 1000']); random.seed(1)
for n,q in SETS:
    for d,lv,g in [('ruins',1,A),('ruins',3,A),('caves',3,A),('keep',6,B),('shrine',9,B),('tower',12,C),('rift',15,C),('throne',18,E),('nameless',22,E)]:
        for l,nv,e in [(lv,0,[]),(lv,2,[]),(lv,0,g),(lv,2,g),(lv,4,g),(lv+6,5,g)]:
            for how in ('fights','dodges'): o.writerow([n,d,l,'yes' if e else 'no',nv,how,sum(trip(d,l,nv,e,how=='fights',P=P|q)[0] for _ in range(1000))])
