import sys
p = sys.argv[1]
s = open(p).read()

def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        raise SystemExit(f"anchor count {c} != {n}: {old[:80]!r}")
    s = s.replace(old, new)

# ---- the boss: a bomb, or one of the new ones drawn from its art -------------------
rep('''          if bWind {
            circle(bossCX, bossCY, rr * 1.5, fill: radial(bossCX, bossCY, rr * 1.5, [alpha(bc1, 0.45), alpha(bc1, 0)]))
          }
          for k in range(3) {''', '''          if bWind {
            circle(bossCX, bossCY, rr * 1.5, fill: radial(bossCX, bossCY, rr * 1.5, [alpha(bc1, 0.45), alpha(bc1, 0)]))
          }
          if chaosWoke && !dead {
            circle(bossCX, bossCY, rr * 1.9, fill: radial(bossCX, bossCY, rr * 1.9, [alpha(#ff2a4a, 0.3 + 0.15 * sin(T * 6)), alpha(#ff2a4a, 0)]))
          }
          if bossKind != "bomb" {
            // its art, scaled to the bomb's size; white for a moment when hit
            let art = bossKind == "golem" ? golemArt : bossKind == "wyrm" ? wyrmArt : chaosArt
            let aw = len(art[0])
            let ah = len(art)
            let asc = rr * 2.3 / aw
            let apal = hitB ? {k: alpha(#ffffff, fadeB), S: alpha(#ffffff, fadeB), s: alpha(#ffffff, fadeB), d: alpha(#ffffff, fadeB), e: alpha(#ffffff, fadeB), r: alpha(#ffffff, fadeB), P: alpha(#ffffff, fadeB), p: alpha(#ffffff, fadeB), l: alpha(#ffffff, fadeB), w: alpha(#ffffff, fadeB), H: alpha(#ffffff, fadeB), C: alpha(#ffffff, fadeB), c: alpha(#ffffff, fadeB), W: alpha(#ffffff, fadeB), R: alpha(#ffffff, fadeB)} : bossKind == "golem" ? {k: alpha(#14141c, fadeB), S: alpha(bc1, fadeB), s: alpha(bc2, fadeB), d: alpha(bc3, fadeB), e: alpha(bWind ? #ff4040 : #8ae0ff, fadeB), r: alpha(mix(#3a8ad8, #8ae0ff, 0.5 + 0.5 * sin(T * 3)), fadeB)} : bossKind == "wyrm" ? {k: alpha(#12081e, fadeB), P: alpha(bc2, fadeB), p: alpha(bc3, fadeB), l: alpha(bc1, fadeB), e: alpha(bWind ? #ff4040 : #fff070, fadeB), w: alpha(#ffffff, fadeB)} : {k: alpha(#10060c, fadeB), H: alpha(#e8dcc8, fadeB), C: alpha(chaosWoke ? #c8243a : bc2, fadeB), c: alpha(bc3, fadeB), e: alpha(bWind || chaosWoke ? #fff070 : #ffffff, fadeB), w: alpha(#ffffff, fadeB), W: alpha(mix(#4a2a5a, #2a1030, 0.5 + 0.5 * sin(T * 4)), fadeB), r: alpha(#ff8a3a, fadeB), R: alpha(#fff0a0, fadeB)}
            let sway = bossKind == "wyrm" ? sin(T * 3) * 4 * mpx : 0
            translate(bossCX + sway, bossCY) {
              rotate(bossKind == "wyrm" ? sin(T * 2.2) * 6 : 0, 0, 0) {
                sprite(art, -aw * asc / 2, -ah * asc / 2, asc, palette: apal)
              }
            }
            // the golem's guard: a ring of runes while it's up
            if bGuard && !dead {
              circle(bossCX, bossCY, rr * 1.35, stroke: alpha(#8ae0ff, 0.5 + 0.3 * sin(T * 8)), width: 2.5)
              for k in range(6) {
                let ga = rad(k * 60 + T * 90)
                rect(bossCX + cos(ga) * rr * 1.35 - 2, bossCY + sin(ga) * rr * 1.35 - 2, 4, 4, fill: #c8f4ff)
              }
            }
            if T >= (av.gAt ?? -100) && T - av.gAt < 0.3 {
              circle(bossCX, bossCY, rr * 1.4, fill: alpha(#c8f4ff, 0.35))
            }
          } else {
          for k in range(3) {''')
