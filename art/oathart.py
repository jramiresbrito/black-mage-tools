# the Oathbreaker (black mage 12.0's Forsaken Chapel), a fallen Paladin, in the Knight's own parts (knightart) at boss size:
# blackened plate with tarnished bronze, a crimson tabard whose sun is cracked through, the visor shut with red eyes in its
# slit, a dark kite shield and a long sword. Side view facing right (the game turns him to face the hero); 112x104 fine
# pixels over (56,52), his feet at y=94 as the floor bosses' are. Poses: S on guard (shield up), X the wind-up (sword drawn
# back over his shoulder), C the cleave's end (sword down in front, shield away: his opening), D staggered by a Bash
# (reeling back, shield flung wide), R the charge (behind his shield). Each pose is three layers (behind him, him, in
# front of him) rendered apart and laid together, since the renderer draws flat shapes over every rounded part.
import math, json, sys
import knightart as ka
from PIL import Image
K = ka.K
# the blade's dark steel and the red that runs along its edge
ka.RAMP.update({'b': 'BCDEFG', 'e': 'SST'}); ka.GL.update({'b': (.08, .7, .6, 18), 'e': (.55, .4, .2, 6)})
W, H = 112, 104
DX, DY = 15, -8          # from the Knight's units to this picture's (R=1: one unit to a pixel)
HIP = (42, 82)
def move(k, th=0, piv=HIP):
    "turn a part list about piv by th (radians, + leans him forward), then move it into the picture"
    c, s = math.cos(th), math.sin(th)
    def tp(x, y):
        dx, dy = x - piv[0], y - piv[1]
        return (piv[0] + dx * c - dy * s + DX, piv[1] + dx * s + dy * c + DY)
    k.c = [(*tp(x0, y0), r0, *tp(x1, y1), r1, z, m) for (x0, y0, r0, x1, y1, r1, z, m) in k.c]
    k.o = [(kind, [tp(*p) for p in pts], ch, w) for kind, pts, ch, w in k.o]
    return tp
def visor(k, x, y):
    # the visor shut over the face: a plate, its slit, red eyes in it, breathing holes
    fx, fy, rx = x + 4.5, y + 6.5, 11.4
    k.poly([(fx - rx - 1.2, fy - 7.2), (fx + rx + 1.6, fy - 7.2), (fx + rx + .8, fy + 5), (fx + rx - 4, fy + 11.2), (fx, fy + 13.2), (fx - rx + 4, fy + 11.2), (fx - rx - .8, fy + 5)], 'C')
    k.poly([(fx - rx - .4, fy - 6.6), (fx + rx + 1, fy - 6.6), (fx + rx + .4, fy + 4.4), (fx + 2, fy + 2), (fx - rx, fy + 3)], 'D')
    k.line([(fx - rx + 1, fy - 1.4), (fx + rx, fy - 1.4)], 'o', 2.6)
    for ex in (fx - 3.9, fx + 6.6):
        k.ell(ex, fy - 1.4, 2.3, 1.15, 'S'); k.ell(ex + .3, fy - 1.5, 1, .6, 'T')
    for q in range(3): k.ell(fx + 5 + q * 2.2, fy + 6.5, .55, .55, 'o')
    k.line([(fx, fy - 6.6), (fx, fy + 12.6)], 'B', .8)
def crack(k, x, y):
    # the tabard's sun, cracked through
    cx, cy = x + 2, y + 18
    k.line([(cx - 3.6, cy - 6.4), (cx - .6, cy - 1.6), (cx - 1.8, cy + .6), (cx + 1.6, cy + 6.6)], 'o', 1)
def shield(k, cx, cy, sc=1):
    pts = [(-12, -14), (0, -16.5), (12, -14), (12.4, 2), (7.6, 11.5), (0, 19), (-7.6, 11.5), (-12.4, 2)]
    P = lambda f: [(cx + a * sc * f, cy + b * sc * f) for a, b in pts]
    k.poly(P(1), 'x'); k.poly(P(.86), 's'); k.poly([(cx + a * sc * .86, cy + b * sc * .86) for a, b in pts if a <= 0] + [(cx, cy + 19 * sc * .86), (cx, cy - 16.5 * sc * .86)], 'r')
    k.line([(cx - 11 * sc, cy - 13 * sc), (cx, cy - 15.4 * sc), (cx + 11 * sc, cy - 13 * sc)], 'z', 1.1)
    for a in range(8):
        ca, sa = math.cos(a * math.pi / 4), math.sin(a * math.pi / 4)
        k.line([(cx + ca * 4.2 * sc, cy - 1 * sc + sa * 4.2 * sc), (cx + ca * (6.8 if a % 2 == 0 else 5.8) * sc, cy - 1 * sc + sa * (6.8 if a % 2 == 0 else 5.8) * sc)], 'y', 1.1)
    k.ell(cx, cy - 1 * sc, 3.2 * sc, 3.2 * sc, 'y'); k.ell(cx - .6, cy - 1.6 * sc, 1.4 * sc, 1.4 * sc, 'z')
    k.line([(cx - 2 * sc, cy - 15 * sc), (cx + 1 * sc, cy - 6 * sc), (cx - 1.4 * sc, cy + 1 * sc), (cx + 2.2 * sc, cy + 9 * sc), (cx + .6 * sc, cy + 16 * sc)], 'o', 1.2)
