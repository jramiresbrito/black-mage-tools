# Lumen's townsfolk (13.0): chibi people in the hero's own proportions and light (knightart's K), each in their own
# clothes, hair and hat, carrying their trade; a 4-frame walk to the right (the game mirrors it), or 2 frames of work
# for those who stand (the bard strums, the smith hammers, the innkeeper raises a mug, the seller holds out his wares).
# Materials and their ramps (dark to light): k skin, h hair, a main cloth, b second cloth, c trim, l leather,
# s steel, g gold, p paper/bread/linen. Flat letters: e eye, w eye-shine, b- brow (B), J blush, u mouth, Y Z glow,
# and per-person flower/fruit colors 1-4.
#   python3 townart.py [names]  -> town.json (letter grids), the game's sheet (SHEET), shots/town.png (a contact sheet);
#                                  with names, only their contact sheet
import math, json, sys
import knightart as ka
from knightart import K, PW, PH
from PIL import Image, ImageDraw
ka.RAMP.clear(); ka.GL.clear()
ka.RAMP.update({'k': 'hijk', 'h': 'HIK', 'a': 'ACDEF', 'b': 'PQRST', 'c': 'cdgq', 'l': 'lmn', 's': '56789', 'g': 'xyz', 'p': 'LMN'})
ka.GL.update({'k': (.34, .66, .05, 6), 'h': (.1, .8, .25, 10), 'a': (.08, .86, .1, 8), 'b': (.08, .86, .1, 8), 'c': (.1, .8, .2, 8),
              'l': (.1, .75, .2, 8), 's': (.06, .68, .5, 20), 'g': (.1, .7, .7, 12), 'p': (.2, .75, .1, 6)})
TAU = 6.2832
# lines and flat shapes take a color letter: a material's name stands for its middle tone
FLAT = {'a': 'D', 'b': 'R', 'c': 'g', 'l': 'm', 's': '7', 'g': 'y', 'p': 'M', 'h': 'I', 'k': 'j'}
class TK(K):
    def poly(s, pts, ch): K.poly(s, pts, FLAT.get(ch, ch))
    def line(s, pts, ch, w=1.2): K.line(s, pts, FLAT.get(ch, ch), w)
    def rod(s, pts, r, z, m):
        # a thin lit rod through the air (a line only paints over what is already drawn)
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]): s.cap(x0, y0, r, x1, y1, r, z, m)

# ---- the head, facing right (its middle at 42+f, 49)
def head(k, sp, f=3.2):
    x, y = 42 + f, 49
    k.cap(42 + f * .4, y - 2, 14.5, 42 + f * .4, y + 1, 14, 6, 'k')
    k.ball(29.5 + f * .2, y + 1, 3.2, 9, 'k')          # the ear
    old = sp.get('old')
    for q in (-1, 1):
        ex = x + q * 5.2 + f * .25
        if old:
            k.line([(ex - 2.4, y + 1.4), (ex, y + 2.6), (ex + 2.4, y + 1.4)], 'e', 1.3)
        else:
            k.poly([(ex - 2.4, y - 2.4), (ex + 2.4, y - 2.4), (ex + 2.4, y + 4.4), (ex - 2.4, y + 4.4)], 'e')
            k.poly([(ex - 1.8, y - 1.8), (ex, y - 1.8), (ex, y + .6), (ex - 1.8, y + .6)], 'w')
        k.line([(ex - 2.6, y - 4.4 - (1 if old else 0)), (ex + 2.6, y - 5.2)], 'B', 1.4)
        if not sp.get('beard'):
            k.poly([(ex + q * 1.4 - 2, y + 6.2), (ex + q * 1.4 + 2, y + 6.2), (ex + q * 1.4 + 2, y + 7.6), (ex + q * 1.4 - 2, y + 7.6)], 'J')
    if sp.get('beard'):
        k.cap(x - 1, y + 8, 6.4, x + 2, y + 13, 4.2, 14, 'h'); k.cap(x - 7, y + 4, 4, x - 2, y + 10, 5, 13, 'h')
        k.line([(x - 2, y + 7.4), (x + 4, y + 7)], 'u', 1.2)
    else:
        k.line([(x - 1.4, y + 8.4), (x + 1.8, y + 8.4)] if not sp.get('smile') else [(x - 2, y + 7.6), (x, y + 9), (x + 2.2, y + 7.6)], 'u', 1.1)
    if sp.get('glasses'):
        for q in (-1, 1):
            ex = x + q * 5.2 + f * .25
            k.line([(ex - 3.2, y - 3), (ex + 3.2, y - 3), (ex + 3.2, y + 3.6), (ex - 3.2, y + 3.6), (ex - 3.2, y - 3)], 'g', .9)
        k.line([(x - 2, y - 1), (x + 2, y - 1)], 'g', .9)
    hair(k, sp.get('hair', 'short'), f)
    hat(k, sp.get('hat'), f)

