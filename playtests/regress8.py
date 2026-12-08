exec(open('hudtest.py').read().split("walk=lambda")[0])
from PIL import ImageChops
import pickle,sys
B={'T':1000.0,'hour':13}
which=sys.argv[1]; shutil.copy({'a':'widget-832.owl','b':'widget-7.1.owl','c':'widget-8.0.owl'}[which],'widget.owl')
os.makedirs('rg',exist_ok=True)
def calm():
    for k,v in dict(foe=dict(at=-100,kind='slime',side=1,x=0,y=0,hp=0,until=-100,deadAt=-100,hitAt=-100,reward=0),room=dict(id='',at=-100,until=-100),go=dict(at=-100,fx=0,fy=0,tx=0,ty=0,hold=0),rebirthAt=-100,transAt=-100,lvlUpAt=-100,castAt=-100,petAt=-100,say=dict(at=-100,text='',color='#ffffff')).items(): send(k,v)
F2=lambda n:f'rg/{which}_{n}.png'
def r(n,D):
    a,b=render('rg',D); shutil.copy(a,F2(n)); shutil.copy(b,F2(n+'_screen'))
H=B|{'mode':'free','cat':'rug'}
render('rg',B); size(6,6) if which=='a' else None
persist(seenNews='8.0')
mage_sage(); persist(phoenix=1,lives={},stats={}); calm(); send('tab','shop')
r('mage-home',H); r('mage-throne',B|{'lv':24,'mode':'adventure','adv':adv('throne',20,60,shield=True,shUp=900)}); r('mage-eclipse',B|{'lv':24,'mode':'adventure','adv':adv('eclipse',40,60)})
archer(AR_ALL+['warden'],BOSSES,9000,80,6,{'fire':2},{'bolt':20},[3000,1500,60],job='warden',ammo='bolt'); calm()
r('arch-home',H); r('arch-tower',B|{'lv':24,'mode':'adventure','adv':adv('tower',44,60)}); r('arch-blight',B|{'lv':24,'mode':'adventure','adv':adv('blight',44,60,aim=True)})
print(which,'done')