rep('''          circle(bossCX - rr * 0.45, bossCY - rr * 0.5, rr * 0.15, fill: alpha(#ffffff, 0.5 * fadeB))
          if dead && T >= av.bDeadAt {''', '''          circle(bossCX - rr * 0.45, bossCY - rr * 0.5, rr * 0.15, fill: alpha(#ffffff, 0.5 * fadeB))
          }
          if dead && T >= av.bDeadAt {''')

# ---- the shards: every one in the air, each with where it lands -----------------
rep('''        if av.sRes == false && T >= av.sAt {
          let sp2 = clamp((T - av.sAt) / 0.55, 0, 1)
          translate(av.sTX, av.sTY + sprH * 0.4) {
            scale(1, 0.42, 0, 0) {
              circle(0, 0, 18 * mpx, stroke: alpha(#ff4a4a, 0.5 + 0.4 * sin(T * 20)), width: 2)
              circle(0, 0, 18 * mpx * (1 - sp2), fill: alpha(#ff4a4a, 0.15))
            }
          }
          let shx = lerp(av.sx, av.sTX, sp2)
          let shy = lerp(av.sy, av.sTY, sp2) - sin(sp2 * 3.1416) * 30
          path([[shx - 7, shy], [shx, shy - 4], [shx + 7, shy], [shx, shy + 4]], closed: true, fill: dg.sh)
          circle(shx, shy, 8, fill: radial(shx, shy, 8, [alpha(dg.sh, 0.6), alpha(#ffffff, 0)]))
        }''', '''        if av.sRes == false && T >= av.sAt {
          let sp2 = clamp((T - av.sAt) / (av.sLand ?? 0.55), 0, 1)
          let sRr = av.sR ?? 18 * mpx
          for q in [[av.sTX, av.sTY], [av.s2X ?? -999, av.s2Y ?? 0], [av.s3X ?? -999, av.s3Y ?? 0]].filter(q => q[0] > -900) {
            translate(q[0], q[1] + sprH * 0.4) {
              scale(1, 0.42, 0, 0) {
                circle(0, 0, sRr, stroke: alpha(#ff4a4a, 0.5 + 0.4 * sin(T * 20)), width: 2)
                circle(0, 0, sRr * (1 - sp2), fill: alpha(#ff4a4a, 0.15))
              }
            }
            let shx = lerp(av.sx, q[0], sp2)
            let shy = lerp(av.sy, q[1], sp2) - sin(sp2 * 3.1416) * 30
            path([[shx - 7, shy], [shx, shy - 4], [shx + 7, shy], [shx, shy + 4]], closed: true, fill: dg.sh)
            circle(shx, shy, 8, fill: radial(shx, shy, 8, [alpha(dg.sh, 0.6), alpha(#ffffff, 0)]))
          }
        }''')

