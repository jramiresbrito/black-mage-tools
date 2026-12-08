import sys,time,os
_o=os.path.join('.','last.log')
src=open('rules.py').read().split("NOWS=int(time.time())")[0]
src=src.replace("size(6,6);","").replace("'fletch','worldTouch','cls']","'cls','dgPick','dgSeen']")
assert "'dgSeen'" in src and 'size(6,6)' not in src
exec(src)
send('fakeNow',int(time.time()))
xp=lambda l:15*(l-1)**2
send('adv',dict(on=False,leaveAt=-100,at=-100,endAt=-100,hp=3,maxHp=3,gil=0,kills=0,fainted=False,hurtAt=-100,bHp=0,bMax=0,opened=-100,next=0,bHitAt=-100,bDeadAt=-100))
persist(cls='mage',owned=['black','default'],xp=xp(12)); send('dgPick','tower'); time.sleep(1); send('dgSeen',{}); d=get()
ok('an existing save: what is open is taken as seen, the pick stays',d['dgPick']=='tower' and d['dgSeen'].get('mage')==['ruins','caves','keep','shrine','tower'],d)
send('xp',xp(15)); d=get(); ok('LV 15 opens the Void Rift: switched to it',d['dgPick']=='rift',d)
send('dgPick','ruins'); d=get(); send('xp',xp(16)); d=get(); ok('picked by hand: stays, also after a level with nothing new',d['dgPick']=='ruins',d)
send('dgPick',''); d=get(); ok('take turns by hand: stays',d['dgPick']=='',d)
send('xp',xp(18)); d=get(); ok('the next unlock switches again',d['dgPick']=='throne',d)
send('xp',xp(21)); d=get(); send('owned',['black','default','sage']); d=get(); ok('becoming the Sage opens the Eclipse: switched',d['dgPick']=='eclipse',d)
send('dgPick',''); send('cls','archer'); d=get(); ok('changing class switches nothing',d['dgPick']=='' and 'archer' in d['dgSeen'],d)
send('cls','mage'); d=get(); ok('and back: nothing',d['dgPick']=='',d)
send('xp',0); time.sleep(.5); send('dgSeen',{'mage':['ruins','caves']}); d=get(); send('xp',xp(10)); d=get(); ok('two open at once: the harder one',d['dgPick']=='shrine',d)
print('DGDONE fails',fails)
