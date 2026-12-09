# Dungeons on any tile: the calendar's window goes away out there and leaves its room to the fight,
# the whole house shows three rows tall, and a tile two rows tall gets a door. usage: p80_small.py in.owl out.owl
import sys
t=open(sys.argv[1]).read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),n,a[:160]); t=t.replace(a,b)
# ---- the scene's height: out there it's the whole tile
rep('  let av = D.adv ?? adv\n','')
rep('''  let band = 60
  let sceneH = max(72, H - band)
''','''  let band = 60
  // out there the window goes, and the scene takes the whole tile
  let av = D.adv ?? adv
  let inDg = (D.mode ?? (av.on && T >= av.at && T < av.endAt ? "adventure" : "")) == "adventure"
  let homeH = max(72, H - band)
  let sceneH = inDg ? max(72, H) : homeH
''')
rep('  let roomy = sceneH >= 138\n','  let roomy = sceneH >= 128\n')
# the art's scale is the home's, so that he's the same size on both sides of the door
rep('  let mpx = floorH >= 150 ? 2.25 : 1.5\n','''  let homeFloor = homeH - (homeH >= 128 ? floor(homeH * 0.26) : 28) - wall
  let mpx = homeFloor >= 150 ? 2.25 : 1.5
''')
rep('  let cpx = floorH >= 150 ? 4 : floorH >= 110 ? 3 : 2\n','  let cpx = homeFloor >= 150 ? 4 : homeFloor >= 110 ? 3 : 2\n')
# a place kept from a scene of another height stays on the floor
rep('lerp(av.my0 ?? y0, av.mty ?? y0, mvK)\n','clamp(lerp(av.my0 ?? y0, av.mty ?? y0, mvK), y0, y1)\n')
# ---- the window, only at home
a=t.index('      // ---- the menu window: the omen, his level and his MP ----\n'); b=t.index('\n  }\n',a)+1
w=t[a:b]; assert w.count('let mpk')==1
t=t[:a]+'    if !inDg {\n'+w+'    }\n'+t[b:]
a=t.index('      let nudge = live || soon ?'); b=t.index('      // ---- the credits, rolling up',a)
t=t[:a]+'      if !inDg {\n'+t[a:b]+'      }\n'+t[b:]
# ---- his MP, out there: under the potions (the druid's Spirit is beside them already)
rep('''      // along the bottom wall, clear of the hearts: the way to the boss''','''      if !q_isDruid {
        rect(q_fx + 1, 49, 74, 12, radius: 3, fill: alpha(#0a0a24, 0.7))
        text(q_isKnight ? str.stLabel : str.mpLabel, q_fx + 4, 55, size: 10, color: #c4ccf4, align: start, font: pixfont)
        rect(q_fx + 22, 52, 50, 6, radius: 1, fill: #26264e)
        rect(q_fx + 22, 52, 50 * clamp(mpNow / maxMp, 0, 1), 6, radius: 1, fill: mpNow < fireCost ? #ff6a5a : #5aaeff)
      }
      // along the bottom wall, clear of the hearts: the way to the boss''')
# the level bar would cover the hearth and the door on a short tile; the window shows the level
rep('if q_roomy && (hudTall || !xpOut)','if q_roomy && q_sceneH >= 150 && (hudTall || !xpOut)')
# ---- a door on a short tile's wall, between its torches
rep('  let doorX = floor(hX + hW + 7.5 * mpx)\n  let doorTop = 6\n','''  let doorX = floor(roomy ? hX + hW + 7.5 * mpx : fx + lairW * 0.52 - doorW / 2)
  let doorTop = roomy ? 6 : 2
  let hasDoor = roomy || H >= 120
''')
rep('roomy && x >= doorX - 4 && x <= doorX + doorW + 4 && y >= doorTop &&','hasDoor && x >= doorX - (roomy ? 4 : 10) && x <= doorX + doorW + (roomy ? 4 : 10) && y >= doorTop &&')
a=t.index('        let skyTop = night'); b=t.index('        circle(winX + 3, winY + 3',a); sky=t[a:b]; assert sky.count('\n')==2
t=t[:a]+t[b:]
rep("      if roomy {\n        // cobwebs in the ceiling's corners\n",sky.replace('        let','      let')+"      if roomy {\n        // cobwebs in the ceiling's corners\n")
rep('        // the door out: shut, with light under it','      }\n      if hasDoor {\n        // the door out: shut, with light under it')
s='        rect(doorX - mpx, topW + 3.4 * mpx, doorW + 2 * mpx, 0.7 * mpx, fill: #c88a5a)\n'
rep(s,s+'      }\n      if roomy {\n')
rep('i == 0 ? 0.22 : 0.68','i == 0 ? 0.22 : hasDoor ? 0.82 : 0.68')
rep('A short tile has no door or study','A short tile has no study')
# ---- the news
rep('items: [str.n905a, str.n905b, str.n905c, str.n905d]}','items: [str.n905a, str.n905b, str.n905c, str.n905d, str.n905e, str.n905f]}')
x='      n905d: "The stars come out every night from 19:00 to 04:00, even when it rains where you are."\n'
rep(x,x+'      n905e: "In a dungeon the calendar makes way for the fight, with your MP at the top left."\n      n905f: "Small tiles have a door too, so you can go to a dungeon from two rows up."\n')
open(sys.argv[2],'w').write(t)
