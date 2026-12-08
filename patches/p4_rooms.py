import sys, re
p = sys.argv[1]
s = open(p).read()

def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        raise SystemExit(f"anchor count {c} != {n}: {old[:80]!r}")
    s = s.replace(old, new)

# ---- strings ---------------------------------------------------------------
rep('''      doingPotter: "pottering about his lair"
''', '''      doingPotter: "pottering about his lair"
      doingCellar: "down in the cellar"
      doingRoof: "up on the roof"
      phoenixUp: "Phoenix Down!"
      phoenixMade: "a Phoenix Down!"
      phoenixHave: "one's enough to carry"
      needHerbs: "it takes 4 herbs"
      trainXp: "+1 XP"
      trainDone: "good practice!"
      cellarHerbs: "+2 herbs"
      chestEmpty: "nothing more today"
      wish: "a wish! MP full, +20 G"
      tooBright: "too bright for stars"
      cloudy: "clouds in the way…"
      seenStars: "seen tonight's stars"
      newStar: "a new star! +15 XP"
      skyRain: "rain on the tiles…"
      skySnow: "snow on the roof!"
      skyNight: "so many stars"
      skyDay: "what a view"
      recPhoenix: "Phoenix Down"
''')

# ---- state ---------------------------------------------------------------------
rep('''  state dgPick = "" persist
''', '''  state dgPick = "" persist
  // The other rooms: which he's in ("cellar", "roof" or "") and until when,
  // his walk about it, and what he's busy with there
  state room = {id: "", at: -100, until: -100}
  state rw = {at: -100, fx: 0, fy: 0, tx: 0, ty: 0}
  state rAct = {k: "", at: -100}
  // a Phoenix Down from the cellar: out of hearts, he's up again with two
  state phoenix = 0 persist
  // the day the cellar's chest was last searched, the night the stars were
  state cellarDay = "" persist
  state starNight = "" persist
  state wishAt = -1
''')

# ---- geometry: the trapdoor, the cellar, the roof ---------------------------------
rep('''  let brewX = clamp(hX - sprW * 0.6, x0, x1)
  let brewY = y0
''', '''  let brewX = clamp(hX - sprW * 0.6, x0, x1)
  let brewY = y0
  // ---- the other rooms: a cellar under a trapdoor, the roof up past the window
  // the trapdoor in the lair's floor, east of the rug
  let trapW = 18 * mpx
  let trapH = 12 * mpx
  let trapX = floor(fx + lairW * 0.66 - trapW / 2)
  let trapY = floor(topW + floorH * 0.42)
  let trapSX = clamp(trapX + trapW / 2 - sprW / 2, x0, x1)
  let trapSY = clamp(trapY + trapH - sprH, y0, y1)
  // in a room the floor is his from wall to wall
  let rx1 = max(x0, W - wall - sprW - 4)
  // the cellar: stairs up in the north-west corner, a table for alchemy
  // against the back wall, a training dummy, an old chest in the corner
  let stW = 26 * mpx
  let tblW = 34 * mpx
  let tblX = floor(fx + floorW * 0.36)
  let tblY = topW + 2 * mpx
  let tblH = 12 * mpx
  let tblSX = clamp(tblX + tblW / 2 - sprW / 2, x0, rx1)
  let tblSY = clamp(tblY + tblH + 4 * mpx - sprH, y0, y1)
  let dumX = floor(fx + floorW * 0.8)
  let dumY = floor(topW + floorH * 0.3)
  let dumCX = dumX + 7 * mpx
  let dumCY = dumY + 11 * mpx
  let ochX = fx + 6 * mpx
  let ochY = sceneH - wall - 24
  let ochSX = clamp(ochX + 30, x0, rx1)
  let ochSY = clamp(ochY + 20 - sprH, y0, y1)
  // the roof: the sky over a parapet, a telescope, a table with a star
  // chart, and the hatch back down
  let tsX = floor(fx + floorW * 0.74)
  let tsY = topW + 2 * mpx
  let tsSX = clamp(tsX - sprW - 2 * mpx, x0, rx1)
  let tsSY = clamp(tsY + 22 * mpx - sprH, y0, y1)
  let scW = 30 * mpx
  let scX = floor(fx + floorW * 0.36)
  let scY = floor(topW + floorH * 0.32)
  let hatchW = 18 * mpx
  let hatchX = fx + 8 * mpx
  let hatchY = sceneH - wall - 16 * mpx
  let nightSky = hour >= 19 || hour < 6
  let clearSky = !rainy && !snowy
  // a night runs from one evening to the next morning
  let starKey = fmtTime(nowS - 43200, "yyyy-MM-dd")
  let obsTop = nightSky ? #060a26 : hour < 8 ? #d88a6a : hour >= 17 ? #b8605a : rainy || snowy ? #6a7890 : #3a88e0
  let obsBot = nightSky ? #1e2a5a : hour < 8 ? #f8d08a : hour >= 17 ? #f0a060 : rainy || snowy ? #a4aebe : #b8e0ff
  // a shooting star every 18 s on a clear night, 1.6 s across the sky
  let starN = floor(T / 18)
  let starK = (T - starN * 18) / 1.6
  let starOn = nightSky && clearSky && starK < 1
  let starX = W * (0.3 + 0.6 * hash(starN, 401)) - starK * W * 0.25
  let starY = topW * (0.12 + 0.3 * hash(starN, 402)) + starK * topW * 0.3
''')