# ---- the new dungeons' floors and walls ---------------------------------------------
rep('''            } else if kind == 3 && dg.id == "shrine" {''', '''            } else if kind == 3 && dg.id == "tower" {
              // a cog in the floor, turning
              rotate(T * 40 + k * 30, px, py) {
                circle(px, py, 9, fill: #6a6a78)
                for m in range(6) {
                  rotate(m * 60, px, py) {
                    rect(px - 2, py - 12, 4, 5, fill: #6a6a78)
                  }
                }
                circle(px, py, 4, fill: #2c2c36)
              }
            } else if kind == 3 && dg.id == "rift" {
              // a shard of the void, drifting
              let fb = sin(T * 1.6 + k) * 4
              circle(px + 6, py - 6 + fb, 14, fill: radial(px + 6, py - 6 + fb, 14, [alpha(#c86aff, 0.35), alpha(#c86aff, 0)]))
              path([[px, py + fb], [px + 6, py - 14 + fb], [px + 12, py + fb], [px + 6, py + 6 + fb]], closed: true, fill: #3a0a6a)
              path([[px + 6, py - 14 + fb], [px + 12, py + fb], [px + 6, py + 6 + fb]], closed: true, fill: #9a4ae8)
            } else if kind == 3 && dg.id == "throne" {
              // a strip of the old red carpet, a candle at its end
              rect(px - 12, py - 4, 34, 9, fill: #6a1a2a)
              rect(px - 12, py - 4, 34, 2, fill: #c8a040)
              rect(px + 24, py - 10, 3, 8, fill: #f0e8d0)
              circle(px + 25.5, py - 12, 2 + sin(T * 9 + k) * 0.6, fill: #ffd060)
            } else if kind == 3 && dg.id == "shrine" {''')
rep('''            } else if dg.id == "shrine" {
              let dl = topW * (0.2 + 0.3 * hash(k, 62))''', '''            } else if dg.id == "tower" {
              // pipes down the wall, a gauge on some
              rect(vx - 3, 0, 6, topW - 2, fill: #5a5a68)
              rect(vx - 3, 0, 2, topW - 2, fill: #7a7a88)
              if hash(k, 64) < 0.5 {
                circle(vx, topW * 0.5, 6, fill: #e8e0c8)
                line(vx, topW * 0.5, vx + cos(T * 2 + k) * 4, topW * 0.5 + sin(T * 2 + k) * 4, stroke: #c83a3a, width: 1.5)
              }
            } else if dg.id == "rift" {
              // cracks in the world, glowing
              let cl = topW * (0.4 + 0.4 * hash(k, 62))
              path([[vx, 0], [vx + 4, cl * 0.4], [vx - 2, cl * 0.7], [vx + 2, cl]], stroke: alpha(#c86aff, 0.6 + 0.3 * sin(T * 3 + k)), width: 2)
            } else if dg.id == "throne" {
              // banners of the old court
              let bl = topW * 0.7
              rect(vx - 6, 2, 12, bl, fill: #6a1a2a)
              path([[vx - 6, bl + 2], [vx, bl + 8], [vx + 6, bl + 2]], closed: true, fill: #6a1a2a)
              circle(vx, bl * 0.45, 3.5, fill: #c8a040)
            } else if dg.id == "shrine" {
              let dl = topW * (0.2 + 0.3 * hash(k, 62))''')

# ---- Firaga's bigger fireball -------------------------------------------------------
rep('''        circle(fbx, fby, (hasFira ? 16 : 10), fill: radial(fbx, fby, hasFira ? 16 : 10, [alpha(#ffe080, 0.8), alpha(#ff6020, 0)]))
        sprite(floor(T * 12) % 2 == 0 ? fireA : fireB, fbx - 8, fby - 8, hasFira ? 2 : 1.5, palette: {O: #ff8a20, Y: #ffd860, W: #fff8d0, F: #c83c10})''',
    '''        let fbr = hasFiraga ? 24 : hasFira ? 16 : 10
        circle(fbx, fby, fbr, fill: radial(fbx, fby, fbr, [alpha(#ffe080, 0.8), alpha(#ff6020, 0)]))
        sprite(floor(T * 12) % 2 == 0 ? fireA : fireB, fbx - (hasFiraga ? 11 : 8), fby - (hasFiraga ? 11 : 8), hasFiraga ? 2.6 : hasFira ? 2 : 1.5, palette: {O: hasFiraga ? #ff5a20 : #ff8a20, Y: #ffd860, W: #fff8d0, F: #c83c10})''')

open(p, 'w').write(s)
print("ok")
