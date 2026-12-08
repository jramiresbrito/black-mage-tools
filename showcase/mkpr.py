import re
U='https://raw.githubusercontent.com/jramiresbrito/omarchy-widgets/black-mage-9.0-shots/'
s=open('pr90.md').read()
P=lambda n,w,a:f'<img src="{U}{n}" width="{w}" alt="{a}">'
cmp='| 8.3 | 9.0 |\n|---|---|\n'+'\n'.join('| %s | %s |'%(P(n+'-old.png',380,a+' in 8.3'),P(n+'.png',380,a+' in 9.0')) for n,a in(('storm','The Storm Bomb'),('wyrm','The Void Wyrm'),('chaos','Chaos and the Archer'),('home','The mage at home'),('druid','The Druid at home')))
s=s.replace('COMPARE',cmp).replace('IMG(outfits.png|900|','IMG(walk.gif|330|The four classes walking)\n\nIMG(outfits.png|900|')
s=s.replace("| The Knight's shop | His gear | Weak spots on the map |\n|---|---|---|","| The Knight's shop | His gear | The map's weak spots |\n|---|---|---|")
s=s.replace('TESTING',open('pr90test.md').read().strip())
s=re.sub(r'IMG\(([^|)]+)\|(\d+)\|([^)]*)\)',lambda m:P(m[1],m[2],m[3]),s)
assert 'IMG(' not in s; open('pr90.out.md','w').write(s); print(len(s)); print(sorted(set(re.findall(r'shots/([\w.-]+)',s))))
