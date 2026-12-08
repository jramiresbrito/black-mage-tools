# Hi-Ether and Great Ether: twice and three times an Ether's MP, for as much more Gil and herbs
import sys
p=sys.argv[1]; t=open(p).read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:110]); t=t.replace(a,b)
def vial(ind,x,y,u,k,on='true'):
    c=lambda col: col if on=='true' else f'{on} ? {col} : #4a5a6a'
    L=[f'let vlW = [1.5, 2.6, 3.9][{k}] * {u}', f'let vlH = [3.6, 3.9, 4.9][{k}] * {u}',
       f'rect({x} - 0.5 * {u}, {y} - vlH - 1.1 * {u}, {u}, 1.5 * {u}, fill: {c("#9ad0ff")})',
       f'rect({x} - 0.8 * {u}, {y} - vlH - 1.7 * {u}, 1.6 * {u}, 0.8 * {u}, fill: #8a5a2a)',
       f'rect({x} - vlW / 2, {y} - vlH, vlW, vlH, radius: [0.7, 1.1, 1.8][{k}] * {u}, fill: {c("#2a7cff")})',
       f'rect({x} - vlW / 2 + 0.35 * {u}, {y} - vlH + 0.8 * {u}, 0.5 * {u}, vlH * 0.45, fill: alpha(#ffffff, 0.75))']
    return ''.join(' '*ind+l+'\n' for l in L)
# words
rep('      itemEther: "Ether: +12 MP"\n','      itemEther: "Ether: +12 MP"\n      itemEther2: "Hi-Ether: +24 MP"\n      itemEther3: "Great Ether: +36 MP"\n')
rep('      plus12: "+12 MP"\n','      plusMp: n => "+${n} MP"\n')
rep('      etherCount: n => "${n}/3"\n','      etherCount: n => "${n}/3"\n      etherCounts: (a, b, c) => "${a} · ${b} · ${c}"\n')
rep('      drinkEther: "drink an Ether"\n','      drinkEthers: ["drink an Ether", "drink a Hi-Ether", "drink a Great Ether"]\n')
rep("Each brew in the cellar's cauldron turns an herb into an Ether, kept","The cellar's cauldron turns one herb into an Ether (12 MP), two into a Hi-Ether (24) or three into a Great Ether (36), kept")
rep('Tap the cauldron to brew an Ether,','Tap the cauldron to pick a brew,')
rep('      n82a: "','      n82b: "Two stronger potions, for the mage and the Archer: the Hi-Ether (24 MP) and the Great Ether (36 MP), from the shop or the cauldron for twice and three times an Ether\'s Gil or herbs. Every Ether is blue now: the fatter the vial, the more MP."\n      n82a: "')
rep('items: [str.n82a]}','items: [str.n82a, str.n82b]}')
# state
rep('  state ethers = 1 persist\n','''  state ethers = 1 persist
  // Hi-Ethers and Great Ethers, the mage's and the Archer's
  state ethers2 = 0 persist
  state ethers3 = 0 persist
  // which Ether to drink or to brew (0 to 2; -1 none), and when the cauldron last asked
  state drink = -1
  state brewPick = -1
  state brewAskAt = -100
''')
rep('  let mpNow = min(mp, maxMp)\n','''  let mpNow = min(mp, maxMp)
  // his Ethers by size; the Druid has only the plain one, as his Spirit comes from meditating
  let vials = isDruid ? [ethers, 0, 0] : [ethers, ethers2, ethers3]
  let hasVial = any(vials, n => n > 0)
  let etherMsgs = range(3).map(k => str.plusMp(12 * (k + 1)))
  // the one to grab in a fight: the biggest that won't go to waste, else the smallest
  let vialFits = range(3).filter(k => vials[k] > 0 && 12 * (k + 1) <= maxMp - mpNow)
  let vialBest = len(vialFits) > 0 ? vialFits[len(vialFits) - 1] : hasVial ? range(3).filter(k => vials[k] > 0)[0] : -1
''')
# shelf geometry: a slot a size
rep('  let ethX0 = floor(tblX + tblW * 0.62 - (mpx + 3.6 * mpx * 3 + pdW) / 2)\n  let ethX1 = ethX0 + mpx + 3.6 * mpx * 3\n','''  let ethX0 = floor(tblX + tblW * 0.62 - (mpx + 3.6 * mpx * 3 + pdW) / 2)
  let ethStep = 4.6 * mpx
  let ethX1 = ethX0 + mpx + ethStep * 3
''')
rep('  let pdX = ethX1\n','  let pdX = ethX1\n')
i=t.index('  let cauR = 7 * mpx\n'); j=t.index('  let cauSX',i) if '  let cauSX' in t[i:i+900] else None
assert j; j=t.index('\n',j)+1
t=t[:j]+'''  // what to brew: three vials over the cauldron, for a few seconds
  let brewW = 34
  let brewX = clamp(cauX - brewW * 1.5, fx + 2, W - wall - 2 - brewW * 3)
  let brewY = max(4, cauY - cauR - 58)
'''+t[j:]
# shelf drawing
i=t.index('        for k in range(ethers) {\n          let pbx'); j=t.index('        // the cauldron on its fire, ringed with stones',i)
t=t[:i]+'''        for k in range(3).filter(k => vials[k] > 0) {
          let pbx = ethX0 + mpx + ethStep * (k + 0.5)
          let pby = ethY + 1.6 * mpx
          circle(pbx, pby - 2 * mpx, 3.4 * mpx, fill: radial(pbx, pby - 2 * mpx, 3.4 * mpx, [alpha(#4a9aff, 0.35), alpha(#4a9aff, 0)]))
'''+vial(10,'pbx','pby','mpx','k')+'''          if vials[k] > 1 {
            text(str.times(vials[k]), pbx, ethY + 5 * mpx, size: 3.6 * mpx, color: #c8e0ff, align: center, font: pixfont)
          }
        }
'''+t[j:]
# the cauldron: pick a brew
i=t.index('          if ethers >= 3 {\n            say = {at: T, text: str.rackFull'); j=t.index('        } else if roomId == "cellar" && ethers > 0 && x >= ethX0',i)
t=t[:i]+'''          if isDruid {
            brewPick = 0
          } else {
            brewAskAt = T
            haptic()
          }
'''+t[j:]
i=t.index('        } else if roomId == "cellar" && ethers > 0 && x >= ethX0'); a='''          // an Ether from the shelf
          if mpNow < maxMp {
            ethers = ethers - 1
            mp = min(maxMp, mpNow + 12)
            say = {at: T, text: str.plus12, color: #8ae0ff}
          } else {
            say = {at: T, text: str.mpFull, color: #c4ccf4}
          }
'''
rep(a,'''          // an Ether from the shelf
          let vk = clamp(floor((x - ethX0 - mpx) / ethStep), 0, 2)
          if vials[vk] > 0 { drink = vk }
''')
rep('roomId == "cellar" && ethers > 0 && x >= ethX0','roomId == "cellar" && hasVial && x >= ethX0')
rep('''        room = merge(room, {until: T + 300})
        if roomId == "cellar" && x <= fx + stW + 4''','''        room = merge(room, {until: T + 300})
        if roomId == "cellar" && T >= brewAskAt && T - brewAskAt < 6 && x >= brewX && x < brewX + brewW * 3 && y >= brewY && y <= brewY + 44 {
          // the brew he picked
          brewPick = floor((x - brewX) / brewW)
          brewAskAt = -100
        } else if roomId == "cellar" && x <= fx + stW + 4''')
