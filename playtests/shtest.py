exec(open('hudtest.py').read().split("walk=lambda")[0])
B={'T':1000.0,'lv':14,'hour':13,'mode':'adventure'}
w=lambda **k: adv('keep',0,0,hp=7,maxHp=9,mx0=700,mtx=700,**k)
render('warm',B|{'adv':w()})
mage_sage(); persist(job='red',owned=MAGE_OWNED+['red','shield','cure'],robe='night',phoenix=1)
for sz in [(6,6),(4,2)]:
    size(*sz); t='%dx%d'%sz
    render('sh_up_'+t,B|{'adv':w(shield=True,shUp=990)})
    render('sh_off_'+t,B|{'adv':w()})
    render('sh_break_'+t,B|{'adv':w(shAt=999.8),'say':{'at':999.8,'text':'Blocked!','color':'#8ae0ff'}})
persist(job='sage'); size(4,2); render('sh_sage_4x2',B|{'adv':w(shield=True,shUp=990)})
size(6,6); render('sh_shop',{'T':1000.0,'hour':13},{'tab':'shop'})
ims=[Image.open(f'shots/sh_{n}.png').convert('RGB') for n in ['up_6x6','off_6x6','break_6x6','up_4x2','sage_4x2']]
c=Image.new('RGB',(1500,820),(255,0,255))
for i,m in enumerate(ims): c.paste(m.resize((496,round(496*m.height/m.width))),((i%3)*500,(i//3)*540))
c.save('out/sh.png')
