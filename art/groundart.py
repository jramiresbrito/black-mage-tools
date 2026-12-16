# Lumen's ground, isometric (13.0): one diamond tile per kind of ground, 48 x 24 of the hero's pixels at 2 to one
# (96 x 48), clear outside the diamond. Paving in iso flagstones; the plazas' pale mosaic with a star at each tile's
# heart; lawn with tufts and a few flowers; the canal's water (the game adds its moving glints); a bridge's planks.
#   python3 groundart.py  -> /root/src/bm/13/g_<kind>.webp and shots/ground.png
import random, os
from PIL import Image, ImageDraw
S, TW, TH = 2, 48, 24
W, H = TW * S, TH * S
SS = 4   # drawn 4 times bigger, then shrunk: smooth edges
def P(u, v):   # a point at (u, v) across the tile (0..1 along its x side, 0..1 along its y side), in the big picture
    return ((W / 2 + (u - v) * W / 2) * SS, ((u + v) * H / 2) * SS)
def quad(d, u0, v0, u1, v1, col):
    d.polygon([P(u0, v0), P(u1, v0), P(u1, v1), P(u0, v1)], fill=col)
def sh(c, k): return tuple(max(0, min(255, int(x * k))) for x in c[:3]) + (255,)
def tile(fn):
    im = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(im); fn(d, random.Random(13))
    return im.resize((W, H), Image.LANCZOS)
def paving(d, r):
    base = (0x62, 0x5a, 0x7e)
    quad(d, 0, 0, 1, 1, sh(base, 0.72))
    for j in range(3):
        for i in range(3):
            c = sh(base, 0.92 + 0.14 * r.random()); g = 0.04
            quad(d, i / 3 + g, j / 3 + g, (i + 1) / 3 - g, (j + 1) / 3 - g, c)
            quad(d, i / 3 + g, j / 3 + g, (i + 1) / 3 - g, j / 3 + 0.08, sh(c, 1.12))
def mosaic(d, r):
    base = (0x9a, 0x8c, 0xc4)
    quad(d, 0, 0, 1, 1, sh(base, 0.78))
    for j in range(2):
        for i in range(2):
            c = sh(base, 0.95 + 0.1 * r.random()); quad(d, i / 2 + 0.03, j / 2 + 0.03, (i + 1) / 2 - 0.03, (j + 1) / 2 - 0.03, c)
    # a four-pointed star of gold at its heart
    pts = [P(0.5, 0.2), P(0.56, 0.44), P(0.8, 0.5), P(0.56, 0.56), P(0.5, 0.8), P(0.44, 0.56), P(0.2, 0.5), P(0.44, 0.44)]
    d.polygon(pts, fill=(0xe8, 0xc8, 0x70, 255))
    d.polygon([P(0.5, 0.36), P(0.53, 0.47), P(0.64, 0.5), P(0.53, 0.53), P(0.5, 0.64), P(0.47, 0.53), P(0.36, 0.5), P(0.47, 0.47)], fill=(0xff, 0xf0, 0xb8, 255))
def grass(d, r):
    quad(d, 0, 0, 1, 1, (0x4a, 0x8a, 0x52, 255))
    for k in range(70):
        u, v = r.random(), r.random(); x, y = P(u, v)
        c = r.choice([(0x3a, 0x74, 0x44, 255), (0x5c, 0xa0, 0x5e, 255), (0x6c, 0xb4, 0x68, 255)])
        d.line([(x, y), (x + r.uniform(-4, 4), y - r.uniform(8, 16))], fill=c, width=5)
    for k in range(3):
        u, v = 0.15 + 0.7 * r.random(), 0.15 + 0.7 * r.random(); x, y = P(u, v)
        d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=r.choice([(0xff, 0x9a, 0xc0, 255), (0xff, 0xf0, 0x90, 255), (0xff, 0xff, 0xff, 255)]))
def water(d, r):
    quad(d, 0, 0, 1, 1, (0x3a, 0x62, 0xb0, 255))
    quad(d, 0.0, 0.0, 1, 0.5, (0x42, 0x6e, 0xbc, 255))
    for k in range(5):
        u, v = r.random(), r.random(); x, y = P(u, v)
        d.line([(x - 14, y), (x + 14, y)], fill=(0x8a, 0xb8, 0xf0, 255), width=4)
def bridge(d, r):
    quad(d, 0, 0, 1, 1, (0x3a, 0x62, 0xb0, 255))
    for i in range(6):
        c = (0xa8, 0x78, 0x4a, 255) if i % 2 == 0 else (0x98, 0x6a, 0x40, 255)
        quad(d, i / 6 + 0.01, 0, (i + 1) / 6 - 0.01, 1, c)
        quad(d, i / 6 + 0.01, 0, i / 6 + 0.04, 1, (0xc8, 0x98, 0x64, 255))
    quad(d, 0, 0, 0.06, 1, (0x6a, 0x4a, 0x2a, 255)); quad(d, 0.94, 0, 1, 1, (0x6a, 0x4a, 0x2a, 255))
OUT = '/root/src/bm/13'
tot = 0; sheet = Image.new('RGBA', (W * 5, H), (40, 30, 60, 255))
for n, (k, fn) in enumerate((('pave', paving), ('mosaic', mosaic), ('grass', grass), ('water', water), ('bridge', bridge))):
    im = tile(fn); p = f'{OUT}/g_{k}.webp'; im.save(p, 'WEBP', lossless=True, quality=100, method=6); tot += os.path.getsize(p)
    sheet.alpha_composite(im, (n * W, 0))
sheet.resize((W * 5 * 3, H * 3), Image.NEAREST).save('shots/ground.png'); print(tot, 'bytes')
