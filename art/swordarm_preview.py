# previews of the sword arm (swordarm.json) on the Knight's pictures, posed as the game poses it: the shoulder under the
# pauldron, the fist where the pose wants it, the elbow found between them, each part at its nearest angle
#   python3 swordarm_preview.py out.png
import json, math, sys, os
from PIL import Image, ImageDraw
import knightart as ka
here = os.path.dirname(os.path.abspath(__file__))
A = json.load(open(os.path.join(here, 'swordarm.json'))); KJ = json.load(open(os.path.join(here, 'knight.json')))
P = {k: tuple(int(v[i:i + 2], 16) for i in (1, 3, 5)) for k, v in ka.PAL.items()}
N, B = A['N'], A['B']; STEP = 360 / N
R = ka.R
L1, L2 = A['L1'] / 3, A['L2'] / 3          # in old pixels (mpx)
PX = 0.4                                    # an old pixel is 2.5 fine ones
def to_px(x, y): return (x + 2) / PX, (y + 2.667) / PX
# the shoulder, in each picture: under the middle of its pauldron (fine pixels)
def shoulder(key):
    p = A['P'][key]; return p['x'] + len(p['rows'][0]) / 2 + 0.2, p['y'] + len(p['rows']) / 2 + 1.6

def arm(key, tgt, blade_deg):
    "the game's arm (p87): returns the parts' angles, the shoulder and elbow (fine pixels) and the fist (old pixels)"
    p = A['P'][key]
    sxf, syf = p['x'] + len(p['rows'][0]) / 2 + 0.2, p['y'] + len(p['rows']) / 2 + 1.6
    shX, shY = sxf * PX - 2, syf * PX - 2.667
    tx, ty = tgt; l = 2.9
    dx, dy = tx - shX, ty - shY; dd = max(0.1, math.hypot(dx, dy)); dc = min(dd, 2 * l - 0.02)
    ah = dc / 2; hh = math.sqrt(max(0, l * l - ah * ah)); ux, uy = dx / dd, dy / dd
    e1 = (shX + ux * ah - uy * hh, shY + uy * ah + ux * hh); e2 = (shX + ux * ah + uy * hh, shY + uy * ah - ux * hh)
    e = e1 if e1[0] + 1.15 * e1[1] >= e2[0] + 1.15 * e2[1] else e2
    iU = round(math.degrees(math.atan2(e[1] - shY, e[0] - shX)) / 15 + 24) % 24
    sxP, syP = round(sxf), round(syf)
    exP = round(sxP + 7.25 * math.cos(math.radians(iU * 15))); eyP = round(syP + 7.25 * math.sin(math.radians(iU * 15)))
    iF = round(math.degrees(math.atan2(ty - (eyP * PX - 2.667), tx - (exP * PX - 2))) / 15 + 24) % 24
    hx = exP + 7.25 * math.cos(math.radians(iF * 15)); hy = eyP + 7.25 * math.sin(math.radians(iF * 15))
    return iU, iF, (sxP, syP), (exP, eyP), (hx, hy), (shX, shY)

def pose(key, tgt, blade_deg, swoosh=None, z=6, behind=None):
    iU, iF, (sxP, syP), (exP, eyP), (hx, hy), _ = arm(key, tgt, blade_deg)
    W, H = 110, 100; im = Image.new('RGBA', (W, H), (90, 42, 48, 255))
    def put(rows, ox, oy):
        for y, r in enumerate(rows):
            for x, c in enumerate(r):
                if c != '.' and 0 <= x + ox < W and 0 <= y + oy < H: im.putpixel((x + ox, y + oy), P[c] + (255,))
    OX, OY = 10, 6
    put(KJ[key.rstrip('-')], OX, OY)
    d2 = ImageDraw.Draw(im)
    bv = (math.cos(math.radians(blade_deg)), math.sin(math.radians(blade_deg)))
    bl = 17 * 0.8 / PX; g = (hx + OX, hy + OY)
    if swoosh:
        r = 13 * 0.8 / PX; d2.arc([g[0] - r, g[1] - r, g[0] + r, g[1] + r], swoosh[0], swoosh[1], fill=(230, 230, 240), width=2)
    d2.line([g, (g[0] + bv[0] * bl, g[1] + bv[1] * bl)], fill=(10, 8, 18), width=5)
    d2.line([g, (g[0] + bv[0] * bl, g[1] + bv[1] * bl)], fill=(216, 220, 232), width=3)
    d2.line([(g[0] - bv[0] * 9, g[1] - bv[1] * 9), g], fill=(106, 66, 38), width=3)
    gx, gy = g[0] + bv[0] * 3.7, g[1] + bv[1] * 3.7
    d2.line([(gx - bv[1] * 8, gy + bv[0] * 8), (gx + bv[1] * 8, gy - bv[0] * 8)], fill=(216, 160, 50), width=3)
    if behind is None: behind = False
    if behind: put(KJ[key], OX, OY)          # wound up: the sword behind his head, the arm in front of it
    put(A['U'][iU], sxP - 12 + OX, syP - 12 + OY)
    put(A['F'][iF], exP - 12 + OX, eyP - 12 + OY)
    put(A['C'], exP - 5 + OX, eyP - 5 + OY)
    p = A['P'][key]; put(p['rows'], p['x'] + OX, p['y'] + OY)
    return im.resize((W * z, H * z), Image.NEAREST)

def strike(key, th_u, kS, all_=False):
    "the strike as the game swings it: the blade's sweep (as before), the fist round the shoulder behind it"
    sw0, sw1 = (0, 360) if all_ else (max(-110, -95 - th_u) if key in ('U', 'L') else -110, 55)
    swp = sw0 if kS < 0.25 else lerp(sw0, sw1, (kS - 0.25) / 0.3) if kS < 0.55 else sw1
    p = A['P'][key]; shX = (p['x'] + len(p['rows'][0]) / 2 + 0.2) * PX - 2; shY = (p['y'] + len(p['rows']) / 2 + 1.6) * PX - 2.667
    th = th_u + (0 if all_ else swp * (WIND if swp < 0 else 0.45))
    tgt = (shX + 4.9 * math.cos(math.radians(th)), shY + 4.9 * math.sin(math.radians(th)))
    return key, tgt, th_u + swp, ((th_u + sw0), (th_u + swp)) if kS >= 0.25 else None
lerp = lambda a, b, t: a + (b - a) * t
WIND = float(os.environ.get('WIND', 0.36))

if __name__ == '__main__':
    import math as _m
    shots = [strike('U', 0, 0.1), strike('U', 35, 0.1), strike('U', -40, 0.1), strike('L', 0, 0.3), strike('L', -40, 0.35), strike('L', 0, 0.42), strike('F', 90, 0.1), strike('FW', 90, 0.45)]
    W0 = WIND
    ims = [pose(*s, z=4) for s in shots]
    w, h = ims[0].size; out = Image.new('RGB', (w * 4, h * -(-len(ims) // 4)))
    for i, im in enumerate(ims): out.paste(im, (i % 4 * w, i // 4 * h))
    out.save(sys.argv[1] if len(sys.argv) > 1 else 'shots/swordarm.png')
