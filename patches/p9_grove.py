import sys, re
p = sys.argv[1]
s = open(p).read()

def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        raise SystemExit(f"anchor count {c} != {n}: {old[:100]!r}")
    s = s.replace(old, new)

# ---- where things are in the grove -----------------------------------------------------
rep('''  let rugCX = midX + sprW / 2
''', '''  let rugCX = midX + sprW / 2
  // the archer's orchard, where the rug was: three trees, each grown in 45 minutes (faster in rain)
  let treeXs = [rugCX - 17 * mpx, rugCX, rugCX + 17 * mpx]
  let treeBase = midY + sprH
  let treeG = range(3).map(k => len(grove) > k ? clamp((nowS - grove[k]) / 2700 * (rainy ? 1.5 : 1), 0, 1) : 0)
  // the element stones on the shrine, before the altar
  let stoneXs = range(4).map(k => altarX + altarW * (0.12 + 0.25 * k))
  let stoneY = altarY + altarH + 5 * mpx
''')

# ---- the still layer: grass and forest instead of planks and bricks ------------------------
rep('''      } else if mode != "adventure" {
      // floor: mortar, then each stone with a lit top and left edge''', '''      } else if mode != "adventure" {
      if isArcher {
      // ---- the archer's grove: grass, a path, the forest behind ------------------------
      rect(0, 0, width, sceneH, fill: #142012)
      clip(fx, fy, floorW, floorH) {
        rect(fx, fy, floorW, floorH, fill: linear(0, fy, 0, fy + floorH, [#4e7e3a, #3a6a2c]))
        for i in range(cols * rowsN) {
          let c = i % cols
          let r = floor(i / cols)
          let gx2 = fx + c * tile + hash(c, r + 600) * tile
          let gy2 = fy + r * tile + hash(c, r + 601) * tile
          if hash(c, r + 602) < 0.55 {
            line(gx2, gy2, gx2 - 2, gy2 - 5, stroke: #6a9a4a, width: 1.2)
            line(gx2 + 2, gy2, gx2 + 3, gy2 - 6, stroke: #5a8a3e, width: 1.2)
          }
          if hash(c, r + 603) < 0.05 {
            circle(gx2, gy2 - 2, 2, fill: [#f4e070, #f0a0c0, #ffffff][floor(hash(c, r + 604) * 3)])
          }
        }
        if roomy {
          // a worn path from the door to the middle
          path([[doorX + 2 * mpx, topW], [doorX + doorW - 2 * mpx, topW], [midX + sprW * 1.2, midY + sprH * 0.6], [midX + sprW * 0.2, midY + sprH * 0.6]], closed: true, fill: alpha(#8a6a42, 0.5))
        } else {
          rect(fx, fy + floorH * 0.35, floorW, floorH * 0.3, fill: alpha(#8a6a42, 0.45))
        }
      }
      // the forest behind: sky through the leaves, trunks, the canopy
      rect(0, 0, width, topW, fill: linear(0, 0, 0, topW, [night ? #0a1428 : rainy || snowy ? #6a7890 : #8ac8e8, night ? #1a2a3a : #c8e8c0]))
      for k in range(floor(width / 34) + 2) {
        let tx2 = k * 34 + hash(k, 610) * 14 - 10
        let tw2 = 8 + hash(k, 611) * 10
        rect(tx2, topW * 0.15, tw2, topW * 0.85, fill: mix(#3a2a1a, #5a4028, hash(k, 612)))
        rect(tx2, topW * 0.15, 2, topW * 0.85, fill: alpha(#ffffff, 0.08))
      }
      for k in range(floor(width / 22) + 2) {
        circle(k * 22 + hash(k, 613) * 10, topW * (0.05 + 0.2 * hash(k, 614)), 16 + hash(k, 615) * 10, fill: mix(#1e4a1e, #2e6a2a, hash(k, 616)))
      }
      rect(0, topW - 6, width, 6, fill: linear(0, topW - 6, 0, topW, [alpha(#1e3a16, 0), #1e3a16]))
      rect(0, 0, wall, sceneH, fill: #142012)
      rect(width - wall, 0, wall, sceneH, fill: #142012)
      rect(0, sceneH - wall, width, wall, fill: #142012)
      } else {
      // floor: mortar, then each stone with a lit top and left edge''')
