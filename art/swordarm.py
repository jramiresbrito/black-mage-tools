# the Knight's sword arm, in parts drawn by the same lit capsules as he is, so it looks like the arms on the bench:
#   U  the upper arm: mail, with a plate over it               } each lit at N angles, its joint at the middle of
#   F  the forearm: the vambrace, a dark band, the gold cuff,   } its picture: the game picks the nearest angle and
#      and the gauntlet                                         } puts them end to end, so no pixel is turned
#   C  the couter, over the elbow, with its gold rivet
#   G  the gauntlet alone, for when his back's turned and only his fist shows
#   P  the shoulder's pauldron as each picture of him shows it, cut out of that picture, to lie over the arm
# Sizes are the shield arm's (knightart.shieldarm): an arm as long as the old one, 2.9 + 2.9 old pixels.
# Units: 3 to an old pixel; R (1.2) to one of his fine pixels. Angles: degrees on the screen, 0 to the right, 90 down.
import math, json, os
import knightart as ka
from knightart import K, R

N = 24                      # angles: 15 degrees apart
L1, L2 = 8.7, 8.7           # shoulder to elbow, elbow to the fist's middle
B = 24                      # a part's picture, in fine pixels, its joint at the middle
C0 = B * R / 2

def dirv(a): return math.cos(math.radians(a)), math.sin(math.radians(a))

def upper(a):
    k = K(); ux, uy = dirv(a); ex, ey = C0 + L1 * ux, C0 + L1 * uy
    # mail from under the pauldron to the elbow, a plate over its upper part
    k.cap(C0, C0, 4.4, ex, ey, 3.9, 11, 'c')
    k.cap(C0 + L1 * .1 * ux, C0 + L1 * .1 * uy, 4.7, C0 + L1 * .62 * ux, C0 + L1 * .62 * uy, 4.4, 12, 's')
    return k.render(B, B)

def fore(a):
    k = K(); ux, uy = dirv(a); hx, hy = C0 + L2 * ux, C0 + L2 * uy
    k.cap(C0, C0, 4.2, hx, hy, 3.6, 14, 's')
    for f, c, w in ((.36, 'B', 1), (.64, 'y', 1.6)):
        px, py = C0 + L2 * f * ux, C0 + L2 * f * uy
        k.line([(px - uy * 4.2, py + ux * 4.2), (px + uy * 4.2, py - ux * 4.2)], c, w)
    k.ball(hx, hy, 4.2, 18, 's')
    return k.render(B, B)

def couter():
    "10 fine pixels, the elbow at the middle, a pixel's corner, as the parts' joints are"
    k = K(); c = 10 * R / 2
    k.ball(c, c, 4.3, 16, 's'); k.ell(c, c, 1.4, 1.4, 'y'); k.ell(c - .45, c - .45, .7, .7, 'z')
    return k.render(10, 10)

def fist():
    k = K(); c = 10 * R / 2
    k.ball(c, c, 4.2, 18, 's')
    return k.render(10, 10)

# the pauldron on his sword side, in each picture of him that shows that arm: the pixels his picture has only because
# of it (drawn again without it, the rest stays). Pictures, as the game numbers them: F FW FX FN B BW BX S0 S1 S2 S3 L U T.
# F- and FW-: the one on his shield side, for the spin, which turns him round every eighth of it
KN = 'F FW FX FN B BW BX S0 S1 S2 S3 L U T'.split()
WITH_ARM = ['F', 'FW', 'FX', 'S0', 'S1', 'S2', 'S3', 'L', 'U', 'T']

def without_pauldron(side, fn, *a):
    real = ka.pauldron
    def p(k, x, y, q, z=9):
        if q != side: real(k, x, y, q, z)
    ka.pauldron = p
    try: return fn(*a)
    finally: ka.pauldron = real

def pauldrons(released, keys=KN + ['F-', 'FW-']):
    "for each picture: its left, top and rows, or None"
    makers = {'F': (ka.front,), 'FW': (ka.front, 1), 'FX': (ka.front, -1), 'S0': (ka.side, 0), 'S1': (ka.side, .25),
              'S2': (ka.side, .5), 'S3': (ka.side, .75), 'L': (ka.side, None, 1), 'U': (ka.side, None, -.5), 'T': (ka.sit,)}
    out = {}
    for key in keys:
        side = -1 if key.endswith('-') else 1; pic = key.rstrip('-')
        if pic not in WITH_ARM: out[key] = None; continue
        fn, *a = makers[pic]
        full, bare = fn(*a), without_pauldron(side, fn, *a)
        rel = released[pic]
        at = lambda rows, x, y: rows[y][x] if y < len(rows) and x < len(rows[y]) else '.'
        pts = [(x, y) for y in range(len(full)) for x in range(len(full[y])) if full[y][x] != bare[y][x] and at(rel, x, y) != '.']
        x0, y0 = min(p[0] for p in pts), min(p[1] for p in pts); x1, y1 = max(p[0] for p in pts), max(p[1] for p in pts)
        keep = set(pts)
        rows = [''.join(at(rel, x, y) if (x, y) in keep else '.' for x in range(x0, x1 + 1)) for y in range(y0, y1 + 1)]
        same = sum(at(rel, x, y) == full[y][x] for x, y in pts)
        out[key] = {'x': x0, 'y': y0, 'rows': rows, 'same': same, 'n': len(pts)}
    return out

def build(old=None):
    "old: the last build, whose parts are kept where nothing they're made from changed (drawing all takes minutes)"
    here = os.path.dirname(os.path.abspath(__file__))
    released = json.load(open(os.path.join(here, 'knight.json')))
    angles = [i * 360 / N for i in range(N)]
    same = old and (old['N'], old['L1'], old['L2'], old['B']) == (N, L1, L2, B) and os.environ.get('ARM_ALL') != '1'
    P = dict(old['P']) if same else {}
    P.update(pauldrons(released, [k for k in KN + ['F-', 'FW-'] if k not in P]))
    return {'N': N, 'L1': L1, 'L2': L2, 'B': B, 'U': old['U'] if same else [upper(a) for a in angles],
            'F': old['F'] if same else [fore(a) for a in angles], 'C': couter(), 'G': fist(), 'P': P}

if __name__ == '__main__':
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'swordarm.json')
    A = build(json.load(open(out)) if os.path.exists(out) else None)   # ARM_ALL=1 draws every part again
    json.dump(A, open(out, 'w'))
    for k, v in A['P'].items():
        if v: print(k, 'pauldron at', v['x'], v['y'], '%dx%d' % (len(v['rows'][0]), len(v['rows'])), 'same as drawn now: %d/%d' % (v['same'], v['n']))