def hair(k, st, f):
    if HAT[0] == 'helm':
        k.cap(33, 50, 9, 32, 57, 7, 3, 'h'); return
    if st == 'bald':
        k.cap(31, 48, 6.6, 33, 56, 5.4, 4, 'h'); return
    # the crown and the back of the head
    k.cap(39 + f * .2, 41, 13.6, 35, 47, 13.2, 8, 'h')
    k.cap(35, 47, 12, 33, 55, 9.6, 3, 'h')
    # bangs over the brow, in locks (not under a helm)
    for a, b in (() if HAT[0] == 'helm' else ((-3, 41.6), (2, 40.4), (7, 41.2), (11, 43.6))):
        k.poly([(42 + f + a - 4.4, 34.4), (42 + f + a + 3, 34.4), (42 + f + a + .2, b)], 'I')
    if st == 'long':
        k.cap(32, 50, 9, 30, 72, 6, -4, 'h'); k.cap(36, 52, 7, 37, 68, 4.6, -3, 'h')
    elif st == 'bun':
        k.ball(27, 38, 7.4, 4, 'h'); k.line([(22, 36), (31, 42)], 'c', 1.4)
    elif st == 'braid':
        for i in range(5): k.ball(29 - i * .4, 56 + i * 5, 4.4 - i * .35, -2, 'h')
        k.ball(27, 82, 2.4, -2, 'c')
    elif st == 'tuft':
        k.cap(42, 33, 4, 46, 25, 1.8, 12, 'h'); k.cap(38, 33, 3.4, 36, 26, 1.6, 12, 'h')
    elif st == 'curly':
        for a, b in ((30, 38), (36, 32), (44, 31), (27, 46), (29, 54)): k.ball(a, b, 6.4, 9, 'h')

def hat(k, kind, f):
    if not kind: return
    if kind == 'wide':      # a wide straw brim, a ribbon round it
        k.cap(42 - 24, 36, 2.6, 42 + 26, 36, 2.6, 16, 'c'); k.cap(42 - 12, 34, 9.4, 42 + 12, 34, 9.4, 13, 'c')
        k.cap(40, 30, 10, 42, 24, 8, 14, 'c'); k.line([(31, 33.4), (42, 34.6), (53, 33.4)], 'a', 2.4)
        k.poly([(24, 34), (18, 46), (22, 46), (27, 36)], 'A')
    elif kind == 'hood':
        k.cap(40, 40, 17, 40, 48, 16.6, -1, 'a'); k.cap(38, 30, 9, 30, 26, 5, 0, 'a'); k.cap(30, 26, 5, 22, 32, 2.4, 0, 'a')
        k.line([(51, 31), (57, 42), (57, 56), (52, 62)], 'c', 2.6)
    elif kind == 'helm':
        k.cap(40, 37, 15, 42, 40, 15, 12, 's'); k.cap(27, 42, 3, 58, 42, 3, 20, 's'); k.line([(42, 22), (40, 18), (34, 15)], 'a', 3.4)
        k.cap(28, 44, 4.4, 30, 56, 3.4, 13, 's')
    elif kind == 'cap':
        k.cap(38, 36, 13, 42, 34, 12.4, 12, 'a'); k.cap(48, 36.4, 3, 62, 37, 1.6, 20, 'a'); k.ball(39, 22.6, 2.6, 20, 'c')
    elif kind == 'beret':
        k.cap(30, 34, 8, 50, 31, 9, 13, 'a'); k.line([(30, 30), (22, 14), (18, 8)], 'c', 2.2); k.line([(29, 29), (24, 19)], 'g', .9)
    elif kind == 'scarf':
        k.cap(40, 39, 15.6, 38, 46, 15.2, 4, 'a'); k.cap(30, 50, 5, 25, 64, 3, -2, 'a'); k.line([(30, 34), (42, 32.6), (54, 35)], 'c', 1.6)
    elif kind == 'tall':    # the lamplighter's tall hat
        k.cap(26, 37, 2.2, 58, 37, 2.2, 17, 'a'); k.cap(42, 34, 10, 42, 19, 9.4, 14, 'a'); k.line([(32.6, 31), (51.4, 31)], 'g', 2.2)
    elif kind == 'kerchief':
        k.cap(40, 38, 15.4, 38, 44, 15, 5, 'c'); k.poly([(27, 40), (20, 50), (24, 50), (28, 45)], 'c')
        for a, b in ((34, 32), (42, 30), (49, 33)): k.ball(a, b, 1.2, 21, 'p')