rep('''      if roomy {
        // cobwebs in the ceiling's corners''', '''      }
      if roomy {
        // cobwebs in the ceiling's corners''')
rep('''        // cobwebs in the ceiling's corners
        for side in [0, 1] {''', '''        // cobwebs in the ceiling's corners
        for side in (isArcher ? [] : [0, 1]) {''')
rep('''        // his rug, where he dances and meditates
        translate(midX + sprW / 2, midY + sprH - 2 * mpx) {''', '''        // his rug, where he dances and meditates
        if !isArcher {
        translate(midX + sprW / 2, midY + sprH - 2 * mpx) {''')
rep('''
        // the herb bed: a planter of soil, herbs growing by how far along they are''', '''        }

        // the herb bed: a planter of soil, herbs growing by how far along they are''')

# the archer's furniture, over the mage's
rep('''          path([[winX - winR * 0.7, winY + winR * 0.6], [winX + winR * 0.7, winY + winR * 0.6], [winX + winR * 1.6, shaftY], [winX - winR * 0.1, shaftY]], closed: true, fill: linear(0, winY, 0, shaftY, [alpha(skyBot, night ? 0.08 : 0.18), alpha(skyBot, 0)]))
        }
''', '''          path([[winX - winR * 0.7, winY + winR * 0.6], [winX + winR * 0.7, winY + winR * 0.6], [winX + winR * 1.6, shaftY], [winX - winR * 0.1, shaftY]], closed: true, fill: linear(0, winY, 0, shaftY, [alpha(skyBot, night ? 0.08 : 0.18), alpha(skyBot, 0)]))
        }
        if isArcher {
          // ---- the archer's home ------------------------------------------------------
          // a great trunk where the bookshelf was, his bows hung on it
          rect(shelfX - mpx, 0, shelfW + 2 * mpx, shelfY + shelfH + 1, fill: #4a3424)
          for k in range(5) {
            rect(shelfX + (1 + k * 3.6) * mpx, 0, mpx * 0.8, shelfY + shelfH, fill: alpha(#2a1a10, 0.5))
          }
          for k in range(3) {
            let pgy = shelfY + (k + 0.6) * shelfH / 3.4
            rect(shelfX + 2 * mpx, pgy - mpx, shelfW - 4 * mpx, mpx, fill: #2a1a10)
            path([[shelfX + 3 * mpx, pgy], [shelfX + shelfW / 2, pgy + 6 * mpx], [shelfX + shelfW - 3 * mpx, pgy]], stroke: [#a8743a, #8a4a22, #c8a050][k], width: mpx)
            line(shelfX + 3 * mpx, pgy, shelfX + shelfW - 3 * mpx, pgy, stroke: alpha(#f4f0e0, 0.7), width: 1)
          }
          rect(shelfX + shelfW * 0.62, shelfY + shelfH - 10 * mpx, 4 * mpx, 9 * mpx, radius: mpx, fill: #6a4226)
          for k in range(3) {
            rect(shelfX + shelfW * 0.62 + (0.4 + k * 1.2) * mpx, shelfY + shelfH - 12 * mpx, mpx * 0.9, 2.2 * mpx, fill: [#e8e0d0, #c83a3a, #8ae0ff][k])
          }
          // the hearth is a hollow tree, the pot over the fire in it
          let hb2 = topW + 3 * mpx
          rect(hX - 1, 0, hW + 2 * mpx, hb2, fill: #4a3424)
          for k in range(6) {
            rect(hX + (1 + k * 4.4) * mpx, 0, mpx * 0.8, hb2, fill: alpha(#2a1a10, 0.5))
          }
          rect(hX + 4 * mpx, 8 + 8 * mpx, hW - 8 * mpx, hb2 - 8 - 8 * mpx, radius: (hW - 8 * mpx) / 2, fill: #1a0e08)
          for k in range(7) {
            circle(potX - hW * 0.3 + k * hW * 0.1, hb2 - mpx, 1.6 * mpx, fill: mix(#6a6a70, #8a8a90, hash(k, 620)))
          }
          line(potX - 6 * mpx, hb2 - mpx, potX, potY - potR - 5 * mpx, stroke: #2a1a10, width: mpx)
          line(potX + 6 * mpx, hb2 - mpx, potX, potY - potR - 5 * mpx, stroke: #2a1a10, width: mpx)
          line(potX, potY - potR - 5 * mpx, potX, potY - potR, stroke: #4a4a50, width: 1)
          circle(potX, potY, potR * 0.9, fill: #2a2a34)
          translate(potX, potY - potR * 0.6) {
            scale(1, 0.32, 0, 0) {
              circle(0, 0, potR * 0.85, fill: #3a3a48)
              circle(0, 0, potR * 0.7, fill: #9af08a)
            }
          }
          // the fletching bench where the desk was: shafts, feathers, a knife
          rect(deskX - 2, deskY - 6 * mpx, deskW + 4, deskH + 6 * mpx + 4, fill: #45743a)
          rect(deskX + 2, deskY + deskH + 1, deskW, 3, fill: alpha(#000000, 0.35))
          rect(deskX + mpx, deskY + 3 * mpx, 1.5 * mpx, deskH - 3 * mpx, fill: #4a3020)
          rect(deskX + deskW - 2.5 * mpx, deskY + 3 * mpx, 1.5 * mpx, deskH - 3 * mpx, fill: #4a3020)
          rect(deskX, deskY, deskW, 3.5 * mpx, radius: 1, fill: #8a5a32)
          rect(deskX, deskY, deskW, mpx, fill: #a87040)
          for k in range(5) {
            line(deskX + 14 * mpx, deskY - (0.5 + k * 0.7) * mpx, deskX + 25 * mpx, deskY - (1.5 + k * 0.4) * mpx, stroke: #c8a060, width: 1.2)
          }
          for k in range(3) {
            path([[deskX + (13 + k * 0.6) * mpx, deskY - (0.4 + k * 0.9) * mpx], [deskX + (11 + k * 0.6) * mpx, deskY - (1.6 + k * 0.9) * mpx], [deskX + (14.5 + k * 0.6) * mpx, deskY - (1.2 + k * 0.9) * mpx]], closed: true, fill: [#e8e0d0, #c83a3a, #8ae0ff][k])
          }
          line(deskX + 26 * mpx, deskY - 0.5 * mpx, deskX + 27.5 * mpx, deskY - 3 * mpx, stroke: #c8c8d0, width: 1.5)
          rect(deskX + 5 * mpx, deskY - 2 * mpx, 6 * mpx, 2 * mpx, radius: 1, fill: #6a4226)
          rect(deskX + 5 * mpx, deskY - 2.6 * mpx, 6 * mpx, mpx * 0.6, fill: #8a5a32)
          sprite(book, deskX + 5 * mpx, deskY - 6 * mpx, mpx * 0.8, palette: {k: #1a0e08, P: #f4ecd0, l: #8a7a60, B: #2a6a3a})
          // the orchard: three trees, each by how grown it is
          for k in range(3) {
            let g = treeG[k]
            let tx3 = treeXs[k]
            translate(tx3, treeBase) {
              scale(1, 0.35, 0, 0) {
                circle(0, 0, 7 * mpx, fill: #5a3a22)
                circle(0, -mpx, 5 * mpx, fill: #6a4a2a)
              }
            }
            let th = (3 + 13 * g) * mpx
            rect(tx3 - (0.5 + g) * mpx, treeBase - th, (1 + 2 * g) * mpx, th, fill: #6a4226)
            let cr = (2.5 + 6.5 * g) * mpx
            circle(tx3, treeBase - th - cr * 0.4, cr, fill: g >= 1 ? #3a8a3a : #4a9a42)
            circle(tx3 - cr * 0.45, treeBase - th, cr * 0.7, fill: g >= 1 ? #2e7a32 : #3e8a3a)
            circle(tx3 + cr * 0.45, treeBase - th, cr * 0.7, fill: g >= 1 ? #2e7a32 : #3e8a3a)
            if g >= 1 {
              // straight young shoots, ready to be cut for shafts
              for m in range(5) {
                let sa = rad(m * 72 + k * 20)
                line(tx3 + cos(sa) * cr * 0.6, treeBase - th - cr * 0.3 + sin(sa) * cr * 0.5, tx3 + cos(sa) * cr * 0.6, treeBase - th - cr * 0.3 + sin(sa) * cr * 0.5 - 3 * mpx, stroke: #e8c060, width: 1.5)
              }
            }
          }
          if wardenReady {
            // the World Tree, sprung up in the middle, golden
            rect(rugCX - 2 * mpx, treeBase - 30 * mpx, 4 * mpx, 26 * mpx, fill: #8a6a3a)
            circle(rugCX, treeBase - 32 * mpx, 12 * mpx, fill: #c8e070)
            circle(rugCX - 7 * mpx, treeBase - 27 * mpx, 8 * mpx, fill: #b8d860)
            circle(rugCX + 7 * mpx, treeBase - 27 * mpx, 8 * mpx, fill: #b8d860)
          }
          // the bed is a hammock between two posts
          let hmx = bedCX - sprH / 2 - 8
          let hmy = bedCY - sprW * 0.36 - 9 * mpx
          rect(hmx - 4, hmy - 4, sprH + 24, sprW * 0.72 + 9 * mpx + 12, fill: #3e6e32)
          rect(hmx, hmy, 2 * mpx, sprW * 0.72 + 9 * mpx, fill: #5a3a22)
          rect(hmx + sprH + 12, hmy, 2 * mpx, sprW * 0.72 + 9 * mpx, fill: #5a3a22)
          path([[hmx + 2 * mpx, hmy + 6 * mpx], [hmx + sprH * 0.5 + 6, hmy + sprW * 0.6 + 6 * mpx], [hmx + sprH + 12, hmy + 6 * mpx], [hmx + sprH * 0.5 + 6, hmy + sprW * 0.35 + 6 * mpx]], closed: true, fill: #c8a870)
          for k in range(4) {
            line(hmx + 2 * mpx + k * (sprH + 4) / 4, hmy + 6 * mpx + k * 2, hmx + 2 * mpx + k * (sprH + 4) / 4 + 6, hmy + sprW * 0.4 + 6 * mpx, stroke: #a84a3a, width: 1)
          }
        }
''')

