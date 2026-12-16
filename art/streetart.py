# Lumen's street (13.0): a tile of flagstones, 144 x 96 of the hero's pixels at 2 to one, in rows of 18 x 12 offset by
# half a stone; each stone rounded, its top edge lit and its foot shaded, a little worn; seamless left to right, so the
# game lays it along the street one tile after another.
#   python3 streetart.py  -> /root/src/bm/13/street.webp (and shots/street.png, three tiles side by side)
import random
from PIL import Image, ImageDraw
S = 2; TW, TH = 144, 96
random.seed(13)
im = Image.new('RGB', (TW * S, TH * S), '#3e3854'); d = ImageDraw.Draw(im)
BASE = [(0x5c, 0x56, 0x76), (0x62, 0x5a, 0x7c), (0x58, 0x52, 0x72), (0x5e, 0x5a, 0x78), (0x60, 0x58, 0x74)]
def sh(c, k): return tuple(max(0, min(255, int(v * k))) for v in c)
for r in range(TH // 12):
    for c in range(-1, TW // 18 + 1):
        x0 = (c * 18 + (9 if r % 2 else 0)) * S; y0 = r * 12 * S
        cc = c % (TW // 18); rnd = random.Random(r * 100 + cc)   # a stone cut by the edge is the same stone at the other
        col = BASE[(cc * 7 + r * 3) % 5]; col = sh(col, 0.96 + 0.08 * rnd.random())
        box = [x0 + S, y0 + S, x0 + 17 * S, y0 + 11 * S]
        d.rounded_rectangle(box, radius=3 * S, fill=col)
        d.rounded_rectangle([box[0], box[1], box[2], box[1] + 2 * S], radius=2 * S, fill=sh(col, 1.12))
        d.rounded_rectangle([box[0] + S, box[3] - 2 * S, box[2] - S, box[3]], radius=2 * S, fill=sh(col, 0.88))
        for k in range(3):   # wear: a few darker flecks
            fx, fy = rnd.randint(box[0] + 3 * S, box[2] - 3 * S), rnd.randint(box[1] + 3 * S, box[3] - 3 * S)
            d.ellipse([fx, fy, fx + S, fy + S], fill=sh(col, 0.85))
# seamless: the stones that ran off the right edge come in at the left
im.save('/root/src/bm/13/street.webp', 'WEBP', quality=82, method=6)
show = Image.new('RGB', (TW * S * 3, TH * S)); [show.paste(im, (i * TW * S, 0)) for i in range(3)]; show.save('shots/street.png')
import os; print(os.path.getsize('/root/src/bm/13/street.webp'), 'bytes')
