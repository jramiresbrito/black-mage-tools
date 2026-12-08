# the Druid's Spirit Draughts: green, in three sizes. The plain ones stay in his purse as Ethers; the bigger are his alone
t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:140]); t=t.replace(a,b)
rep('      plusSt: n => "+${n} Stamina"\n','''      plusSt: n => "+${n} Stamina"
      plusSp: n => "+${n} Spirit"
      spFull: "Spirit is full"
      recDraughts: "Draughts"
      draughtName: ["Draught: +12 Spirit", "Hi-Draught: +24 Spirit", "Great Draught: +36 Spirit"]
      drinkDraughts: ["drink a Draught", "drink a Hi-Draught", "drink a Great Draught"]
''')
rep('  state tonics = [0, 0, 0] persist\n','  state tonics = [0, 0, 0] persist\n  // the Druid\'s Hi-Draughts and Great Draughts; his plain ones are the ethers in his purse\n  state draughts = [0, 0] persist\n')
rep('  // his Ethers by size; the Druid has only the plain one, as his Spirit comes from meditating\n  // what a vial gives for its size, and its color: Ethers are blue, Tonics orange\n','  // what a vial gives for its size, and its color: Ethers are blue, Tonics orange, Draughts green\n')
rep('let potCol = isKnight ? #ff8a1e : #2a7cff','let potCol = isKnight ? #ff8a1e : isDruid ? #2ab04a : #2a7cff')
rep('let potLight = isKnight ? #ffd8a0 : #9ad0ff','let potLight = isKnight ? #ffd8a0 : isDruid ? #a8f4b0 : #9ad0ff')
rep('isDruid ? [ethers, 0, 0] : [ethers, ethers2, ethers3]','isDruid ? [ethers, draughts[0], draughts[1]] : [ethers, ethers2, ethers3]')
rep('let etherMsgs = range(3).map(k => str.plusMp(12 * (k + 1)))','let etherMsgs = range(3).map(k => isKnight ? str.plusSt(potUnit * (k + 1)) : isDruid ? str.plusSp(potUnit * (k + 1)) : str.plusMp(potUnit * (k + 1)))\n  let vialFull = isKnight ? str.kFull : isDruid ? str.spFull : str.mpFull')
rep('text: isKnight ? str.plusSt(potUnit * (drink + 1)) : str.plusMp(12 * (drink + 1)), color: isKnight ? #ffb060 : #8ae0ff}','text: etherMsgs[drink], color: potLight}')
rep('say = {at: T, text: isKnight ? str.kFull : str.mpFull, color: #c4ccf4}','say = {at: T, text: vialFull, color: #c4ccf4}')
rep('fill: alpha(#8ae0ff, 1 - ep))','fill: alpha(potLight, 1 - ep))')
for v,s in(('drink','-'),('brewPick','+')):
    rep('if isKnight { tonics = range(3).map(k => tonics[k] %s (k == %s ? 1 : 0)) } else if'%(s,v),'if isKnight { tonics = range(3).map(k => tonics[k] %s (k == %s ? 1 : 0)) } else if isDruid && %s > 0 { draughts = range(2).map(k => draughts[k] %s (k == %s - 1 ? 1 : 0)) } else if'%(s,v,v,s,v))
rep('else if it.size == 2 { ethers3','else if isDruid && it.kind == "item" && (it.size ?? 0) > 0 { draughts = range(2).map(k => draughts[k] + (k == it.size - 1 ? 1 : 0)) } else if it.size == 2 { ethers3')
rep('[alpha(#4a9aff, 0.35), alpha(#4a9aff, 0)]))\n          let vlW','[alpha(potCol, 0.35), alpha(potCol, 0)]))\n          let vlW')
rep('          if isDruid {\n            brewPick = 0\n          } else if !brewUp {','          if !brewUp {')
rep('for k in range(isDruid ? 1 : 3) {\n        let hvX','for k in range(3) {\n        let hvX')
i=t.index('  let druidShop = ['); j=t.index('  let knightShop = [',i); sec=t[i:j]; a='    {id: "ether", kind: "item", name: str.itemEther, price: 60},\n'; assert sec.count(a)==1
t=t[:i]+sec.replace(a,'    {id: "ether", kind: "item", name: str.draughtName[0], price: 60},\n    {id: "ether2", kind: "item", size: 1, name: str.draughtName[1], price: 120},\n    {id: "ether3", kind: "item", size: 2, name: str.draughtName[2], price: 180},\n')+t[j:]
rep('[isKnight ? str.recTonics : str.recEthers, isDruid ? str.etherCount(ethers) : str.etherCounts(','[isKnight ? str.recTonics : isDruid ? str.recDraughts : str.recEthers, str.etherCounts(')
rep('text: mpNow >= maxMp ? (isKnight ? str.kFull : str.mpFull) : isKnight ? str.drinkTonics[k] : str.drinkEthers[k]','text: mpNow >= maxMp ? vialFull : isKnight ? str.drinkTonics[k] : isDruid ? str.drinkDraughts[k] : str.drinkEthers[k]')
rep('color: mpNow < maxMp ? (isKnight ? #ffb060 : #8ae0ff) : #8a90b8','color: mpNow < maxMp ? potLight : #8a90b8')
open('w90.owl','w').write(t)