# ---- the moving layer: a leafy frame for the window, no candles, no bottles; the stones ------
rep('''        rect(winX - mpx * 0.5, winY - winR, mpx, winR * 2, fill: #2e2638)
        rect(winX - winR, winY - mpx * 0.5, winR * 2, mpx, fill: #2e2638)
        circle(winX, winY, winR, stroke: #2e2638, width: mpx)
        rect(winX - winR - 2 * mpx, winY + winR + 1.5 * mpx, winR * 2 + 4 * mpx, 1.5 * mpx, fill: #7a7088)''', '''        if isArcher {
          // a gap in the leaves, ringed with them
          for k in range(14) {
            let la = rad(k * 360 / 14)
            circle(winX + cos(la) * winR * 1.05, winY + sin(la) * winR * 1.05, 2.6 * mpx, fill: k % 2 == 0 ? #2e6a2a : #3e8a3a)
          }
        } else {
        rect(winX - mpx * 0.5, winY - winR, mpx, winR * 2, fill: #2e2638)
        rect(winX - winR, winY - mpx * 0.5, winR * 2, mpx, fill: #2e2638)
        circle(winX, winY, winR, stroke: #2e2638, width: mpx)
        rect(winX - winR - 2 * mpx, winY + winR + 1.5 * mpx, winR * 2 + 4 * mpx, 1.5 * mpx, fill: #7a7088)
        }''')