# ---- a body, walking (p in 0..1) or standing (p None); the near side is the right
def boot(k, x, y, z):
    k.cap(x, y - 6, 3.6, x, y - 2.6, 3.8, z, 'l'); k.cap(x, y - 2.8, 3.8, x + 4, y - 2.4, 3.2, z, 'l')

def body(k, sp, p, pose=None):
    q = p if p is not None else 0
    walk = p is not None
    stride = 9 * sp.get('stride', 1)
    ft = [(41 + (stride * math.cos(TAU * (q + o)) if walk else (-4 if o else 3)), 101.6 - (max(0, math.sin(TAU * (q + o))) * 6 if walk else 0)) for o in (0, .5)]
    by = -1.4 if walk and q in (.25, .75) else 0
    sw = 2.4 * math.cos(TAU * q) if walk else 0
    out = sp.get('outfit', 'tunic')
    if out not in ('dress', 'robe'):
        boot(k, ft[1][0], ft[1][1], -5); boot(k, ft[0][0], ft[0][1], -2)
        for (x, y), z in ((ft[1], -5), (ft[0], -2)): k.cap(41, 83, 5, x, y - 8, 4, z - 1, 'b')
    else:
        boot(k, ft[1][0], ft[1][1], -5); boot(k, ft[0][0], ft[0][1], -2)
    if out in ('dress', 'robe'):
        hem = 97 if out == 'dress' else 99
        k.cap(41, 72 + by, 8.8, 35 - sw, hem - 4, 7.6, 0, 'a'); k.cap(41, 72 + by, 8.6, 49 + sw, hem - 4, 7, 0, 'a')
        k.cap(41, 80, 8, 42, hem - 5, 9.4, 1, 'a')
        k.line([(26 - sw, hem - .6), (36, hem + 2.4), (47, hem + 2.4), (57 + sw, hem - .6)], 'c', 1.8)
        if out == 'dress': k.cap(35, 77 + by, 2.4, 49, 77 + by, 2.4, 10, 'c')
        else: k.cap(34, 79 + by, 2.3, 50, 79 + by, 2.3, 10, 'g')
    elif out == 'armor':
        k.cap(41, 71 + by, 9, 41, 86, 8.6, 0, 's')
        k.poly([(37, 66 + by), (49, 66 + by), (50, 92), (44, 95), (38, 92)], 'a'); k.line([(43.5, 70 + by), (43.5, 88)], 'g', 1.6)
        k.cap(35, 67 + by, 5.6, 47, 67 + by, 5.6, 6, 's')
    else:
        k.cap(41, 72 + by, 8.6, 41, 86, 8.6, 0, 'a')
        k.cap(33.6, 79.5 + by, 2.6, 49, 79.5 + by, 2.6, 10, 'l'); k.ball(46, 79.5 + by, 2.4, 11, 'g')
        k.line([(33, 91), (41, 94), (49, 91)], 'c', 1.3)
        if out == 'coat':   # tails flapping behind
            k.cap(34, 70 + by, 7.6, 26 - sw, 95, 5.6, -6, 'b'); k.line([(46, 66 + by), (49, 90)], 'g', 1)
    if sp.get('apron'):
        k.poly([(44, 70 + by), (50, 70 + by), (52, 95), (44, 96)], 'p'); k.line([(36, 72 + by), (50, 72 + by)], 'p', 1.2)
    if sp.get('cape'):
        k.cap(34, 66 + by, 7, 24 - sw, 92, 5.4, -9, 'b'); k.cap(36, 66 + by, 7, 30 - sw, 93, 6, -9, 'b')
    if sp.get('pack'):
        k.cap(30, 64 + by, 10, 28, 80 + by, 9.4, -4, 'l'); k.cap(22, 56 + by, 4.6, 38, 56 + by, 4.6, -3, 'b')
        k.line([(36, 62 + by), (44, 72 + by)], 'l', 1.6); k.ball(20, 70 + by, 3.4, -2, 'g')
    k.cap(39, 68 + by, 8, 43, 68 + by, 8, 2, 'a' if out != 'armor' else 's')
    # the arms: the far one swings behind, the near one ahead or holds the trade
    sw2 = 6 * math.sin(TAU * q) if walk else 0
    k.cap(38, 69 + by, 4.6, 36 + sw2, 80 + by, 4, -4, 'a' if out != 'armor' else 's'); k.ball(36 + sw2 * 1.1, 83 + by, 3.2, -3, 'k')
    hx, hy = hand(sp, q, walk, by, pose)
    k.cap(42, 69 + by, 4.8, hx, hy, 4.2, 9, 'a' if out != 'armor' else 's'); k.ball(hx + (hx - 42) * .18, hy + (hy - 69) * .14, 3.4, 10, 'k')
    prop(k, sp.get('prop'), hx, hy, q, by, pose)

