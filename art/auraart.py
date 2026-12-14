# The Paladin's aura: a sigil of light painted once, to lie on the floor about him and turn. Two layers, each a
# square texture with real bloom (white-hot lines, a gold glow round them), so the game draws it in a call each:
#   ring: two outer circles, a band of runes between them, four orbs on the band, a dotted circle within
#   sun:  a star of eight rays drawn in double outline (the four long ones reach past the ring), a cross in a
#         ring at its heart with short rays round it: the gold sun of his tabard, laid on the ground
# Both share one scale: U pixels to the aura's reach, on a 1024 canvas, so the game draws each at the same size.
#   python3 auraart.py <out dir>     -> aura-ring.webp, aura-sun.webp, aura-preview.png
import sys, math, random
from PIL import Image, ImageDraw, ImageFilter
S, U, OUT = 1024, 380, 400
C = S / 2
def P(r, a): return (C + r * U * math.cos(a), C + r * U * math.sin(a))
def circ(d, r, w): d.ellipse([C - r * U, C - r * U, C + r * U, C + r * U], outline=255, width=w)
def poly(d, pts, w): d.line(pts + [pts[0]], fill=255, width=w, joint='curve')
def rune(d, a, rng):
    # a rune of two or three strokes, upright to the ring: a stem and branches, seeded so it's the same each time
    r0, r1 = 0.835, 0.935; h = (r1 - r0)
    t = (-math.sin(a), math.cos(a))           # along the ring
    def at(u, v):                              # u across (along the ring), v up (outward), in the rune's box
        p = P(r0 + h * (0.5 + v), a); return (p[0] + t[0] * u * h * U, p[1] + t[1] * u * h * U)
    w = 4
    d.line([at(0, -0.42), at(0, 0.42)], fill=255, width=w)
    for _ in range(rng.choice([1, 2, 2])):
        y0 = rng.choice([-0.3, -0.05, 0.2]); s = rng.choice([-1, 1]); y1 = y0 + rng.choice([-0.25, 0.25])
        d.line([at(0, y0), at(s * 0.34, y1)], fill=255, width=w)
def ring_layer():
    m = Image.new('L', (S, S), 0); d = ImageDraw.Draw(m)
    circ(d, 1.0, 7); circ(d, 0.965, 3); circ(d, 0.80, 5); circ(d, 0.775, 2)
    rng = random.Random(12)
    for k in range(32):
        a = 2 * math.pi * k / 32
        if (k + 4) % 8 in (0, 7, 1): continue  # room for the orbs, on the diagonals
        rune(d, a + math.pi / 32, rng)
    for k in range(4):
        a = 2 * math.pi * k / 4 + math.pi / 4
        x, y = P(0.885, a); r = 0.062 * U
        d.ellipse([x - r, y - r, x + r, y + r], outline=255, width=5)
        r2 = 0.022 * U; d.ellipse([x - r2, y - r2, x + r2, y + r2], fill=255)
    for k in range(40):
        x, y = P(0.62, 2 * math.pi * k / 40); r = 0.011 * U
        d.ellipse([x - r, y - r, x + r, y + r], fill=255)
    return m
def sun_layer():
    m = Image.new('L', (S, S), 0); d = ImageDraw.Draw(m)
    def star(k):
        pts = []
        for i in range(16):
            a = 2 * math.pi * i / 16 - math.pi / 2
            r = (1.1 if i % 4 == 0 else 0.7 if i % 4 == 2 else 0.33) * k
            pts.append(P(r, a))
        return pts
    poly(d, star(1.0), 6); poly(d, star(0.84), 3)
    circ(d, 0.25, 6); circ(d, 0.205, 3)
    for k in range(12):
        a = 2 * math.pi * k / 12 + math.pi / 12
        d.line([P(0.29, a), P(0.36 if k % 3 else 0.4, a)], fill=255, width=4)
    for a in (0, math.pi / 2, math.pi, 3 * math.pi / 2):
        d.line([P(0, a), P(0.15, a)], fill=255, width=7)
    return m
def light(m):
    # an amber haze, a gold glow over it, the white-hot lines over both: each a flat color through its own alpha
    def lay(col, alpha):
        im = Image.new('RGBA', (S, S), col + (0,)); im.putalpha(alpha); return im
    g1 = m.filter(ImageFilter.GaussianBlur(7)).point(lambda v: min(255, int(v * 2.4)))
    g2 = m.filter(ImageFilter.GaussianBlur(22)).point(lambda v: min(190, int(v * 2.0)))
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    im.alpha_composite(lay((255, 140, 30), g2)); im.alpha_composite(lay((255, 200, 80), g1)); im.alpha_composite(lay((255, 251, 232), m))
    return im.resize((OUT, OUT), Image.LANCZOS)
if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    r, s = light(ring_layer()), light(sun_layer())
    r.save(f'{out}/aura-ring.webp', quality=78, method=6); s.save(f'{out}/aura-sun.webp', quality=78, method=6)
    bg = Image.new('RGBA', (OUT * 2 + 20, OUT), (40, 34, 44, 255))
    both = Image.new('RGBA', (OUT, OUT)); both.alpha_composite(r); both.alpha_composite(s)
    bg.alpha_composite(both, (0, 0))
    sq = both.resize((OUT, int(OUT * 0.55))); bg.alpha_composite(sq, (OUT + 20, (OUT - sq.height) // 2))
    bg.save(f'{out}/aura-preview.png')
    import os
    print('ring', os.path.getsize(f'{out}/aura-ring.webp'), 'sun', os.path.getsize(f'{out}/aura-sun.webp'))
