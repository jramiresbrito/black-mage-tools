import re
t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:110]); t=t.replace(a,b)
# ---- the cauldron's popup: names of its own, over him, and any tap closes it
rep('  let brewX = clamp(cauX - brewW * 1.5','  let pickX = clamp(cauX - brewW * 1.5')
rep('  let brewY = max(4, cauY','  let pickY = max(4, cauY')
i=t.index('        if T >= brewAskAt && T - brewAskAt < 6 {\n          rect(brewX'); j=t.index('        // the stems sway, in a loop',i)
pop=t[i:j]; t=t[:i]+t[j:]
pop=pop.replace('brewX','pickX').replace('brewY','pickY').replace('if T >= brewAskAt &&','if inCellar && T >= brewAskAt &&').replace('#9ad0ff','potLight').replace('#2a7cff','potCol')
a='      if T >= zFound.at && T - zFound.at < 7 {\n'
rep(a,'      // what to brew, over the cauldron\n'+re.sub(r'(?m)^  ','',pop)+a)
rep('        if roomId == "cellar" && T >= brewAskAt && T - brewAskAt < 6 && x >= brewX && x < brewX + brewW * 3 && y >= brewY && y <= brewY + 44 {','''        let brewUp = roomId == "cellar" && T >= brewAskAt && T - brewAskAt < 6
        brewAskAt = -100
        if brewUp && x >= pickX && x < pickX + brewW * 3 && y >= pickY && y <= pickY + 44 {''')