def hand(sp, q, walk, by, pose):
    pr = sp.get('prop')
    # what's held upright is held out in front, clear of the head
    if pr in ('lantern', 'halberd', 'parasol', 'staff'): return 57, 76 + by
    if pr == 'basket': return 50, 82 + by
    if pr in ('book', 'mug', 'wares'): return (52, 70 + by) if pose != 1 else (55, 62 + by)
    if pr == 'bread': return 47, 76 + by
    if pr == 'lute': return (49, 77) if pose != 1 else (50, 82)
    if pr == 'hammer': return (49, 62) if pose == 1 else (53, 80)
    if pr == 'ball': return (51, 76 + by)
    return 46 - 6 * math.sin(TAU * q) * (1 if walk else 0), 80 + by

def prop(k, pr, hx, hy, q, by, pose):
    if pr == 'lantern':     # the lamplighter's pole, a star-lantern swinging from its crook
        sw = math.sin(TAU * q) * 3
        k.rod([(hx - 1, 100), (hx + 3, 22)], 1.3, 16, 'l'); k.rod([(hx + 3, 22), (hx + 9, 18.6), (hx + 13, 22)], 1.1, 17, 'l')
        lx = hx + 13 + sw; k.rod([(hx + 13, 22), (lx, 27)], .6, 17, 's')
        k.cap(lx, 28, 2.4, lx, 29, 2.4, 22, 'g'); k.poly([(lx - 4, 30), (lx + 4, 30), (lx + 5, 41), (lx - 5, 41)], 'Y'); k.poly([(lx - 2, 32), (lx + 2, 32), (lx + 2.4, 39), (lx - 2.4, 39)], 'Z')
        k.cap(lx - 5.6, 42, 1.6, lx + 5.6, 42, 1.6, 22, 'g')
    elif pr == 'halberd':
        k.rod([(hx, 101), (hx + 2, 8)], 1.2, 16, 'l'); k.poly([(hx + 2, 14), (hx + 12, 10), (hx + 14, 20), (hx + 2, 22)], 's')
        k.poly([(hx, 8), (hx + 2, -2), (hx + 4, 8), (hx + 2, 12)], 'Y'); k.poly([(hx + 1.2, 6), (hx + 2, 1), (hx + 2.8, 6)], 'Z')
    elif pr == 'parasol':
        k.rod([(hx, hy + 4), (hx + 4, 12)], .8, 16, 'g')
        pts = [(hx + 4 + 24 * math.cos(math.pi + i / 12 * math.pi), 20 + 10 * math.sin(math.pi + i / 12 * math.pi)) for i in range(13)]
        k.poly(pts + [(hx + 28, 22), (hx - 20, 22)], 'c')
        for i in (2, 6, 10): k.line([(hx + 4, 10.4), pts[i]], 'b', .9)
        k.line([(hx - 20, 21), (hx + 28, 21)], 'b', 1.3)
    elif pr == 'staff':
        k.rod([(hx, 101), (hx + 1, 27), (hx - 2, 22), (hx - 1, 18)], 1.2, 16, 'l'); k.ball(hx + 3, 21, 3.4, 18, 'g')
    elif pr == 'basket':
        k.cap(hx - 6, hy + 4, 6.6, hx + 6, hy + 4, 6.6, 14, 'l'); k.rod([(hx - 7, hy), (hx, hy - 7), (hx + 7, hy)], .7, 13, 'l')
        for i, (a, b) in enumerate(((-5, -2), (-1, -4), (3, -2), (6, -3))): k.ball(hx + a, hy + b + 2, 2.4, 19, 'p'); k.poly([(hx + a - 1.6, hy + b + .4), (hx + a + 1.6, hy + b + .4), (hx + a, hy + b + 3.4)], '1234'[i])
    elif pr == 'book':
        k.poly([(hx - 2, hy - 8), (hx + 7, hy - 6), (hx + 7, hy + 6), (hx - 2, hy + 4)], 'b'); k.poly([(hx - .6, hy - 6.6), (hx + 5.6, hy - 5), (hx + 5.6, hy + 4.6), (hx - .6, hy + 3)], 'p')
        k.line([(hx + .6, hy - 3.6), (hx + 4.6, hy - 2.6)], 'B', .6); k.line([(hx + .6, hy - .6), (hx + 4.6, hy + .4)], 'B', .6)
    elif pr == 'bread':
        for i in range(3): k.cap(hx - 6 + i * 2, hy - 2 - i * 3.4, 2.6, hx + 9 + i * 2, hy - 7 - i * 3.4, 2.8, 12 + i, 'g')
        for i in range(3):
            for j in range(3): k.line([(hx - 1 + i * 2 + j * 4, hy - 6 - i * 3.4 - j * 1.3), (hx + 1 + i * 2 + j * 4, hy - 3.6 - i * 3.4 - j * 1.3)], 'z', .6)
    elif pr == 'mug':
        k.cap(hx + 3, hy - 4, 3.6, hx + 3, hy + 2, 3.6, 13, 'l'); k.cap(hx + 3, hy - 6, 3.2, hx + 3, hy - 6, 3.2, 15, 'p')
        k.rod([(hx + 6, hy - 3), (hx + 9, hy - 2), (hx + 8, hy + 2), (hx + 6, hy + 1)], .7, 13, 'l')
    elif pr == 'wares':      # a star-fruit held out on the palm
        k.ball(hx + 4, hy - 4, 3.4, 14, 'g'); k.poly([(hx + 4, hy - 9), (hx + 5.4, hy - 5.6), (hx + 9, hy - 4.4), (hx + 5.4, hy - 3), (hx + 4, hy + .6), (hx + 2.6, hy - 3), (hx - 1, hy - 4.4), (hx + 2.6, hy - 5.6)], 'Y')
    elif pr == 'lute':
        k.cap(40, 82, 7.6, 46, 79, 6.6, 14, 'l'); k.ell(43, 81, 2, 2, 'B'); k.rod([(46, 79), (64, 62)], 1.2, 15, 'l'); k.cap(63, 61, 1.8, 67, 58, 1.8, 16, 'l')
        k.line([(38, 85), (64, 62)], 'p', .5)
    elif pr == 'hammer':
        if pose == 1: k.rod([(hx, hy), (hx + 5, hy - 12)], 1.1, 15, 'l'); k.cap(hx + 1, hy - 14, 2.8, hx + 10, hy - 11, 2.8, 16, 's')
        else: k.rod([(hx, hy), (hx + 10, hy + 6)], 1.1, 15, 'l'); k.cap(hx + 9, hy + 1, 2.8, hx + 12, hy + 10, 2.8, 16, 's')
    elif pr == 'ball':
        k.ball(hx + 4, hy - 1, 4, 14, 'c'); k.line([(hx + 1, hy - 3), (hx + 7, hy + 1)], 'p', .8)

