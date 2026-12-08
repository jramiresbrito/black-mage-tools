# pictures: the same scenes before and after must match; rules: each moved rule, run live
exec(open('hudtest.py').read().split("walk=lambda")[0])
from PIL import ImageChops
P=os.path.expanduser('~/.config/omalauncher/widgets/.preview/black-mage-dev.owl')
B={'T':1000.0,'hour':13}; N=int(time.time())
def setup(which):
    shutil.copy(which,'widget.owl')
def scenes():
    out={}
    def r(n,D):
        a,b=render('rg',D); out[n]=Image.open(a).convert('RGB').copy()
        return Image.open(b).convert('RGB').copy()
    mage_sage(); persist(phoenix=1,lives={'archer':{'xp':2000,'job':'ranger','robe':'default'}},stats={})
    send('tab','status')
    out['mage-status']=r('mage-home',B)
    out['x']=r('mage-boss',B|{'lv':24,'mode':'adventure','adv':adv('throne',20,60,shield=True,shUp=900)})
    r('eclipse',B|{'lv':24,'mode':'adventure','adv':adv('eclipse',40,60)})
    archer(AR_ALL+['warden'],BOSSES,9000,80,6,{'fire':2},{'bolt':20},[3000,1500,60],job='warden',ammo='bolt')
    send('tab','status'); out['arch-status']=r('arch-home',B)
    r('arch-boss',B|{'lv':24,'mode':'adventure','adv':adv('tower',44,60)})
    r('blight',B|{'lv':24,'mode':'adventure','adv':adv('blight',44,60,aim=True)})
    r('arch-dead',B|{'lv':24,'mode':'adventure','adv':adv('rift',0,60,bDeadAt=999.7,bHitAt=999.7,bReward=99,opened=-100)})
    send('tab','quest'); out['arch-quest']=r('q',B)
    send('tab','shop'); out['arch-shop']=r('q',B)
    del out['x']; return out
render('warm',B); size(6,6)
S={}
for k,f in (('old','widget-pre-refactor.owl'),('old2','widget-pre-refactor.owl'),('new','widget-refactor.owl')):
    setup(f); S[k]=scenes()
def nd(a,b):
    if a.size==(1394,1450): a,b=(i.crop((0,0,1394,1238)) for i in (a,b))
    return sum(1 for p in ImageChops.difference(a,b).convert('L').getdata() if p>6)
for n in S['old']: print(f"{n:12} noise(old/old)={nd(S['old'][n],S['old2'][n]):7} old/new={nd(S['old'][n],S['new'][n]):7}",flush=True)
