# the Paladin's sit-ups (Muscle 20, out there): side view facing right, in the Knight's own parts (knightart) and the
# Paladin's colors (horseart.PAL). Lying back (D), halfway (M), up (U). The upper body is built upright exactly as
# knightart.side() builds it, then turned about the hip, so it's lit by the scene's light at every angle. Knees up, feet
# flat on the floor, arms crossed on the chest, the cape spread on the floor under him. Ground at y=GY.
import math, json, sys
import knightart as ka
import horseart as ha
from PIL import Image
K = ka.K
AW, AH = 124, 90             # art units, 1.2 to a pixel
PW, PH = int(AW / 1.2), int(round(AH / 1.2))
GY = 84
HX, HY = 76, GY - 6          # his hip, on the floor
P0 = (42, 82)                # the hip, in side()'s units
POSE = {'D': -70, 'M': -42, 'U': -12}
def turn(k, th):
    c, s = math.cos(th), math.sin(th)
    def tp(x, y):
        dx, dy = x - P0[0], y - P0[1]
        return (HX + dx * c - dy * s, HY + dx * s + dy * c)
    k.c = [(*tp(x0, y0), r0, *tp(x1, y1), r1, z, m) for (x0, y0, r0, x1, y1, r1, z, m) in k.c]
    k.o = [(kind, [tp(*p) for p in pts], ch, w) for kind, pts, ch, w in k.o]
    return tp
def bent_leg(k, hip, knee, ank, z):
    k.cap(hip[0], hip[1], 5.4, knee[0], knee[1], 4.6, z, 'c')
    k.cap(knee[0], knee[1] + .5, 4.5, ank[0], ank[1], 4, z + 1, 's')
    k.cap(ank[0] - .5, ank[1] + 1.4, 3.6, ank[0] + 5, ank[1] + 2, 3, z + 1.5, 's')
    k.ball(knee[0], knee[1], 3.6, z + 4, 'g' if z > -3 else 's')
def situp(key):
    ka.EMBLEM = 'sun'
    th = math.radians(POSE[key])
    up = K()
    # built upright, as side(): torso, the near arm folded across the chest, pauldrons, plume and helm
    ka.torso(up, 41, 69, 'side')
    up.cap(52, 70, 4.4, 56, 79, 4, 13, 'c'); up.cap(56, 79, 4.2, 47.5, 77, 3.8, 14, 's'); up.ball(47, 76.8, 3.6, 15, 's')
    ka.pauldron(up, 31, 66, -1); ka.pauldron(up, 52, 67, 1, 12)
    ka.plume(up, 40, 24); ka.helm(up, 41, 43, 'side')
    tp = turn(up, th)
    k = K()
    # the cape: from his shoulders down to the floor behind him, two folds
    sh = tp(34, 64)
    k.cap(sh[0], sh[1], 7.5, HX - 44, GY - 3.2, 3.2, -12, 'r'); k.cap(sh[0] + 3, sh[1] + 2, 7, HX - 36, GY - 3, 3, -11, 'r')
    # the legs: knees up, feet flat; the far one a little behind
    bent_leg(k, (HX - 1.5, HY - .5), (HX + 12.5, GY - 23), (HX + 23.5, GY - 5), -6)
    bent_leg(k, (HX + 1, HY), (HX + 15, GY - 22), (HX + 26.5, GY - 4.6), 3)
    k.c += up.c; k.o += up.o
    ka.EMBLEM = 'cross'
    rows = k.render(PW, PH)
    # nothing below the floor: the tabard's hem and the cape end at it, with an outline along it
    fy = int(GY / 1.2)
    out = rows[:fy + 1] + [''.join('o' if c != '.' else '.' for c in rows[fy])]
    return out + ['.' * PW] * (PH - len(out))
def frames(): return {key: situp(key) for key in POSE}
if __name__ == '__main__':
    F = frames(); json.dump(F, open('situp.json', 'w'))
    z = 5; im = Image.new('RGBA', (PW * z * 3, PH * z), (56, 52, 47, 255))
    for n, key in enumerate(POSE):
        im.alpha_composite(ha.pic(F[key], ha.PAL, z), (n * PW * z, 0))
    im.save(sys.argv[1] if len(sys.argv) > 1 else 'shots/situp.png'); print('size', PW, PH)
