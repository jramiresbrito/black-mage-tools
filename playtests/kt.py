import re,sys
scene,out=sys.argv[1],sys.argv[2]
s=open('w90.owl').read().replace('  size: 6x4\n','  size: 6x6\n',1)
adv='{on: true, leaveAt: 20, fx: 0, fy: 0, wd: 1, at: 22, endAt: 999999999, hp: 4.5, maxHp: 7, gil: 64, kills: 4, opened: -100, loot: 0, found: false, fainted: false, hurtAt: -100, next: 999, trip: 3, dg: "keep", key: true, bHp: 0, bMax: 0, bAt: -100, bNext: 99, bDeadAt: -100, bHitAt: -100, bReward: 0, mat: -100, sAt: -100, sRes: true}'
D={'dungeon':'{T: 100, lv: 13, advU: 0.4, advV: 0.55, mode: "adventure", adv: %s, foe: {at: 90, kind: "zombie", adv: true, side: 1, u: 0.8, v: 1, hp: 3, mhp: 5, until: 900, deadAt: -100, hitAt: -100, reward: 10, sx: 860, sy: 190, tx: 860, ty: 190, sat: 90}}'%adv,'home':'{T: 1000, hour: 13, mode: "free", rain: false}'}
if scene in D: s=s.replace('  state D = {}\n','  let D = %s\n'%D[scene])
own='["archer", "sage", "druid", "knight", "kn-iron", "kn-steel", "kn-shield1", "kn-chain", "kn-bash", "kn-whirl", "kn-panther"]'
for k,v in (('cls','"knight"'),('job','"knight"'),('robe','"default"'),('owned',own),('xp','800'),('gil','3000'),('mp','20'),('ksword','"kn-steel"'),('kdur','{sword: 70, shield: 20, armor: 90}'),('whet','1')):
    s,m=re.subn(r'(?m)^(  state %s = ).* persist$'%k,lambda x:x.group(1)+v+' persist' if scene=='rules' and k not in() else x.group(1)+v,s); assert m==1,k
s=s.replace('  state tab = "omen"\n','  state tab = "status"\n')
b='  // an Ether drunk\n'
s=s.replace(b,'  state probe = 0\n  on probe { run("printf %s ${sh(toJson({cls: cls, gil: gil, mp: floor(mp), max: maxMp, hp: advMaxHp, kdur: kdur, whet: whet, cost: kCost, kSh: kSh, foeDmg: foeDmg, kDmg: kDmg, purse: purse.gil, kp: kpurse.gil, kf: kFrom, work: workAt > 0, mode: mode}))} > rules.out.t && mv rules.out.t rules.out") }\n'+b,1)
open(out,'w').write(s)