rep('''        for sb in shelfBottles {''', '''        for sb in (isArcher ? [] : shelfBottles) {''')
rep('''        for c in [[hX + hW - 3.25 * mpx, mY - 4 * mpx], [deskX + deskW - 3.75 * mpx, deskY - 4 * mpx]] {''',
    '''        for c in (isArcher ? [] : [[hX + hW - 3.25 * mpx, mY - 4 * mpx], [deskX + deskW - 3.75 * mpx, deskY - 4 * mpx]]) {''')
rep('''      if behindDesk {''', '''      if behindDesk && !isArcher {''')
rep('''      sprite(altar, altarX, altarY, cpx, palette: {k: #140e10, S: #8a8070, s: #5e5648, z: #3a342c})''', '''      sprite(altar, altarX, altarY, cpx, palette: {k: #140e10, S: #8a8070, s: #5e5648, z: #3a342c})
      if isArcher && roomy && mode != "adventure" {
        // the shrine's element stones: lit for each he holds; tap one to fletch its arrows
        for k in range(4) {
          let el = elIds[k]
          let n = get(stones, el, 0)
          let sx4 = stoneXs[k]
          let ec = elCol[el]
          if n > 0 {
            circle(sx4, stoneY, 6 * mpx, fill: radial(sx4, stoneY, 6 * mpx, [alpha(ec, 0.35 + 0.15 * sin(Tq * 2 + k)), alpha(ec, 0)]))
          }
          rect(sx4 - 2.5 * mpx, stoneY + 1.5 * mpx, 5 * mpx, 2 * mpx, radius: 1, fill: #5e5648)
          path([[sx4, stoneY - 3.5 * mpx], [sx4 + 2.2 * mpx, stoneY], [sx4, stoneY + 1.8 * mpx], [sx4 - 2.2 * mpx, stoneY]], closed: true, fill: n > 0 ? ec : alpha(ec, 0.25))
          text("${n}", sx4, stoneY + 6.5 * mpx, size: 9, color: n > 0 ? #f8f8ff : #8a90b8, align: center, font: pixfont)
        }
        // ripe trees glint, and the World Tree glows when it's time
        for k in range(3) {
          if treeG[k] >= 1 && floor(Tq * 2 + k) % 3 == 0 {
            rect(treeXs[k] + 3 * mpx, treeBase - 22 * mpx, 2, 2, fill: #fff8c0)
          }
        }
        if wardenReady {
          circle(rugCX, treeBase - 30 * mpx, 22 * mpx, fill: radial(rugCX, treeBase - 30 * mpx, 22 * mpx, [alpha(#fff8a0, 0.3 + 0.15 * sin(Tq * 2)), alpha(#fff8a0, 0)]))
        }
      }''')

