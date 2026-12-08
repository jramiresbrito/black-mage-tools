# the zodiac's end: twelve signs, four stars made one, the four heroes; 1000 G and a crown of stars to wear
import json,base64,io,math
from PIL import Image,ImageDraw
import knightart,weapons
from chibi import palette
t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:140]); t=t.replace(a,b)
# ---- the four heroes, in one picture, three times the size
hs,bs=json.load(open('chibi.json')); kn=json.load(open('knight.json')); wp=json.load(open('weapons.json')); z=3
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))+(255,)
def pic(rows,pal):
    w=max(map(len,rows)); im=Image.new('RGBA',(w,len(rows)))
    for y,r in enumerate(rows):
        for x,c in enumerate(r):
            if c!='.' and c!=' ': im.putpixel((x,y),hx(pal[c]))
    return im.resize((w*z,len(rows)*z),Image.NEAREST)
base=dict(s='#5a3420',g='#b07840')
mage=palette(dict(base,H='#fbe38a',h='#e8c050',d='#a07828',f='#06040a',e='#ffd84a',R='#3a4aa8',r='#6a80e0',B='#1c2460',y='#e8c050'),True)
arch=palette(dict(base,H='#3e7e3a',h='#2c602a',d='#1a3e1a',f='#f2cda4',e='#2a1a10',R='#4a8a3a',r='#7ab060',B='#2a4a1e',y='#8a5a2a',g='#8a5a2a'))
drui=palette(dict(base,H='#3a5a72',h='#2c465a',d='#182a38',f='#e8c8a0',e='#1a2430',R='#34506a',r='#6a9ab0',B='#1c3044',y='#e0d0a0',g='#8a6a4a'))
CW,CH=80,96
def put(im,p,x,y): im.alpha_composite(p,(round(x*z),round(y*z)))
def hero(n):
    im=Image.new('RGBA',(CW*z,CH*z)); ox,oy=5,8; u=2.5*z
    P=lambda mx,my:((ox+5+mx*2.5)*z,(oy+6.67+my*2.5)*z)   # from the game's art pixels to this picture's
    if n<3:
        b,h,p=((bs['robe']['F'],hs['hatF'],mage),(bs['tunic']['F'],hs['cowlF'],arch),(bs['robe']['F'],hs['hoodF'],drui))[n]
        put(im,pic(b,p),ox,oy+44); put(im,pic(h,p),ox,oy)
        d=ImageDraw.Draw(im)
        if n==2:
            for sd in(0,1):
                a=7 if sd==0 else 15; q=-1 if sd==0 else 1
                for pts in([(a,6),(a+q*3,2),(a+q*3.5,-2.5)],[(a+q*3,2),(a+q*6.5,-.5)],[(a+q*2,3),(a+q*.6,-.5)]): d.line([P(*c) for c in pts],fill='#e0cfa8',width=round(u))
        w=pic(*((wp['staff'],weapons.FIRE),(wp['bow'],weapons.BOW),(wp['living'],weapons.NAT))[n]); w=w.resize((round(w.width*.8),round(w.height*.8)),Image.LANCZOS)
        put(im,w,ox+50,oy+(26 if n==1 else 17)+6)
    else:
        d=ImageDraw.Draw(im)
        hxp,hyp=P(20.4,23.5)
        def q(al,ac): dx,dy=.2,-.98; return (hxp+(dx*al-dy*ac)*u*.8,hyp+(dy*al+dx*ac)*u*.8)
        put(im,pic(kn['F'],knightart.PAL),ox,oy)
        d.polygon([q(1.4,-1.5),q(15,-1.3),q(17.6,0),q(15,1.3),q(1.4,1.5)],fill='#0a0812'); d.polygon([q(1.6,-1),q(14.6,-.9),q(17,0),q(1.6,0)],fill='#f4f8ff'); d.polygon([q(1.6,0),q(17,0),q(14.6,.9),q(1.6,1)],fill='#a2acc0')
        d.line([q(1.5,-3.3),q(1.5,3.3)],fill='#0a0812',width=14); d.line([q(1.5,-3),q(1.5,3)],fill='#d8a032',width=8); d.line([q(-3.6,0),q(1,0)],fill='#0a0812',width=13); d.line([q(-3.2,0),q(1,0)],fill='#6a4226',width=7)
        sx,sy=P(16.9,20.4); d.line([(sx,sy),(hxp,hyp)],fill='#0a0812',width=20); d.line([(sx,sy),(hxp,hyp)],fill='#555d74',width=14); d.ellipse([hxp-11,hyp-11,hxp+11,hyp+11],fill='#7c869e',outline='#0a0812',width=3)
        put(im,pic(kn['H2'],knightart.PAL),ox+5+.8*2.5,oy+6.67+18.5*2.5)
    return im
