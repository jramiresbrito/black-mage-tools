# The Heart of the Spire (13.0), the relic won at the top of the Spire: a faceted heart of violet crystal, lit from the
# upper left, a white heart of light inside, a soft glow. Laid out as the boss sheets relics are cut from (three frames
# of 114 x 106, a clear pixel round; frame 0 is the relic's), centered at (57, 53).
#   python3 spireart.py  -> /root/src/bm/13/relic_spire.webp and shots/relic.png
from PIL import Image, ImageDraw, ImageFilter
SS = 4
W, H = 342, 106
im = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0))
glow = Image.new('RGBA', im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(glow)
cx, cy = 57 * SS, 53 * SS
g.ellipse([cx - 44 * SS, cy - 44 * SS, cx + 44 * SS, cy + 44 * SS], fill=(200, 150, 255, 90))
glow = glow.filter(ImageFilter.GaussianBlur(14 * SS))
im.alpha_composite(glow)
d = ImageDraw.Draw(im)
def P(x, y): return (cx + x * SS, cy + y * SS)
# the heart: two lobes and a point, cut into facets
TOP, L, R, BOT, LL, RL = P(0, -14), P(-32, -20), P(32, -20), P(0, 36), P(-36, -2), P(36, -2)
LT, RT = P(-18, -34), P(18, -34)
facets = [([LT, TOP, P(-12, 2)], (232, 200, 255)), ([LT, L, LL, P(-12, 2)], (190, 140, 250)), ([LL, P(-12, 2), BOT], (150, 90, 230)),
          ([RT, TOP, P(12, 2)], (200, 160, 250)), ([RT, R, RL, P(12, 2)], (130, 80, 210)), ([RL, P(12, 2), BOT], (90, 40, 170)),
          ([TOP, P(-12, 2), BOT, P(12, 2)], (170, 110, 240))]
for pts, c in facets: d.polygon(pts, fill=c + (255,))
d.line([LT, L, LL, BOT, RL, R, RT, TOP, LT], fill=(255, 240, 255, 255), width=2 * SS)
core = Image.new('RGBA', im.size, (0, 0, 0, 0)); cd = ImageDraw.Draw(core)
cd.ellipse([cx - 9 * SS, cy - 9 * SS, cx + 9 * SS, cy + 9 * SS], fill=(255, 255, 255, 230))
core = core.filter(ImageFilter.GaussianBlur(4 * SS)); im.alpha_composite(core)
d.polygon([P(-24, -28), P(-16, -30), P(-22, -16)], fill=(255, 255, 255, 200))
out = im.resize((W, H), Image.LANCZOS)
out.save('/root/src/bm/13/relic_spire.webp', 'WEBP', quality=88, alpha_quality=90, method=6)
out.crop((0, 0, 114, 106)).resize((342, 318), Image.NEAREST).save('shots/relic.png')
import os; print(os.path.getsize('/root/src/bm/13/relic_spire.webp'), 'bytes')
