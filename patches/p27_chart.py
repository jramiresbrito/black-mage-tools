import sys
p=sys.argv[1]; t=open(p).read()
i=t.index('          // the twelve signs in a ring'); j=t.index('          for ci in range(4) {\n            let known',i)
c=t[i:j]; a='          Canvas {\n            height: 330\n'; assert c.count(a)==1
c=c.replace(a,'          Box {\n          align: center\n          fill: true\n          Canvas {\n            width: zw\n            height: 330\n').replace('width / 2','zw / 2').replace('hash(k, 670) * width','hash(k, 670) * zw')
c=c.replace('          Box {\n          align: center\n          fill: true\n','').replace('          // the twelve','          let zw = clamp((screenWidth ?? 411) - 100, 220, 340)\n          // the twelve')
t=t[:i]+c+t[j:]
open(p,'w').write(t)