sh=Image.new('RGBA',(4*CW*z,CH*z))
for n,h in enumerate((1,0,3,2)): sh.paste(hero(h),(n*CW*z,0))
p=sh.quantize(200,method=Image.Quantize.FASTOCTREE); b=io.BytesIO(); p.save(b,'PNG',optimize=True); sh.save('shots/heroes.png')
rep('  let spSheet = {','  // the four heroes, for the zodiac\'s end\n  asset zHeroes = base64"%s"\n  let spSheet = {'%base64.b64encode(b.getvalue()).decode())
# ---- words, state
rep('      zNext: "next"\n','''      zNext: "next"
      zEnd: "THE ZODIAC IS COMPLETE"
      zEndSub: "Four lives, twelve signs, one sky."
      zEndGift: "+1000 G and the Crown of Stars"
      zAgain: "watch the sky again"
      zCrownOn: "wear the Crown of Stars"
      zCrownOff: "take off the Crown of Stars"
''')
rep('  state zFound = {at: -100, k: 0}\n','''  state zFound = {at: -100, k: 0}
  // all twelve found: whether he's had his reward, whether he wears the crown, when its scene began
  state zodDone = false persist
  state zCrown = true persist
  state zEndAt = -100
''')
rep('  let zC = max(0, indexOf(zCls, cls))\n','  let zAll = !any(zCounts, n => n < 3)\n  let zC = max(0, indexOf(zCls, cls))\n  let zEnding = T >= zEndAt && T - zEndAt < 18\n')
rep('  // ---- the Knight: his skills, his gear, his workout\n','''  // the twelfth sign: once its own scene is over, the zodiac's end
  when zAll && !zodDone {
    zodDone = true
    gil = gil + 1000
    zEndAt = max(T + 0.5, zFound.at > T - 7 && zFound.at < T + 60 ? zFound.at + 7 : 0)
  }
  // a scene from before a reload can lie ahead of the clock
  when D.T == null && zEndAt > T + 80 { zEndAt = -100 }
  // ---- the Knight: his skills, his gear, his workout
''')
# a tap skips it, once it has begun in earnest
rep('      if rolling {\n        creditsAt = -100\n      } else if joinNow','      if rolling {\n        creditsAt = -100\n      } else if zEnding && !outThere {\n        if T - zEndAt > 2 { zEndAt = -100 }\n      } else if joinNow')
# ---- the roof's sky, with all twelve
rep('          for i in range(3) {\n            let zx = W * (0.3 + 0.17 * i)\n','''          for i in range(zAll ? 12 : 0) {
            let zv = zu * 0.6
            let zx = W * (0.29 + 0.115 * (i % 6))
            let zy = max(26, topW * 0.13) + floor(i / 6) * zv * 12.5
            for l in zLines[i] {
              path(l.map(q => [zx + q[0] * zv, zy + q[1] * zv]), stroke: alpha(zCol[floor(i / 3)], 0.75), width: 1)
              for q in l { circle(zx + q[0] * zv, zy + q[1] * zv, 1.2, fill: #ffffff) }
            }
          }
          for i in range(zAll ? 0 : 3) {
            let zx = W * (0.3 + 0.17 * i)
''')
# ---- the crown
rep('      if hasMoogle && !isKnight && !(mode == "leave"','''      if zodDone && zCrown && mode != "sleep" && !napping && !(mode == "leave" && T > av.at - 0.45 || mode == "return" && T < av.endAt + 0.5) {
        // the Crown of Stars: the twelve signs, turning over his head
        for k in range(12) {
          let ca = rad(k * 30 + T * 40)
          let cf = 0.5 + 0.5 * sin(ca)
          let cpx = mageX + sprW / 2 + cos(ca) * 9 * mpx
          let cpy = mageY - 5 * mpx + sin(ca) * 2.4 * mpx
          circle(cpx, cpy, (0.8 + 0.5 * cf) * mpx, fill: alpha(zCol[floor(k / 3)], 0.4 + 0.6 * cf))
          circle(cpx, cpy, (0.35 + 0.25 * cf) * mpx, fill: alpha(#ffffff, 0.5 + 0.5 * cf))
        }
      }
      if hasMoogle && !isKnight && !(mode == "leave"''')
