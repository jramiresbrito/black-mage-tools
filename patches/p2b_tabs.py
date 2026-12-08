import sys
p=sys.argv[1]; s=open(p).read()
old='''          Box {
            weight: 1
            padding: 6
            radius: 4
            background: tab == t.id ? alpha(#000020, 0.4) : alpha(#000020, 0)
            onTap: tab = t.id
            Text { text: tab == t.id ? str.mark(t.name) : t.name; font: pixfont; fontSize: 13; color: tab == t.id ? #ffe070 : #f8f8ff; align: center }'''
new='''          Box {
            weight: 1
            padding: 3
            radius: 4
            background: tab == t.id ? alpha(#000020, 0.4) : alpha(#000020, 0)
            onTap: tab = t.id
            Text { text: tab == t.id ? str.mark(t.name) : t.name; font: pixfont; fontSize: 12; color: tab == t.id ? #ffe070 : #f8f8ff; align: center; maxLines: 1 }'''
assert s.count(old)==1; s=s.replace(old,new)
old2='''        gap: 6
        padding: 8
        background: winFill
        border: 2
        borderColor: #f4f4fc
        radius: 6
        for t in ['''
assert s.count(old2)==1; s=s.replace(old2, old2.replace("gap: 6\n        padding: 8","gap: 2\n        padding: 6"))
open(p,'w').write(s); print("ok")