def person(sp, p=None, pose=None):
    HAT[0] = sp.get('hat'); k = TK(); body(k, sp, p, pose); head(k, sp)
    return k.render()

# ---- palettes: a ramp from each base color
def mix(a, b, t):
    A = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; B = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02x%02x%02x' % tuple(round(x + (y - x) * t) for x, y in zip(A, B))
def ramp(c, letters, lo=.55, hi=.32):
    n = len(letters)
    return {ch: (mix(c, '#140c24', lo * (1 - i / (n - 1) * 2)) if i < (n - 1) / 2 else mix(c, '#fff8f0', hi * (i - (n - 1) / 2) / ((n - 1) / 2))) for i, ch in enumerate(letters)}
def palette(sp):
    c = sp['col']; P = {'o': '#1a1226', 'e': '#2a1a2a', 'w': '#ffffff', 'B': mix(c['h'], '#140c24', .4), 'J': '#f0a08a', 'u': '#8a4a4a', 'Y': '#ffd27a', 'Z': '#fff6d8',
                        '1': '#ff6a8a', '2': '#ffe070', '3': '#8ad0ff', '4': '#a8f070'}
    for m, key in (('k', 'k'), ('h', 'h'), ('a', 'a'), ('b', 'b'), ('c', 'c'), ('l', 'l'), ('s', 's'), ('g', 'g'), ('p', 'p')):
        P.update(ramp(c.get(key, {'l': '#7a5232', 's': '#a8acc0', 'g': '#e0b040', 'p': '#f2e6cc'}.get(key, '#888888')), ka.RAMP[m]))
    P['I'] = P['I'] if 'I' in P else c['h']
    return P