# ---- the mode: in a room, unless the calendar calls ------------------------------
rep('''  let mode = D.mode ?? (advPhase != "" ? advPhase : inGo ? "go" :''',
    '''  let roomId = D.room ?? room.id
  let inRoom = roomy && roomId != "" && (D.room != null || T >= room.at && T < room.until) && !(firstMin || live || soon) && advPhase == ""
  let rwD = sqrt(pow(rw.tx - rw.fx, 2) + pow(rw.ty - rw.fy, 2))
  let rwK = clamp((T - rw.at) / max(rwD / 70, 0.01), 0, 1)
  let roomPX = D.room != null ? x0 + spanX * 0.45 : lerp(rw.fx, rw.tx, rwK)
  let roomPY = D.room != null ? y0 + spanY * 0.5 : lerp(rw.fy, rw.ty, rwK)
  let mode = D.mode ?? (advPhase != "" ? advPhase : inRoom ? "room" : inGo ? "go" :''')
rep('''  let mageX = mode == "leave" ?''', '''  let mageX = mode == "room" ? roomPX : mode == "leave" ?''')
rep('''  let mageY = mode == "leave" ?''', '''  let mageY = mode == "room" ? roomPY : mode == "leave" ?''')
rep('''  let walkDX = mode == "leave" ?''', '''  let walkDX = mode == "room" ? rw.tx - rw.fx : mode == "leave" ?''')
rep('''  let walkDY = mode == "leave" ?''', '''  let walkDY = mode == "room" ? rw.ty - rw.fy : mode == "leave" ?''')
rep('''  let walking = mode == "leave" ?''', '''  let walking = mode == "room" ? rwK < 1 && rwD > 2 : mode == "leave" ?''')
rep('''  let foeHere = (fv.adv == true) == (mode == "adventure")''', '''  let foeHere = (fv.adv == true) == (mode == "adventure") && mode != "room"''')
rep('''  let doingText = mode == "leave" ?''', '''  let inCellar = mode == "room" && roomId == "cellar"
  let doingText = mode == "room" ? (roomId == "cellar" ? str.doingCellar : str.doingRoof) : mode == "leave" ?''')
rep('''walking ? (abs(walkDX) >= abs(walkDY) ? (step == 0 ? "sideA" : "sideB") : "front") : sitting ?''',
    '''walking ? (abs(walkDX) >= abs(walkDY) ? (step == 0 ? "sideA" : "sideB") : "front") : mode == "room" && rAct.k == "craft" && T >= rAct.at && T - rAct.at < 3 ? (floor(T * 3) % 2 == 0 ? "sideB" : "sideA") : mode == "room" && rAct.k == "look" && T >= rAct.at && T - rAct.at < 4 ? "sideA" : sitting ?''')
rep('''  let flip = walking ? walkDX < 0 : mode == "adventure" ?''', '''  let flip = walking ? walkDX < 0 : mode == "room" ? T - sv.at < 2 && sv.at <= T && sv.tx < mageX + sprW / 2 : mode == "adventure" ?''')