rep('          brewPick = floor((x - brewX) / brewW)\n          brewAskAt = -100\n','          brewPick = clamp(floor((x - pickX) / brewW), 0, 2)\n')
rep('          if isDruid {\n            brewPick = 0\n          } else {','          if isDruid {\n            brewPick = 0\n          } else if !brewUp {')
# ---- the Knight's Tonics: orange, for Stamina
rep('  state whet = 0 persist\n','  state whet = 0 persist\n  // his Tonics, of each size\n  state tonics = [0, 0, 0] persist\n')
rep('let vials = isKnight ? [0, 0, 0] :','// what a vial gives for its size, and its color: Ethers are blue, Tonics orange\n  let potUnit = isKnight ? 3 : 12\n  let potCol = isKnight ? #ff8a1e : #2a7cff\n  let potLight = isKnight ? #ffd8a0 : #9ad0ff\n  let vials = isKnight ? tonics :')
rep('12 * (k + 1) <= maxMp - mpNow','potUnit * (k + 1) <= maxMp - mpNow')
rep('mp = min(maxMp, mpNow + 12 * (drink + 1))\n      say = {at: T, text: str.plusMp(12 * (drink + 1)), color: #8ae0ff}\n      if drink == 0','mp = min(maxMp, mpNow + potUnit * (drink + 1))\n      say = {at: T, text: isKnight ? str.plusSt(potUnit * (drink + 1)) : str.plusMp(12 * (drink + 1)), color: isKnight ? #ffb060 : #8ae0ff}\n      if isKnight { tonics = range(3).map(k => tonics[k] - (k == drink ? 1 : 0)) } else if drink == 0')
rep('say = {at: T, text: str.mpFull, color','say = {at: T, text: isKnight ? str.kFull : str.mpFull, color')
rep('if brewPick == 0 { ethers = ethers + 1 }','if isKnight { tonics = range(3).map(k => tonics[k] + (k == brewPick ? 1 : 0)) } else if brewPick == 0 { ethers = ethers + 1 }')
i=t.index('                if mpNow < maxMp {\n                  mp = min(maxMp, mpNow + 12 * (k + 1))'); j=t.index('                }\n',i)+len('                }\n')
t=t[:i]+'                if mpNow < maxMp { drink = k }\n'+t[j:]
rep('text: mpNow < maxMp ? str.drinkEthers[k] : str.mpFull\n              color: mpNow < maxMp ? #8ae0ff','text: mpNow >= maxMp ? (isKnight ? str.kFull : str.mpFull) : isKnight ? str.drinkTonics[k] : str.drinkEthers[k]\n              color: mpNow < maxMp ? (isKnight ? #ffb060 : #8ae0ff)')
rep('if it.kind == "whet" { whet = whet + 1 }','if it.kind == "tonic" { tonics = range(3).map(k => tonics[k] + (k == it.size ? 1 : 0)) } else if it.kind == "whet" { whet = whet + 1 }')
rep('let have = it.kind != "whet" &&','let have = it.kind != "tonic" && it.kind != "whet" &&')
rep('(it.kind != "whet" || whet < 2) &&','(it.kind != "whet" || whet < 2) && (it.kind != "tonic" || tonics[it.size ?? 0] < 3) &&')
rep(': it.kind == "whet" ? str.kWhetStock',': it.kind == "tonic" ? str.itemStock(it.price, tonics[it.size ?? 0]) : it.kind == "whet" ? str.kWhetStock')
rep('i.kind != "incense" && i.kind != "whet")','i.kind != "incense" && i.kind != "whet" && i.kind != "tonic")')
rep('    {id: "whet", kind: "whet"','    {id: "tonic", kind: "tonic", size: 0, name: str.tonicName[0], price: 60},\n    {id: "tonic2", kind: "tonic", size: 1, name: str.tonicName[1], price: 120},\n    {id: "tonic3", kind: "tonic", size: 2, name: str.tonicName[2], price: 180},\n    {id: "whet", kind: "whet"')
rep('      stLabel: "ST"\n','''      stLabel: "ST"
      plusSt: n => "+${n} Stamina"
      tonicName: ["Tonic: +3 Stamina", "Hi-Tonic: +6 Stamina", "Great Tonic: +9 Stamina"]
      drinkTonics: ["drink a Tonic", "drink a Hi-Tonic", "drink a Great Tonic"]
''')
rep('It comes back no other way.','Tonics give a little back.')
rep('isDruid ? str.etherCount(ethers) : str.etherCounts(ethers, ethers2, ethers3)','isDruid ? str.etherCount(ethers) : str.etherCounts(vials[0], vials[1], vials[2])')
rep('[str.recEthers,','[isKnight ? str.recTonics : str.recEthers,')
rep('      plusSt: n','      recTonics: "Tonics"\n      plusSt: n')
# an Ether found (a chest, a visitor) is a Tonic to him
rep('  // each hit he takes wears his armor\n','''  // an Ether he finds is a Tonic to him
  when isKnight && ethers > 0 {
    tonics = [min(3, tonics[0] + ethers), tonics[1], tonics[2]]
    ethers = 0
  }
  // each hit he takes wears his armor
''')
# drawn orange: on the shelf, out there
rep('fill: #9ad0ff)\n','fill: potLight)\n'); rep('* mpx, fill: #2a7cff)','* mpx, fill: potCol)')
rep('vials[k] > 0 ? #9ad0ff','vials[k] > 0 ? potLight'); rep('vials[k] > 0 ? #2a7cff','vials[k] > 0 ? potCol')
rep('for k in range(isKnight ? 0 : isDruid ? 1 : 3) {','for k in range(isDruid ? 1 : 3) {')
rep('let hvX = fx + 6 + k * 11','let hvX = fx + (isKnight ? 54 : 6) + k * 11')
rep('      if phoenix > 0 {\n        // his Phoenix Down, a feather','      if phoenix > 0 && !isKnight {\n        // his Phoenix Down, a feather')
rep('let ky = fx + 60 + i * 28','let ky = fx + 100 + i * 28')
rep('x >= fx + 46 && x < fx + 46 + 28 * len(kSkills) && y >= 22','x >= fx + 86 && x < fx + 86 + 28 * len(kSkills) && y >= 22')
rep('kAsk = kSkills[floor((x - fx - 46) / 28)]','kAsk = kSkills[floor((x - fx - 86) / 28)]')
rep('x >= fx && x <= fx + 46 && y >= 22 && y <= 46 && hasVial','x >= fx && x <= fx + (isKnight ? 85 : 46) && y >= 22 && y <= 46 && hasVial')
open('w90.owl','w').write(t)