HAT = [None]
SHEET = '/root/src/bm/13/townfolk.webp'
SKIN = ['#f6d2b0', '#e0a880', '#b87850', '#8a5434']
# the people of Lumen: who they are, what they wear, what they carry
FOLK = {
    'lamplighter': dict(hat='tall', hair='short', beard=True, old=True, outfit='coat', prop='lantern', col=dict(k=SKIN[0], h='#d8d4e0', a='#3a3060', b='#2a2448', c='#e0b040')),
    'florist':     dict(hair='braid', hat='wide', outfit='dress', prop='basket', smile=True, col=dict(k=SKIN[1], h='#a8502a', a='#7ab0e0', b='#5a3a2a', c='#e0c070')),
    'peddler':     dict(hair='curly', outfit='tunic', pack=True, prop=None, col=dict(k=SKIN[2], h='#2a1a14', a='#6a8a3a', b='#5a4a3a', c='#c8a050')),
    'child':       dict(hair='tuft', hat='cap', outfit='tunic', prop='ball', smile=True, stride=1.25, col=dict(k=SKIN[0], h='#e0a040', a='#d84a4a', b='#3a4a7a', c='#ffffff')),
    'guard':       dict(hat='helm', hair='short', outfit='armor', prop='halberd', col=dict(k=SKIN[3], h='#1a1210', a='#6a4ab8', b='#4a4258', c='#e0b040', s='#b8bcd0')),
    'scholar':     dict(hat='hood', hair='short', glasses=True, outfit='robe', prop='book', col=dict(k=SKIN[1], h='#6a4a30', a='#3a6a6a', b='#2a3a40', c='#c8b070')),
    'noble':       dict(hair='bun', outfit='dress', prop='parasol', cape=True, smile=True, col=dict(k=SKIN[0], h='#f0d890', a='#c85a8a', b='#7a2a5a', c='#fff0f4')),
    'baker':       dict(hat='kerchief', hair='short', outfit='tunic', apron=True, prop='bread', smile=True, col=dict(k=SKIN[2], h='#3a2418', a='#c88a4a', b='#6a4a3a', c='#f4ecdc', p='#f4ecdc', g='#c8803a')),
    'elder':       dict(hair='bald', beard=True, old=True, outfit='robe', prop='staff', col=dict(k=SKIN[1], h='#eeeef4', a='#8a6ab8', b='#4a3a6a', c='#e0d0a0')),
}
# those who stand at their work, 2 frames
KEEP = {
    'innkeeper': dict(hair='bald', beard=True, outfit='tunic', apron=True, prop='mug', smile=True, col=dict(k=SKIN[1], h='#a8502a', a='#5a7a4a', b='#4a3a2a', c='#f4ecdc', p='#f4ecdc')),
    'seller':    dict(hair='long', hat='scarf', outfit='dress', prop='wares', smile=True, col=dict(k=SKIN[2], h='#1a1214', a='#e8a83a', b='#7a4a2a', c='#d84a5a')),
    'archivist': dict(hair='bun', glasses=True, old=True, outfit='robe', prop='book', col=dict(k=SKIN[0], h='#c8c8d8', a='#4a3a7a', b='#2a2448', c='#e0b040')),
    'smith':     dict(hair='short', beard=True, outfit='tunic', apron=True, prop='hammer', col=dict(k=SKIN[3], h='#1a1210', a='#7a3a2a', b='#3a3038', c='#e0a040', p='#5a4a40')),
    'bard':      dict(hat='beret', hair='curly', outfit='coat', prop='lute', smile=True, col=dict(k=SKIN[1], h='#5a2a1a', a='#3a8a6a', b='#2a5a4a', c='#c8503a')),
}
def frames():
    F = {}
    for n, sp in FOLK.items():
        for i in range(4): F[n + str(i)] = person(sp, i / 4)
    for n, sp in KEEP.items():
        for i in range(2): F[n + str(i)] = person(sp, None, i)
    return F