# ---- going through: he walks to the trapdoor or the window, then he's there --------
rep('''  on level { if value > old { lvlUpAt = T } }''', '''  on level { if value > old { lvlUpAt = T } }
  when mode == "go" && (go.enter ?? "") != "" && gPhase >= 1 {
    let cel = go.enter == "cellar"
    let ex = cel ? fx + 2 * mpx : clamp(hatchX + hatchW / 2 - sprW / 2, x0, rx1)
    let ey = cel ? y0 : clamp(hatchY + 6 * mpx - sprH, y0, y1)
    room = {id: go.enter, at: T, until: T + 300}
    rw = {at: T, fx: ex, fy: ey, tx: clamp(ex + 16 * mpx, x0, rx1), ty: clamp(ey + (cel ? 12 : -8) * mpx, y0, y1)}
    go = merge(go, {enter: "", hold: 0})
  }''')

# ---- a Phoenix Down when he'd faint ----------------------------------------------------
pat = re.compile(r'(?P<i> +)if adv\.hp <= 0 && !adv\.fainted \{\n')
n0 = len(pat.findall(s))
if n0 != 3:
    raise SystemExit(f"faint sites {n0}")
s = pat.sub(lambda m: f'''{m['i']}if adv.hp <= 0 && !adv.fainted && phoenix > 0 {{
{m['i']}  phoenix = phoenix - 1
{m['i']}  adv = merge(adv, {{hp: 2}})
{m['i']}  say = {{at: T, text: str.phoenixUp, color: #ffb060}}
{m['i']}}} else if adv.hp <= 0 && !adv.fainted {{
''', s)
rep('''      text(str.times(ethers), fx + 13, 33, size: 11, color: ethers > 0 ? #f8f8ff : #8a90b8, align: start, font: pixfont)''',
    '''      text(str.times(ethers), fx + 13, 33, size: 11, color: ethers > 0 ? #f8f8ff : #8a90b8, align: start, font: pixfont)
      if phoenix > 0 {
        // his Phoenix Down, a feather
        path([[fx + 34, 39], [fx + 40, 25], [fx + 43, 29]], closed: true, fill: #ff8a3a)
        path([[fx + 36, 37], [fx + 43, 27], [fx + 45, 33]], closed: true, fill: #ffd060)
      }''')
rep('''[str.recEthers, str.etherCount(ethers)]]''', '''[str.recEthers, str.etherCount(ethers)], [str.recPhoenix, "${phoenix}/1"]]''')