rep('  // a finished brew bottles an Ether, up to three\n','''  // an Ether drunk
  when drink >= 0 {
    if vials[drink] > 0 && mpNow < maxMp {
      mp = min(maxMp, mpNow + 12 * (drink + 1))
      say = {at: T, text: str.plusMp(12 * (drink + 1)), color: #8ae0ff}
      if drink == 0 { ethers = ethers - 1 } else if drink == 1 { ethers2 = ethers2 - 1 } else { ethers3 = ethers3 - 1 }
    } else if mpNow >= maxMp {
      say = {at: T, text: str.mpFull, color: #c4ccf4}
    }
    drink = -1
  }
  // an Ether brewed: a herb for each 12 MP
  when brewPick >= 0 {
    if vials[brewPick] >= 3 {
      say = {at: T, text: str.rackFull, color: #c4ccf4}
    } else if herbs < brewPick + 1 {
      say = {at: T, text: str.outOfHerbs, color: #c4ccf4}
    } else {
      herbs = herbs - brewPick - 1
      if brewPick == 0 { ethers = ethers + 1 } else if brewPick == 1 { ethers2 = ethers2 + 1 } else { ethers3 = ethers3 + 1 }
      stats = set(stats, "brew", get(stats, "brew", 0) + 1)
      cauAt = T + sqrt(pow(cauSX - roomPX, 2) + pow(cauSY - roomPY, 2)) / 70 + 0.6
      haptic()
    }
    brewPick = -1
  }
  // a finished brew bottles an Ether, up to three
''')
# the picker, over the cauldron's puff
a='        if T >= cauAt && T - cauAt < 1.6 {\n          let pp = (T - cauAt) / 1.6\n'
i=t.index(a); d=0; k=i
while True:
    c=t[k]
    d+= c=='{'; d-= c=='}'
    k+=1
    if c=='}' and d==0: break