def sword(k, hx, hy, ang, z, ln=46):
    # the long sword from the fist along ang (degrees, 0 = ahead): blade, guard, grip, pommel; in rounded parts so it can
    # pass behind him
    ux, uy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    k.cap(hx + ux * 2, hy + uy * 2, 2.7, hx + ux * ln * .9, hy + uy * ln * .9, 1.8, z, 'b')
    k.cap(hx + ux * ln * .9, hy + uy * ln * .9, 1.8, hx + ux * ln, hy + uy * ln, .5, z, 'b')
    k.cap(hx + ux * 4, hy + uy * 4, 1.1, hx + ux * ln * .86, hy + uy * ln * .86, .7, z + 2.8, 'e')
    k.cap(hx - uy * 6, hy + ux * 6, 1.7, hx + uy * 6, hy - ux * 6, 1.7, z + 1, 'g')
    k.cap(hx - ux * 6, hy - uy * 6, 1.4, hx, hy, 1.4, z, 'l'); k.ball(hx - ux * 7, hy - uy * 7, 2, z + 1, 'g')
def arm(k, sh, el, hd, z):
    k.cap(sh[0], sh[1], 4.6, el[0], el[1], 4.1, z, 'c'); k.ball(el[0], el[1], 3.6, z + 1, 's')
    k.cap(el[0], el[1], 4.2, hd[0], hd[1], 3.8, z + 1, 's'); k.ball(hd[0], hd[1], 3.8, z + 2, 's')
def body(k, ft, by=0, sway=5):
    ka.EMBLEM = 'sun'
    ka.cape(k, 36, 64 + by, 'side', sway)
    ka.leg(k, 42.5, 82 + by, ft[1][0], ft[1][1], -6, True); ka.leg(k, 40.5, 82 + by, ft[0][0], ft[0][1], -1, True)
    ka.EMBLEM = 'cross'
def upper(k, by=0):
    ka.EMBLEM = 'sun'
    ka.torso(k, 41, 69 + by, 'side'); crack(k, 41, 69 + by)
    ka.pauldron(k, 31, 66 + by, -1); ka.pauldron(k, 52, 67 + by, 1, 5)
    ka.plume(k, 40, 24 + by); ka.helm(k, 41, 43 + by, 'side'); visor(k, 41, 43 + by)
    ka.EMBLEM = 'cross'
def pose(p):
    back, me, front = K(), K(), K()
    if p == 'S':
        legs, th = [(55, 101.6), (28, 101.6)], 0
        up = K(); upper(up); arm(up, (51, 70), (46, 80), (40, 86), 12); sword(up, 40, 86, 160, 13)
        shield(front, 58, 73)
    elif p == 'X':
        legs, th = [(56, 101.6), (27, 101.6)], math.radians(-6)
        up = K(); upper(up); arm(up, (50, 68), (40, 58), (33, 44), 12); sword(up, 33, 44, 212, -9, 44)
        shield(front, 56, 82, .92)
    elif p == 'C':
        legs, th = [(62, 101.6), (24, 101.6)], math.radians(13)
        up = K(); upper(up); arm(up, (53, 71), (60, 79), (64, 85), 14); sword(up, 64, 85, 30, 15, 34)
        shield(back, 24, 72, .92)
    elif p == 'D':
        legs, th = [(48, 101.6), (31, 101.6)], math.radians(-15)
        up = K(); upper(up); arm(up, (52, 70), (59, 75), (63, 68), 12); sword(up, 63, 68, -62, 13, 40)
        shield(back, 16, 58, .9)
    else:  # R
        legs, th = [(64, 101.6), (22, 101.6)], math.radians(16)
        up = K(); upper(up); arm(up, (51, 70), (44, 80), (36, 84), 12); sword(up, 36, 84, 172, 13)
        shield(front, 68, 72)
    body(me, legs, sway=5 + (8 if p in 'CR' else 0))
    move(up, th); move(me); move(back); move(front)
    if p == 'C': front.c += []
    me.c += up.c; me.o += up.o
    L = [k.render(W, H) for k in (back, me, front)]
    return [''.join(f if f != '.' else m if m != '.' else b for b, m, f in zip(*rows)) for rows in zip(*L)]
PAL = dict(ka.PAL)
PAL.update({'A': '#100e14', 'B': '#1c1922', 'C': '#2a2632', 'D': '#3c3646', 'E': '#544c5e', 'F': '#706680', 'G': '#9a90a8',   # blackened plate
            'a': '#16141a', 'b': '#24202a', 'c': '#363040', 'd': '#4a4254',                                                  # mail
            'x': '#3e2a10', 'y': '#8a6a2c', 'z': '#c0a060',                                                                  # tarnished bronze
            'r': '#1e0610', 's': '#3a0a1c', 't': '#5c1028', 'u': '#801a36', 'v': '#a82c48',                                  # crimson
            'l': '#2a1c14', 'm': '#40281c', 'n': '#5a3a26',
            'S': '#ff3020', 'T': '#ffd0a0', 'e': '#ff4a30', 'o': '#08060a'})
def frames(): return {p: pose(p) for p in 'SXCDR'}
def pic(rows, z=1):
    im = Image.new('RGBA', (W, H))
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            if c != '.': im.putpixel((W - 1 - x, y), tuple(int(PAL[c][i:i + 2], 16) for i in (1, 3, 5)) + (255,))
    return im.resize((W * z, H * z), Image.NEAREST)
if __name__ == '__main__':
    ka.R = 1.0
    F = frames(); json.dump(F, open('oath.json', 'w'))
    z = 3; im = Image.new('RGBA', (W * z * 5, H * z), (44, 40, 54, 255))
    for n, p in enumerate('SXCDR'): im.alpha_composite(pic(F[p], z), (n * W * z, 0))
    im.save(sys.argv[1] if len(sys.argv) > 1 else 'shots/oath.png'); print('ok')