# ---- the rebirth: a flash of light, leaves, and the word --------------------------------------
rep('''      if T >= room.at && T - room.at < 0.5 {''', '''      if T >= rebirthAt && T - rebirthAt < 5 {
        let rbt = T - rebirthAt
        rect(0, 0, width, sceneH, fill: alpha(#fff8e0, rbt < 1 ? 1 - rbt * 0.6 : max(0, 0.4 - (rbt - 1) * 0.12)))
        for k in range(24) {
          let lp = (rbt * 0.35 + hash(k, 630)) % 1
          let lx = W * hash(k, 631) + sin(rbt * 2 + k) * 20
          circle(lx, lp * sceneH, 3 + hash(k, 632) * 3, fill: alpha(k % 3 == 0 ? #ffd060 : #5ad88a, 0.9))
        }
        if rbt > 0.6 {
          text(str.reborn, W / 2, sceneH * 0.4, size: 34, color: alpha(#2a4a1a, min(1, (rbt - 0.6) * 2)), align: center, font: pixfont)
          text(str.rebornSub, W / 2, sceneH * 0.4 + 30, size: 16, color: alpha(#3a6a2a, min(1, (rbt - 0.9) * 2)), align: center, font: pixfont)
        }
      }
      if T >= room.at && T - room.at < 0.5 {''')