# ---- the still layer: a room's walls and furniture, or the lair's trapdoor ---------
rep('''      if mode != "adventure" {
      // floor: mortar, then each stone with a lit top and left edge''', '''      if mode == "room" {
      rect(0, 0, width, sceneH, fill: #120e12)
      if roomId == "cellar" {
        // the cellar: stone flags, rough walls
        clip(fx, fy, floorW, floorH) {
          for i in range(cols * rowsN) {
            let c = i % cols
            let r = floor(i / cols)
            rect(fx + c * tile + 1, fy + r * tile + 1, tile - 1, tile - 1, fill: mix(#36302e, #443c38, hash(c, r + 200)))
            rect(fx + c * tile + 1, fy + r * tile + 1, tile - 1, 1, fill: alpha(#ffffff, 0.08))
          }
        }
        rect(0, 0, W, topW, fill: #2a2228)
        for r in range(floor((topW - 4) / 12)) {
          let by0 = 4 + r * 12
          rect(0, by0 + 11, W, 1, fill: alpha(#000000, 0.5))
          for i in range(floor(W / 28) + 2) {
            rect(i * 28 - (r % 2) * 14, by0, 1, 11, fill: alpha(#000000, 0.5))
          }
        }
        rect(0, topW - 2, W, 2, fill: alpha(#000000, 0.5))
        rect(fx, topW, floorW, 12, fill: linear(0, topW, 0, topW + 12, [alpha(#000000, 0.5), alpha(#000000, 0)]))
        rect(0, 0, wall, sceneH, fill: #16101e)
        rect(W - wall, 0, wall, sceneH, fill: #16101e)
        rect(0, sceneH - wall, W, wall, fill: #16101e)
        // the stairs up to the lair
        let sh2 = (topW + 8 * mpx) / 5
        for k in range(5) {
          rect(fx, k * sh2, stW, sh2, fill: mix(#6a6260, #3a3432, k / 4))
          rect(fx, k * sh2, stW, 2, fill: alpha(#ffffff, 0.15))
        }
        rect(fx + stW, 0, 2 * mpx, topW + 8 * mpx, fill: #1a1418)
        // barrels along the back wall
        for k in range(3) {
          let bx = W - wall - (k + 1) * 16 * mpx
          let by = topW - 14 * mpx + (k % 2) * 3 * mpx
          rect(bx + 2, by + 2, 14 * mpx, 18 * mpx, radius: 3 * mpx, fill: alpha(#000000, 0.4))
          rect(bx, by, 14 * mpx, 18 * mpx, radius: 3 * mpx, fill: #6a4226)
          rect(bx, by + 4 * mpx, 14 * mpx, 1.2 * mpx, fill: #3a2a1e)
          rect(bx, by + 13 * mpx, 14 * mpx, 1.2 * mpx, fill: #3a2a1e)
          rect(bx + 2 * mpx, by, 2 * mpx, 18 * mpx, fill: alpha(#ffffff, 0.08))
        }
        // the alchemy table: flasks, an open book
        rect(tblX + 2, tblY + tblH + 1, tblW, 3, fill: alpha(#000000, 0.4))
        rect(tblX + mpx, tblY + 4 * mpx, 1.5 * mpx, tblH - 3 * mpx, fill: #3a2414)
        rect(tblX + tblW - 2.5 * mpx, tblY + 4 * mpx, 1.5 * mpx, tblH - 3 * mpx, fill: #3a2414)
        rect(tblX, tblY, tblW, 4 * mpx, radius: 1, fill: #6a4226)
        rect(tblX, tblY, tblW, mpx, fill: #8a5a32)
        for k in range(3) {
          let fx2 = tblX + 5 * mpx + k * 6 * mpx
          rect(fx2 - 0.6 * mpx, tblY - 6 * mpx, 1.2 * mpx, 3 * mpx, fill: alpha(#d8e8f0, 0.8))
          circle(fx2, tblY - 1.5 * mpx, 2.2 * mpx, fill: [#ff6ab0, #7af0ff, #b0ff6a][k])
        }
        sprite(book, tblX + tblW - 12 * mpx, tblY - 4 * mpx, mpx * 0.8, palette: {k: #1a0e08, P: #f4ecd0, l: #8a7a60, B: #2a4a8a})
        // the old chest
        sprite(cellarDay == today ? chestOpen : chestShut, ochX, ochY, 2, palette: {k: #1a0e08, B: #6a4a2a, b: #4a301a, y: #a89050, c: #fff0a0, C: #ffd040})
      } else {
        // the roof: the sky, the hills far off, the parapet, slates
        rect(0, 0, W, topW + 6 * mpx, fill: linear(0, 0, 0, topW + 6 * mpx, [obsTop, obsBot]))
        if nightSky {
          for k in range(40) {
            rect(floor(hash(k, 410) * W), floor(hash(k, 411) * topW * 0.85), hash(k, 412) < 0.2 ? 2 : 1, hash(k, 412) < 0.2 ? 2 : 1, fill: alpha(#ffffff, 0.35 + 0.5 * hash(k, 413)))
          }
          circle(W * 0.16, topW * 0.3, 7 * mpx, fill: #f4f0d0)
          circle(W * 0.16 + 2.5 * mpx, topW * 0.3 - 1.5 * mpx, 6 * mpx, fill: obsTop)
        } else if clearSky {
          circle(W * 0.16, topW * 0.32, 14 * mpx, fill: radial(W * 0.16, topW * 0.32, 14 * mpx, [alpha(#fff6c8, 0.6), alpha(#fff6c8, 0)]))
          circle(W * 0.16, topW * 0.32, 6 * mpx, fill: #fff6c8)
        }
        path([[0, topW], [0, topW * 0.8], [W * 0.15, topW * 0.66], [W * 0.32, topW * 0.78], [W * 0.5, topW * 0.62], [W * 0.7, topW * 0.76], [W * 0.85, topW * 0.64], [W, topW * 0.74], [W, topW]], closed: true, fill: nightSky ? #10142e : #4a5a7a)
        let slH = 6 * mpx
        for r in range(ceil(floorH / slH)) {
          rect(fx, fy + r * slH, floorW, slH - 1, fill: mix(#3e3e4e, #4a4a5c, hash(r, 420)))
          for c in range(ceil(floorW / (10 * mpx)) + 1) {
            rect(fx + c * 10 * mpx - (r % 2) * 5 * mpx, fy + r * slH, 1, slH - 1, fill: alpha(#000000, 0.35))
          }
        }
        rect(0, topW - 4 * mpx, W, 6 * mpx, fill: #5a5262)
        for i in range(floor(W / (12 * mpx)) + 1) {
          rect(i * 12 * mpx, topW - 9 * mpx, 6 * mpx, 5 * mpx, fill: #5a5262)
          rect(i * 12 * mpx, topW - 9 * mpx, 6 * mpx, mpx, fill: #7a7284)
        }
        rect(0, topW - 4 * mpx, W, mpx, fill: #7a7284)
        rect(0, topW + 2 * mpx, W, 2, fill: alpha(#000000, 0.4))
        rect(0, topW, wall, sceneH, fill: #2a2434)
        rect(W - wall, topW, wall, sceneH, fill: #2a2434)
        rect(0, sceneH - wall, W, wall, fill: #2a2434)
        // the table with the star chart
        rect(scX + 2, scY + 10 * mpx + 1, scW, 3, fill: alpha(#000000, 0.4))
        rect(scX + mpx, scY + 4 * mpx, 1.5 * mpx, 7 * mpx, fill: #3a2414)
        rect(scX + scW - 2.5 * mpx, scY + 4 * mpx, 1.5 * mpx, 7 * mpx, fill: #3a2414)
        rect(scX, scY, scW, 6 * mpx, radius: 1, fill: #6a4226)
        rect(scX + 2 * mpx, scY - mpx, scW - 4 * mpx, 6 * mpx, fill: #e8dcb8)
        path([[scX + 5 * mpx, scY + 3 * mpx], [scX + 10 * mpx, scY + mpx], [scX + 15 * mpx, scY + 3.5 * mpx], [scX + 21 * mpx, scY + 0.5 * mpx]], stroke: #3a4a8a, width: 1)
        for q in [[5, 3], [10, 1], [15, 3.5], [21, 0.5]] {
          circle(scX + q[0] * mpx, scY + q[1] * mpx, 0.8 * mpx, fill: #2a3a7a)
        }
        // the telescope on its tripod, aimed at the sky
        let tpx = tsX + 6 * mpx
        let tpy = tsY + 8 * mpx
        line(tpx, tpy, tsX, tsY + 20 * mpx, stroke: #3a2a1e, width: mpx)
        line(tpx, tpy, tsX + 12 * mpx, tsY + 20 * mpx, stroke: #3a2a1e, width: mpx)
        line(tpx, tpy, tpx, tsY + 21 * mpx, stroke: #2a1e14, width: mpx)
        translate(tpx, tpy) {
          rotate(-35, 0, 0) {
            rect(-6 * mpx, -2.2 * mpx, 24 * mpx, 4.4 * mpx, radius: mpx, fill: #c8a040)
            rect(-6 * mpx, -2.2 * mpx, 24 * mpx, mpx, fill: #f0d070)
            rect(15 * mpx, -2.8 * mpx, 4 * mpx, 5.6 * mpx, radius: mpx, fill: #a8822a)
            rect(-8 * mpx, -1.4 * mpx, 2 * mpx, 2.8 * mpx, fill: #3a2a1e)
          }
        }
        // the hatch back down
        rect(hatchX + 2, hatchY + 2, hatchW, 12 * mpx, fill: alpha(#000000, 0.4))
        rect(hatchX, hatchY, hatchW, 12 * mpx, radius: 1, fill: #5a3a22)
        for k in range(3) {
          rect(hatchX, hatchY + k * 4 * mpx, hatchW, 1, fill: #2a1a10)
        }
        circle(hatchX + hatchW * 0.75, hatchY + 6 * mpx, 1.6 * mpx, stroke: #c8a060, width: 1.2)
      }
      } else if mode != "adventure" {
      // floor: mortar, then each stone with a lit top and left edge''')
