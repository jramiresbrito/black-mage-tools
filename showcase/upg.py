# an 8.3 save, updated to 9.0: is it all there, does the Knight's way in work, does switching back lose anything?
import cap; from cap import *
def size(src): return open(src).read().replace('  size: 6x4\n','  size: 6x6\n',1)
def put(src): open('t3.owl','w').write(size(src)); shutil.move('t3.owl',F); time.sleep(15); print(src,subprocess.run(['owl-check',F],capture_output=True,text=True).stdout.splitlines()[:2],flush=True)
def look(n):
    for tab in('status',): S('tab','x'); S('tab',tab); time.sleep(1); subprocess.run(['owl-check',F],capture_output=True,timeout=90); im=Image.open(f'{W}/.preview/{N}.owl.screen.png').convert('RGB'); im.resize((480,1040)).save(f'shots/u-{n}.png')
try:
    put('w83.owl'); r=S
    for k,v in dict(cls='druid',job='elder',robe='dusk',xp=8645,gil=777,mp=40,herbs=3,ethers=2,owned=['black','default','archer','druid','sage','warden','elder','dusk','moogle','eaglet','cape','staff','fira'],dtro=['ruins','caves','keep','shrine','tower','rift','throne','nameless'],lives=dict(mage=dict(xp=9000,job='sage',robe='crimson'),archer=dict(xp=8000,job='warden',robe='snow')),purse=dict(gil=4321,ethers=1,herbs=9,phoenix=1),sageStars=['a','b','c'],nirvana=3).items(): S(k,v)
    look('1-83'); put('w90.owl'); look('2-90')
    S('owned',['black','default','archer','druid','sage','warden','elder','dusk','moogle','eaglet','cape','staff','fira','knight','kn-iron']); S('become','knight'); time.sleep(2); look('3-knight')
    last.pop('become'); S('become','mage'); time.sleep(2); look('4-mage')
    last.pop('become'); S('become','knight'); time.sleep(2); look('5-knight'); last.pop('become'); S('become','druid'); time.sleep(2); look('6-druid')
except Exception: import traceback; traceback.print_exc()
finally: subprocess.run(['bash','clean.sh']); subprocess.run(['rm','-f',f'{W}/.removed/{N}.owl']); print('CLEANED',flush=True)