# ---- taps at home: the World Tree, the trees, the bench, the stones ------------------------------
rep('''      } else if roomy && (mode == "free" || mode == "go") && x >= trapX - 4 && x <= trapX + trapW + 4 && y >= trapY - 4 && y <= trapY + trapH + 4 {''', '''      } else if roomy && isArcher && (mode == "free" || mode == "go") && wardenReady && pow(x - rugCX, 2) + pow(y - (treeBase - 28 * mpx), 2) < pow(16 * mpx, 2) {
        // the World Tree: he becomes its Warden
        owned = owned + ["warden"]
        job = "warden"
        if indexOf(atro, "warden") < 0 { atro = atro + ["warden"] }
        castAt = T
        say = {at: T, text: str.wardenWon, color: #b8ffcf}
        haptic()
      } else if roomy && isArcher && (mode == "free" || mode == "go") && any(range(3), k => abs(x - treeXs[k]) < 9 * mpx && y >= treeBase - 26 * mpx && y <= treeBase + 3 * mpx) {
        // a tree: cut its shoots for wood when it's grown, then it grows again
        let tk = range(3).filter(k => abs(x - treeXs[k]) < 9 * mpx)[0]
        go = {at: T, fx: mageX, fy: mageY, tx: clamp(treeXs[tk] - sprW * 1.1, x0, x1), ty: clamp(treeBase - sprH, y0, y1), hold: 1.5}
        if len(grove) < 3 {
          grove = [nowS, nowS, nowS]
        } else if treeG[tk] >= 1 {
          wood = wood + 2
          grove = range(3).map(j => j == tk ? nowS : grove[j])
          stats = set(stats, "wood", get(stats, "wood", 0) + 1)
          say = {at: T + 1, text: str.woodGot, color: #e8c060}
          haptic()
        } else {
          say = {at: T, text: str.treeGrowing(floor(treeG[tk] * 100)), color: #a4e8a4}
        }
      } else if roomy && isArcher && (mode == "free" || mode == "go") && x >= deskX + 12 * mpx && x <= deskX + deskW + 4 && y >= deskY - 6 * mpx && y <= deskY + deskH {
        // the fletching bench: a piece of wood makes five arrows
        go = {at: T, fx: mageX, fy: mageY, tx: readX, ty: readY, hold: 2.5}
        if wood <= 0 {
          say = {at: T, text: str.noWood, color: #c4ccf4}
        } else if arrows >= quiverCap {
          say = {at: T, text: str.quiverFull, color: #c4ccf4}
        } else {
          let nA = min(5, quiverCap - arrows)
          wood = wood - 1
          arrows = arrows + nA
          stats = set(stats, "fletch", get(stats, "fletch", 0) + nA)
          say = {at: T + 1.5, text: str.fletched(nA), color: #e8c060}
          haptic()
        }
      } else if roomy && isArcher && mode != "adventure" && any(range(4), k => abs(x - stoneXs[k]) < 4 * mpx && abs(y - stoneY) < 6 * mpx) {
        // a stone on the shrine: a stone and a piece of wood make five arrows of its element
        let el = elIds[range(4).filter(k => abs(x - stoneXs[k]) < 4 * mpx)[0]]
        if get(stones, el, 0) <= 0 {
          say = {at: T, text: str.needStone(elName[el]), color: #c4ccf4}
        } else if wood <= 0 {
          say = {at: T, text: str.noWood, color: #c4ccf4}
        } else if get(earr, el, 0) >= 20 {
          say = {at: T, text: str.quiverFull, color: #c4ccf4}
        } else {
          stones = set(stones, el, get(stones, el, 0) - 1)
          wood = wood - 1
          earr = set(earr, el, min(20, get(earr, el, 0) + 5))
          stats = set(stats, "fletch", get(stats, "fletch", 0) + 5)
          castAt = T
          say = {at: T, text: str.elFletched(elName[el]), color: elCol[el]}
          haptic()
        }
      } else if roomy && (mode == "free" || mode == "go") && x >= trapX - 4 && x <= trapX + trapW + 4 && y >= trapY - 4 && y <= trapY + trapH + 4 {''')

# ---- the Warden's arrows come back on their own; the archer's practice costs no arrows --------------
rep('''  every 30s {
''', '''  every 30s {
    if job == "warden" && mode != "adventure" && arrows < quiverCap && random() < 0.5 {
      arrows = arrows + 1
    }
''')
# the cellar's chest: a stone for the archer, sometimes
rep('''            if random() < 0.3 {
              herbs = herbs + 2
              say = {at: T + 1, text: str.cellarHerbs, color: #a4e8a4}''', '''            if isArcher && random() < 0.4 {
              let se = elIds[floor(random() * 4)]
              stones = set(stones, se, min(9, get(stones, se, 0) + 1))
              say = {at: T + 1, text: str.stoneGot(elName[se]), color: elCol[se]}
            } else if random() < 0.3 {
              herbs = herbs + 2
              say = {at: T + 1, text: str.cellarHerbs, color: #a4e8a4}''')
rep('''            if mpNow >= fireCost {
              let trained''', '''            if isArcher || mpNow >= fireCost {
              let trained''')
rep('''              mp = mpNow - fireCost
              shot = {at: T, tx: dumCX, ty: dumCY, crit: random() < 0.15}''', '''              if !isArcher { mp = mpNow - fireCost }
              shot = {at: T, tx: dumCX, ty: dumCY, crit: random() < 0.15, el: isArcher ? "plain" : ""}''')

# a pinned clock for previews (D is {} in the shipped file)
rep('''  let T = time + (D.t ?? 0)''', '''  let T = D.T ?? time + (D.t ?? 0)''')

open(p, 'w').write(s)
print("ok")