rep('''        // his Ethers, on their rack beside the hearth
        rect(ethX0 + 2,''', '''        // the trapdoor down to the cellar
        rect(trapX + 2, trapY + 2, trapW, trapH, fill: alpha(#000000, 0.4))
        rect(trapX, trapY, trapW, trapH, radius: 1, fill: #4a3020)
        for k in range(3) {
          rect(trapX, trapY + k * trapH / 3, trapW, 1, fill: #2a1a10)
        }
        rect(trapX, trapY, trapW, mpx * 0.8, fill: #6a4a30)
        circle(trapX + trapW * 0.78, trapY + trapH / 2, 1.6 * mpx, stroke: #c8a060, width: 1.2)

        // his Ethers, on their rack beside the hearth
        rect(ethX0 + 2,''')

# ---- the moving layer: what moves in a room; the lair's only in the lair -------------
rep('''      if mode != "adventure" {
      // The floor, the walls and the furniture are the Canvas under this
      // one; here is only what moves on them.''', '''      if mode != "adventure" {
      if mode == "room" {
        if roomId == "cellar" {
          // the lamp swaying on its chain, and its light
          let lsw = sin(Tq * 1.2) * 3 * mpx
          let lx0 = fx + floorW * 0.58
          let lx = lx0 + lsw
          let ly = topW * 0.55
          line(lx0, 0, lx, ly - 3 * mpx, stroke: #4a4450, width: 1)
          circle(lx, ly + 20, 130, fill: radial(lx, ly + 20, 130, [alpha(#ffc060, 0.22 + 0.04 * sin(Tq * 7)), alpha(#ffc060, 0)]))
          rect(lx - 2.5 * mpx, ly - 3 * mpx, 5 * mpx, 6 * mpx, radius: mpx, fill: #3a3440)
          rect(lx - 1.5 * mpx, ly - 2 * mpx, 3 * mpx, 4 * mpx, fill: #ffd080)
          // the lair's light down the stairs
          path([[fx, 0], [fx + stW, 0], [fx + stW + 10 * mpx, topW + 8 * mpx], [fx, topW + 8 * mpx]], closed: true, fill: linear(0, 0, 0, topW + 8 * mpx, [alpha(#ffe0a0, 0.25), alpha(#ffe0a0, 0)]))
          // bubbles in the flasks
          for k in range(3) {
            let bp = (Tq * 0.8 + hash(k, 430)) % 1
            circle(tblX + 5 * mpx + k * 6 * mpx, tblY - 2 * mpx - bp * 4 * mpx, 0.6 * mpx, fill: alpha(#ffffff, 1 - bp))
          }
          // the training dummy, rocked by each Fire
          let dk2 = T >= sv.at + 0.6 && T - sv.at < 1.6 ? sin((T - sv.at - 0.6) * 14) * (1.6 - (T - sv.at)) * 10 : 0
          translate(dumX + 7 * mpx, dumY + 30 * mpx) {
            scale(1, 0.3, 0, 0) {
              circle(0, 0, 7 * mpx, fill: alpha(#000000, 0.4))
            }
          }
          rotate(dk2, dumX + 7 * mpx, dumY + 30 * mpx) {
            rect(dumX + 6 * mpx, dumY + 4 * mpx, 2 * mpx, 26 * mpx, fill: #6a4226)
            rect(dumX, dumY + 9 * mpx, 14 * mpx, 2 * mpx, fill: #6a4226)
            rect(dumX + 2 * mpx, dumY + 6 * mpx, 10 * mpx, 12 * mpx, radius: 2 * mpx, fill: #c8a870)
            circle(dumX + 7 * mpx, dumY + 3 * mpx, 3.5 * mpx, fill: #c8a870)
            circle(dumCX, dumCY, 3.2 * mpx, stroke: #c83a3a, width: mpx * 0.8)
            circle(dumCX, dumCY, 1.2 * mpx, fill: #c83a3a)
          }
        } else {
          // the roof: stars twinkling, a shooting star, clouds by day
          if nightSky {
            for k in range(8) {
              rect(floor(hash(k, 440) * W), floor(hash(k, 441) * topW * 0.75), 2, 2, fill: alpha(#ffffff, 0.5 + 0.5 * sin(Tq * 2 + k * 1.7)))
            }
          }
          if starOn {
            line(starX, starY, starX + W * 0.08, starY - topW * 0.1, stroke: alpha(#ffffff, 0.6 * (1 - starK)), width: 2)
            circle(starX, starY, 10, fill: radial(starX, starY, 10, [alpha(#fffbe0, 0.7), alpha(#fffbe0, 0)]))
            circle(starX, starY, 2.5, fill: #fffbe0)
          }
          if !nightSky {
            for k in range(3) {
              let cxk = (Tq * (4 + k * 2) + hash(k, 450) * W) % (W + 80) - 40
              let cyk = topW * (0.18 + 0.14 * k)
              circle(cxk, cyk, 8 * mpx, fill: alpha(#ffffff, clearSky ? 0.75 : 0.5))
              circle(cxk + 7 * mpx, cyk + 2 * mpx, 6 * mpx, fill: alpha(#ffffff, clearSky ? 0.75 : 0.5))
            }
          }
          if floor(Tq * 2) % 6 == 0 {
            rect(tsX + 6 * mpx + 15 * mpx * 0.82, tsY + 8 * mpx - 15 * mpx * 0.57 - 3 * mpx, 2, 6, fill: #ffffff)
          }
        }
      } else {
      // The floor, the walls and the furniture are the Canvas under this
      // one; here is only what moves on them.''')