k=t.index('\n',k)+1
t=t[:k]+'''        if T >= brewAskAt && T - brewAskAt < 6 {
          rect(brewX - 2, brewY - 2, brewW * 3 + 4, 48, radius: 4, fill: #f4f4fc)
          rect(brewX, brewY, brewW * 3, 44, radius: 3, fill: #2a3a9a)
          for k in range(3) {
            let bkX = brewX + brewW * (k + 0.5)
            let bkY = brewY + 27
            let can = herbs > k && vials[k] < 3
'''+vial(12,'bkX','bkY','3','k','can')+'''            circle(bkX - 6, brewY + 36, 3, fill: can ? #6ac84a : #5a6078)
            text(str.times(k + 1), bkX - 1, brewY + 36, size: 11, color: can ? #f8f8ff : #8a90b8, align: start, font: pixfont)
          }
        }
'''+t[k:]
# out there
rep('''y >= 22 && y <= 42 && ethers > 0 {
          if mpNow < maxMp {
            ethers = ethers - 1
            mp = min(maxMp, mpNow + 12)
            say = {at: T, text: str.plus12, color: #8ae0ff}
          }
''','''y >= 22 && y <= 46 && hasVial {
          drink = vialBest
''')
i=t.index('      rect(fx + 4, 26, 3, 3, fill: #8a5a2a)\n'); j=t.index('      if phoenix > 0 {\n        // his Phoenix Down, a feather',i)
t=t[:i]+'''      for k in range(isDruid ? 1 : 3) {
        let hvX = fx + 6 + k * 11
'''+vial(8,'hvX','36','1.9','k','vials[k] > 0')+'''        text("${vials[k]}", hvX, 42, size: 9, color: vials[k] > 0 ? #f8f8ff : #8a90b8, align: center, font: pixfont)
      }
'''+t[j:]
rep('if yv.text == str.plus12 {','if indexOf(etherMsgs, yv.text) >= 0 {')
# Status
rep('[str.recEthers, str.etherCount(ethers)]','[str.recEthers, isDruid ? str.etherCount(ethers) : str.etherCounts(ethers, ethers2, ethers3)]')
i=t.index('          if ethers > 0 {\n            Button {\n              text: mpNow < maxMp ? str.drinkEther'); j=t.index('          Text { text: str.lore;',i)
t=t[:i]+'''          for k in range(3).filter(k => vials[k] > 0) {
            Button {
              text: mpNow < maxMp ? str.drinkEthers[k] : str.mpFull
              color: mpNow < maxMp ? #8ae0ff : #8a90b8
              onTap: {
                if mpNow < maxMp {
                  mp = min(maxMp, mpNow + 12 * (k + 1))
                  if k == 0 { ethers = ethers - 1 } else if k == 1 { ethers2 = ethers2 - 1 } else { ethers3 = ethers3 - 1 }
                  say = {at: T, text: str.plusMp(12 * (k + 1)), color: #8ae0ff}
                }
              }
            }
          }
'''+t[j:]
# shops: the mage's and the Archer's, not the Druid's
line='    {id: "ether", kind: "item", name: str.itemEther, price: 60},\n'
assert t.count(line)==3
new=line+'    {id: "ether2", kind: "item", size: 1, name: str.itemEther2, price: 120},\n    {id: "ether3", kind: "item", size: 2, name: str.itemEther3, price: 180},\n'
d=t.index('let druidShop'); seg=t.split(line)
pos=[]; s=0
for _ in range(3): s=t.index(line,s); pos.append(s); s+=1
for q in reversed(pos):
    name=t.rindex('Shop = [',0,q); nm=t[t.rindex('let ',0,name):name]
    print(nm.strip())
    if 'druid' not in nm: t=t[:q]+new+t[q+len(line):]
rep('(it.kind != "item" || ethers < 3)','(it.kind != "item" || vials[it.size ?? 0] < 3)')
rep('str.itemStock(it.price, ethers)','str.itemStock(it.price, vials[it.size ?? 0])')
rep('else if it.kind == "item" { ethers = ethers + 1 }','else if it.size == 2 { ethers3 = ethers3 + 1 } else if it.size == 1 { ethers2 = ethers2 + 1 } else if it.kind == "item" { ethers = ethers + 1 }')
assert 'plus12' not in t
open(p,'w').write(t)
