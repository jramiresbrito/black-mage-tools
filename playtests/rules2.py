import sys
src=open('rules.py').read()
pre,post=src.split("open(F,'w').write(w); time.sleep(3)",1)
exec(pre)
def between(a,b):
    i=w.index(a)+len(a); return w[i:w.index(b,i)]
tap=w.index('  Canvas {\n    // The window')
sk='          if kid == "rain" && adv.rain'+between('          if kid == "rain" && adv.rain','        } else if mode == "adventure" && isSage')
sf=between('through any guard\n','        } else if mode == "adventure" && hasShield')
bs=between('} else if bossLive && pow(tapX - bossCX, 2) + pow(y - bossCY, 2) <= pow(bossR * bSwell + 12, 2) {\n','        } else if mode == "adventure" && x >= hbX')
w=w.replace('  state probe = 0\n','  state probe = 0\n  state cast = ""\n  on cast {\n if cast == "star" {\n'+sf+'\n} else if cast == "shot" {\n'+bs+'\n} else if cast != "" {\n let kid = cast\n let cost = get(mpCost, kid, 0)\n'+sk+'\n}\n }\n',1)
helpers=post.split("base('mage'); d=get(); ok('probe works'")[0]
exec("open(F,'w').write(w); time.sleep(3)"+helpers)
foe=dict(at=990,kind='slime',side=1,x=50,y=100,hp=1,until=2000,deadAt=-100,hitAt=-100,reward=7,adv=True,slain=False,sx=1700,sy=100,tx=1700,ty=100,sat=990)
def go(c,k,bhp,dg='rift',job=None,ammo='holy',**t):
    send('cast',''); base(c); send('foe',foe); send('shot',{'at':-100,'tx':0,'ty':0,'crit':False}); persist(job=job or ('sage' if c=='mage' else 'archer'),ammo=ammo,earr={'holy':10},mp=200)
    send('adv',trip()|dict(dg=dg,bHp=bhp,bMax=200)|t); time.sleep(.6); send('cast',k); return get()
# rift is weak to holy: elven bow 3, x2.5
d=go('archer','volley',100); ok('Volley: 3x3x2.5 off the boss, slime paid, 1 arrow, weak hit',d['adv']['bHp']==77.5 and d['stats'].get('kill')==1 and d['earr']['holy']==9 and d['stats'].get('weak')==1,(d['adv'],d['stats'],d['earr']))
d=go('archer','volley',5); ok('Volley kills the boss',d['adv']['bHp']==0 and d['adv'].get('bPaid') and d['stats'].get('boss')==1 and 'rift' in d['atro'],(d['adv'],d['stats']))
d=go('archer','rain',100); ok('Verdant Rain: 3x5x2.5',d['adv']['bHp']==62.5 and d['adv']['rain'] and d['stats'].get('kill')==1,(d['adv'],d['stats']))
d=go('archer','rain',5); ok('Verdant Rain kills',d['adv'].get('bPaid') and d['stats'].get('boss')==1,d['adv'])
d=go('archer','aim',100); ok('Aim arms',d['adv'].get('aim') is True and d['adv']['bHp']==100)
d=go('archer','snare',100); ok('Snare pins',d['adv'].get('snUntil')==1005)
d=go('mage','star',100); ok('Starfall: Firaga 4x3',d['adv']['bHp']==88 and d['stats'].get('kill')==1 and 'starKill' not in d['stats'],(d['adv'],d['stats']))
d=go('mage','star',12); ok('Starfall kills, deed counted',d['adv'].get('bPaid') and d['stats'].get('starKill')==1 and d['stats'].get('boss')==1 and 'rift' in d['trophies'],(d['adv'],d['stats']))
d=go('mage','shot',100); ok('Fire hits the boss',d['adv']['bHp'] in (96,92,84),d['adv'])
d=go('mage','shot',1); ok('Fire kills',d['adv'].get('bPaid') and d['stats'].get('boss')==1 and d['adv']['bDeadAt']==1000.6,d['adv'])
d=go('archer','shot',100,aim=True); ok('Aimed weak arrow hits, Aim and arrow spent',d['adv']['bHp'] in (77.5,55) and d['adv']['aim'] is False and d['earr']['holy']==9,(d['adv'],d['earr']))
d=go('archer','shot',100,dg='tower',aim=True,bAt=1000); ok("Golem's guard: nothing lost",d['adv']['bHp']==100 and d['adv']['aim'] is True and d['earr']['holy']==10,(d['adv'],d['earr']))
print('fails',fails)