def img(rows, pl):
    im = Image.new('RGBA', (len(rows[0]), len(rows)))
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            if c != '.': q = pl[c]; im.putpixel((x, y), tuple(int(q[i:i + 2], 16) for i in (1, 3, 5)) + (255,))
    return im
def pal_of(name): return palette(FOLK.get(name) or KEEP[name])
if __name__ == '__main__':
    from multiprocessing import Pool
    jobs = [(n, sp, i / 4, None) for n, sp in FOLK.items() for i in range(4)] + [(n, sp, None, i) for n, sp in KEEP.items() for i in range(2)]
    only = sys.argv[1:]
    if only: jobs = [j for j in jobs if j[0] in only]
    with Pool(8) as pool: rows = pool.starmap(person, [(sp, p, pose) for _, sp, p, pose in jobs])
    F = {}
    for (n, sp, p, pose), r in zip(jobs, rows): F[n + str(int(p * 4) if p is not None else pose)] = r
    if not only:
        json.dump(F, open('town.json', 'w'))
        # the game's sheet: a row per person (the walkers', then those at work), 4 frames of 70 x 87 a row, a clear
        # pixel round each; lossless WebP
        import io
        order = list(FOLK) + list(KEEP); sheet = Image.new('RGBA', (4 * (PW + 2), len(order) * (PH + 2)))
        for j, n in enumerate(order):
            for i in range(4):
                if n + str(i) in F: sheet.paste(img(F[n + str(i)], pal_of(n)), (i * (PW + 2) + 1, j * (PH + 2) + 1))
        sheet.save(SHEET, 'WEBP', lossless=True, quality=100, method=6)
    z = 3; names = list(dict.fromkeys(j[0] for j in jobs)); im = Image.new('RGB', (PW * z * 4, PH * z * len(names)), '#38342f')
    for j, n in enumerate(names):
        pl = pal_of(n)
        for i in range(4):
            if n + str(i) in F: q = img(F[n + str(i)], pl).resize((PW * z, PH * z), Image.NEAREST); im.paste(q, (i * PW * z, j * PH * z), q)
    im.save('shots/town.png'); print('rendered', len(F))