# ---- the scene
rep('      if T >= rebirthAt && T - rebirthAt < 5 {\n','''      if zEnding {
        let zt = T - zEndAt
        let za = clamp(min(zt, (18 - zt) * 0.8), 0, 1)
        // the wheel, then past the flash at 8.8 s the heroes under their one star
        let zp = clamp((zt - 8.8) / 1.6, 0, 1)
        let zq = 1 - (1 - zp) * (1 - zp)
        let cx = W / 2
        let cy = sceneH * lerp(0.47, 0.3, zq)
        let R = min(W, sceneH) * lerp(0.36, 0.44, zq)
        let spin = zt * 5 + pow(clamp(zt - 6, 0, 2.8), 2) * 16
        let dim = za * (1 - zq * 0.6)
        rect(0, 0, width, sceneH, fill: alpha(#04061a, 0.97 * za))
        for k in range(44) {
          circle(W * hash(k, 680), sceneH * hash(k, 681), 0.5 + hash(k, 682), fill: alpha(#ffffff, za * (0.4 + 0.35 * sin(Tq * 2 + k))))
        }
        circle(cx, cy, R * 1.5, fill: radial(cx, cy, R * 1.5, [alpha(#4a3ab0, 0.35 * za), alpha(#4a3ab0, 0)]))
        circle(cx, cy, R * 1.22, stroke: alpha(#c8a040, 0.5 * dim), width: 1)
        circle(cx, cy, R * 0.76, stroke: alpha(#c8a040, 0.5 * dim), width: 1)
        for k in range(12) {
          // each sign as it's lit
          let lt = clamp((zt - 1 - k * 0.38) * 1.6, 0, 1)
          let sa = rad(k * 30 - 120 + spin)
          let sx = cx + cos(sa) * R
          let sy = cy + sin(sa) * R
          let su = R * 0.032
          let sc = zCol[floor(k / 3)]
          if lt > 0 {
            let pop = 1 - abs(lt * 2 - 1)
            circle(sx, sy, R * 0.24, fill: radial(sx, sy, R * 0.24, [alpha(sc, (0.3 + 0.5 * pop) * dim), alpha(sc, 0)]))
            for l in zLines[k] {
              path(l.map(q => [sx + (q[0] - 5) * su, sy + (q[1] - 5) * su]), stroke: alpha(sc, lt * dim), width: 1.2)
              for q in l { circle(sx + (q[0] - 5) * su, sy + (q[1] - 5) * su, 1.4 + pop, fill: alpha(#ffffff, lt * dim)) }
            }
          }
        }
        if zt >= 1 && zt < 5.9 {
          let k = clamp(floor((zt - 1) / 0.38), 0, 11)
          text(str.zNames[k], cx, cy, size: 20, color: mix(zCol[floor(k / 3)], #ffffff, 0.4), align: center, font: pixfont)
        }
        if zt >= 5.8 && zt < 8.8 {
          // the four stars, whole, drawn into one
          let sin4 = clamp((zt - 5.8) / 0.8, 0, 1)
          let pl = pow(clamp((zt - 6.8) / 2, 0, 1), 2)
          circle(cx, cy, R * (0.2 + pl * 0.5), fill: radial(cx, cy, R * (0.2 + pl * 0.5), [alpha(#ffffff, pl), alpha(#fff0c0, 0)]))
          for ci in range(4) {
            let a4 = rad(ci * 90 - 90 + spin * (1 + pl))
            let x4 = cx + cos(a4) * R * 0.5 * (1 - pl)
            let y4 = cy + sin(a4) * R * 0.5 * (1 - pl)
            line(cx + cos(a4) * R * 0.9 * (1 - pl), cy + sin(a4) * R * 0.9 * (1 - pl), x4, y4, stroke: alpha(zCol[ci], 0.5 * sin4), width: 2)
            circle(x4, y4, R * 0.26, fill: radial(x4, y4, R * 0.26, [alpha(zCol[ci], 0.7 * sin4), alpha(zCol[ci], 0)]))
            for s in range(3) {
              let a = s * 120 - 90 + zt * 60
              let r4 = R * 0.17 * sin4
              path([[x4, y4], [x4 + cos(rad(a - 50)) * r4 * 0.43, y4 + sin(rad(a - 50)) * r4 * 0.43], [x4 + cos(rad(a)) * r4, y4 + sin(rad(a)) * r4], [x4 + cos(rad(a + 50)) * r4 * 0.43, y4 + sin(rad(a + 50)) * r4 * 0.43]], closed: true, fill: mix(zCol[ci], #ffffff, 0.2 * s))
            }
          }
        }
        if zt >= 8.8 {
          let ry = cy
          for k in range(12) {
            // its light, a ray for each sign
            let ra = k * 30 + zt * 9
            path([[cx, ry], [cx + cos(rad(ra - 5)) * W, ry + sin(rad(ra - 5)) * W], [cx + cos(rad(ra + 5)) * W, ry + sin(rad(ra + 5)) * W]], closed: true, fill: radial(cx, ry, R * 1.9, [alpha(zCol[floor(k / 3)], 0.4 * za), alpha(zCol[floor(k / 3)], 0)]))
          }
          let br = R * (0.3 + 0.02 * sin(zt * 4))
          circle(cx, ry, R * 0.6, fill: radial(cx, ry, R * 0.6, [alpha(#fff4d0, 0.85 * za), alpha(#ffe080, 0)]))
          path(range(16).map(k => [cx + cos(rad(k * 22.5 - 90)) * br * (k % 4 == 0 ? 1 : k % 2 == 0 ? 0.62 : 0.26), ry + sin(rad(k * 22.5 - 90)) * br * (k % 4 == 0 ? 1 : k % 2 == 0 ? 0.62 : 0.26)]), closed: true, fill: alpha(#ffffff, za))
          let hh = min(sceneH * 0.3, W * 0.27)
          let hw = hh * 10 / 3
          let hy = sceneH * 0.4 + (1 - zq) * sceneH * 0.12
          layer(za) { image(zHeroes, cx - hw / 2, hy, hw, hh) }
          for k in range(26) {
            // stardust in the four colors
            let dp = (zt * (0.1 + 0.08 * hash(k, 683)) + hash(k, 684)) % 1
            circle(W * hash(k, 685) + sin(zt + k) * 8, sceneH * dp, 1 + hash(k, 686), fill: alpha(zCol[k % 4], za * (1 - dp) * 0.9))
          }
          let zb = za * clamp(zt - 10, 0, 1)
          let zg = za * clamp(zt - 11.2, 0, 1)
          let zf = min(24, W / 16)
          text(str.zEnd, cx + 1, sceneH * 0.76 + 1, size: zf, color: alpha(#2a1a00, zb), align: center, font: pixfont)
          text(str.zEnd, cx, sceneH * 0.76, size: zf, color: alpha(#ffe070, zb), align: center, font: pixfont)
          text(str.zEndSub, cx, sceneH * 0.76 + 22, size: 13, color: alpha(#ffffff, zb), align: center, font: pixfont)
          text(str.zEndGift, cx, sceneH * 0.76 + 40, size: 12, color: alpha(#8af0e0, zg), align: center, font: pixfont)
          if zt < 10.4 { rect(0, 0, width, sceneH, fill: alpha(#ffffff, 1 - (zt - 8.8) / 1.6)) }
        }
      }
      if T >= rebirthAt && T - rebirthAt < 5 {
''')
# ---- in the star chart: see it again, the crown on or off
rep('          for ci in range(4) {\n            let known = any(classList','''          if zodDone {
            if !outThere {
              Button {
                text: str.zAgain
                color: #ffe070
                onTap: {
                  zEndAt = T + 0.6
                  close()
                }
              }
            }
            Button {
              text: zCrown ? str.zCrownOff : str.zCrownOn
              color: #8ab8ff
              onTap: zCrown = !zCrown
            }
          }
          for ci in range(4) {
            let known = any(classList''')
open('w90.owl','w').write(t); print('heroes',len(b.getvalue()))