rep('''      // ---- the mage -------------------------------------------------------''', '''      }
      // ---- the mage -------------------------------------------------------''')
rep('''      if behindDesk {''', '''      if mode != "room" {
      if behindDesk {''')
rep('''      // ---- what he's doing ---------------------------------------------------''', '''      }
      // ---- what he's doing ---------------------------------------------------''')

# the cellar keeps the weather out; a fade as he goes from room to room
rep('''      if rainy {
        for k in range(6) {
          let per''', '''      if rainy && !inCellar {
        for k in range(6) {
          let per''')
rep('''      if snowy {
        for k in range(16) {''', '''      if snowy && !inCellar {
        for k in range(16) {''')
rep('''        if ct2 < 0.25 {
          rect(0, 0, width, sceneH, fill: alpha(#ffffff, 0.5 * (1 - ct2 / 0.25)))
        }
      }
''', '''        if ct2 < 0.25 {
          rect(0, 0, width, sceneH, fill: alpha(#ffffff, 0.5 * (1 - ct2 / 0.25)))
        }
      }
      if T >= room.at && T - room.at < 0.5 {
        rect(0, 0, width, sceneH, fill: alpha(#000000, 1 - (T - room.at) / 0.5))
      }
''')

# ---- taps in a room -------------------------------------------------------------------
rep('''      } else if (mode == "adventure" || mode == "leave" || mode == "return") && y < sceneH {''', '''      } else if mode == "room" && y < sceneH {
        room = merge(room, {until: T + 300})
        if roomId == "cellar" && x <= fx + stW + 4 && y <= topW + 10 * mpx {
          // up the stairs, out by the trapdoor
          room = {id: "", at: T, until: -100}
          go = {at: T, fx: trapSX, fy: trapSY, tx: clamp(trapSX - 8 * mpx, x0, x1), ty: clamp(trapSY + 8 * mpx, y0, y1), hold: 1.5}
        } else if roomId == "cellar" && x >= tblX - 6 && x <= tblX + tblW + 6 && y >= tblY - 10 * mpx && y <= tblY + tblH + 6 {
          // the alchemy table: four herbs make a Phoenix Down
          rw = {at: T, fx: roomPX, fy: roomPY, tx: tblSX, ty: tblSY}
          if phoenix >= 1 {
            say = {at: T, text: str.phoenixHave, color: #c4ccf4}
          } else if herbs < 4 {
            say = {at: T, text: str.needHerbs, color: #c4ccf4}
          } else {
            herbs = herbs - 4
            phoenix = 1
            rAct = {k: "craft", at: T + sqrt(pow(tblSX - roomPX, 2) + pow(tblSY - roomPY, 2)) / 70}
            say = {at: T + 1.5, text: str.phoenixMade, color: #ffb060}
            haptic()
          }
        } else if roomId == "cellar" && x >= dumX - 8 && x <= dumX + 14 * mpx + 8 && y >= dumY - 8 && y <= dumY + 30 * mpx {
          // the dummy: Fire for practice, a point of XP a hit, twenty a day
          if T - sv.at > 0.7 || sv.at > T {
            if mpNow >= fireCost {
              let trained = daily.d == today ? get(stats, "train", 0) - get(daily.base ?? {}, "train", 0) : 0
              mp = mpNow - fireCost
              shot = {at: T, tx: dumCX, ty: dumCY, crit: random() < 0.15}
              stats = set(stats, "train", get(stats, "train", 0) + 1)
              if trained < 20 {
                xp = xp + 1
                say = {at: T + 0.7, text: str.trainXp, color: #ffe070}
              } else {
                say = {at: T + 0.7, text: str.trainDone, color: #c4ccf4}
              }
              haptic()
            } else {
              say = {at: T, text: str.needMp, color: #ff8a7a}
            }
          }
        } else if roomId == "cellar" && x >= ochX - 6 && x <= ochX + 34 && y >= ochY - 10 && y <= ochY + 26 {
          // the old chest: something new in it each day
          rw = {at: T, fx: roomPX, fy: roomPY, tx: ochSX, ty: ochSY}
          if cellarDay == today {
            say = {at: T, text: str.chestEmpty, color: #c4ccf4}
          } else {
            cellarDay = today
            if random() < 0.3 {
              herbs = herbs + 2
              say = {at: T + 1, text: str.cellarHerbs, color: #a4e8a4}
            } else {
              let cg = 10 + floor(random() * 21)
              gil = gil + cg
              say = {at: T + 1, text: str.plusG(cg), color: #ffe070}
            }
            haptic()
          }
        } else if roomId == "roof" && x >= hatchX - 6 && x <= hatchX + hatchW + 6 && y >= hatchY - 6 && y <= hatchY + 12 * mpx + 6 {
          // down the hatch, home by his desk
          room = {id: "", at: T, until: -100}
          go = {at: T, fx: readX, fy: readY, tx: readX, ty: clamp(readY + 10 * mpx, y0, y1), hold: 1.5}
        } else if roomId == "roof" && starOn && sqrt(pow(x - starX, 2) + pow(y - starY, 2)) < 28 {
          // a shooting star: make a wish
          if wishAt != starN {
            wishAt = starN
            mp = maxMp
            gil = gil + 20
            say = {at: T, text: str.wish, color: #fffbe0}
            haptic()
          }
        } else if roomId == "roof" && x >= tsX - 8 * mpx && x <= tsX + 22 * mpx && y >= tsY - 14 * mpx && y <= tsY + 22 * mpx {
          // the telescope: a clear night shows him a new star
          rw = {at: T, fx: roomPX, fy: roomPY, tx: tsSX, ty: tsSY}
          rAct = {k: "look", at: T + sqrt(pow(tsSX - roomPX, 2) + pow(tsSY - roomPY, 2)) / 70}
          if !nightSky {
            say = {at: T, text: str.tooBright, color: #c4ccf4}
          } else if !clearSky {
            say = {at: T, text: str.cloudy, color: #c4ccf4}
          } else if starNight == starKey {
            say = {at: T, text: str.seenStars, color: #c4ccf4}
          } else {
            starNight = starKey
            xp = xp + 15
            stats = set(stats, "stars", get(stats, "stars", 0) + 1)
            say = {at: T + 1.5, text: str.newStar, color: #fffbe0}
            haptic()
          }
        } else if roomId == "roof" && x >= scX - 6 && x <= scX + scW + 6 && y >= scY - 8 && y <= scY + 12 * mpx {
          // the star chart: the map
          tab = "quest"
          screen()
        } else if roomId == "roof" && y < topW - 4 * mpx {
          say = {at: T, text: rainy ? str.skyRain : snowy ? str.skySnow : nightSky ? str.skyNight : str.skyDay, color: #c4ccf4}
        } else {
          rw = {at: T, fx: roomPX, fy: roomPY, tx: clamp(x - sprW / 2, x0, rx1), ty: clamp(y - sprH * 0.85, y0, y1)}
        }
      } else if (mode == "adventure" || mode == "leave" || mode == "return") && y < sceneH {''')

# ---- taps in the lair: the trapdoor, the window ------------------------------------------
rep('''      } else if roomy && (mode == "free" || mode == "go") && x >= potX - potR - 4''', '''      } else if roomy && (mode == "free" || mode == "go") && x >= trapX - 4 && x <= trapX + trapW + 4 && y >= trapY - 4 && y <= trapY + trapH + 4 {
        // the trapdoor: down to the cellar
        go = {at: T, fx: mageX, fy: mageY, tx: trapSX, ty: trapSY, hold: 0.6, enter: "cellar"}
        haptic()
      } else if roomy && (mode == "free" || mode == "go") && pow(x - winX, 2) + pow(y - winY, 2) <= pow(winR + 4, 2) {
        // the round window: out and up to the roof
        go = {at: T, fx: mageX, fy: mageY, tx: readX, ty: readY, hold: 0.6, enter: "roof"}
        haptic()
      } else if roomy && (mode == "free" || mode == "go") && x >= potX - potR - 4''')

open(p, 'w').write(s)
print("ok")
