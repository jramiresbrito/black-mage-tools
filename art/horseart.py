# the Paladin's white warhorse, side view, facing right, in shaded volumes (knightart's renderer); ground at y=GY.
# Frames: S (standing), W0..W3 (a walk, four beats), G0..G3 (a gallop), each plain and barded (B: a blue caparison with
# gold hem, a steel chanfron and crinet), and the rider's near leg in the stirrup (LEG, in the Knight's letters).
# The saddle's seat is SEAT, in this picture's pixels: the game puts the rider's hip there.
import math, json, sys
import knightart as ka
from PIL import Image
K = ka.K
ka.RAMP.update({'w': '1234567', 'm': 'MNOP', 'h': 'QRS'})
ka.GL.update({'w': (.12, .74, .28, 10), 'm': (.1, .72, .35, 12), 'h': (.05, .6, .45, 10)})
AW, AH = 132, 100            # art units (1.2 to a pixel)
PW, PH = int(AW / 1.2), int(round(AH / 1.2))
GY = 97
SEAT = (int(round(58 / 1.2)), int(round(44 / 1.2)))
def leg(k, top, hoof, r0, knee_out, z, fore):
    # upper leg to knee (fore) or hock (hind), cannon to fetlock, hoof: short and stout, as he is
    hx, hy = hoof
    tx, ty = top
    if fore:
        kn = (tx + (hx - tx) * .45 + knee_out, ty + (hy - ty) * .5)
    else:
        kn = (tx + (hx - tx) * .4 - 4.6 + knee_out, ty + (hy - ty) * .48)
    fl = (hx - .6, hy - 5.6)
    k.cap(tx, ty, r0, kn[0], kn[1], 4.4 if fore else 4.2, z, 'w')
    k.cap(kn[0], kn[1], 4, fl[0], fl[1], 3.2, z + .3, 'w')
    k.ball(fl[0], fl[1], 3.5, z + .5, 'w')
    k.cap(fl[0] + .4, fl[1] + 1.8, 3.3, hx + 1.2, hy - 1.6, 3.7, z + .8, 'h')
def gait_feet(gait, ph):
    # hoof x offsets and lifts for the near fore, far fore, near hind, far hind
    if gait == 'S':
        return {'nf': (0, 0), 'ff': (3, 0), 'nh': (0, 0), 'fh': (-3, 0)}
    out = {}
    if gait == 'W':
        phase = {'nh': 0, 'nf': .25, 'fh': .5, 'ff': .75}; amp, lift = 6, 5
    else:
        phase = {'nh': 0, 'fh': .1, 'nf': .5, 'ff': .6}; amp, lift = 10, 8
    for leg_, o in phase.items():
        a = 2 * math.pi * (ph + o)
        out[leg_] = (amp * math.cos(a), max(0, math.sin(a)) * lift)
    return out
def horse(gait='S', ph=0, barded=False):
    k = K(); f = gait_feet(gait, ph)
    b = 0 if gait == 'S' else (-1.2 * abs(math.sin(2 * math.pi * ph * 2)) if gait == 'W' else -2.6 * abs(math.sin(2 * math.pi * ph)))
    # far legs first (behind), then tail, body, neck and head, near legs
    leg(k, (82, 68 + b), (85 + f['ff'][0], GY - f['ff'][1]), 5.4, 1, -10, True)
    leg(k, (38, 66 + b), (35 + f['fh'][0], GY - f['fh'][1]), 7.6, 0, -10, False)
    # the tail, full and long
    k.cap(25, 48 + b, 5, 19, 60 + b, 5.6, -5, 'm'); k.cap(19, 60 + b, 5.6, 17, 76 + b, 4.6, -4, 'm'); k.cap(17, 76 + b, 4.6, 20, 86 + b, 2.6, -3, 'm')
    # hindquarters, barrel, chest: deep and round
    k.ball(38, 54 + b, 16.5, 0, 'w'); k.cap(44, 57 + b, 15.6, 74, 56 + b, 16, 1, 'w'); k.ball(83, 55 + b, 14.6, 2, 'w')
    # neck, thick and arched; the head, big, its muzzle down and forward
    k.cap(86, 50 + b, 11.6, 96, 29 + b, 8.4, 3, 'w'); k.cap(96, 25 + b, 8, 107, 36 + b, 6, 5, 'w')
    k.ball(108.5, 37.5 + b, 6.2, 5.6, 'w')
    k.cap(92, 17 + b, 2.2, 90.5, 10 + b, 1.2, 4, 'w'); k.cap(97, 17 + b, 2.2, 97, 10 + b, 1.2, 6, 'w')
    # the mane on the crest, standing clear of the neck; the forelock
    for i in range(5):
        t = i / 4; x, y = 79 + t * 12, 44 - t * 26 + b
        k.cap(x - 1.6, y + 1.5, 3.6, x + 1.4, y - 2.2, 3.2, 2, 'm')
    k.cap(96, 17 + b, 2.8, 100.5, 22 + b, 2.2, 9, 'm')
    if barded:
        # a blue cloth down his neck, edged in gold; the chanfron on his face
        k.cap(86, 50 + b, 12.6, 95, 31 + b, 9.4, 8, 'r')
        k.line([(79, 42 + b), (85, 30 + b), (90, 22 + b)], 'y', 1.2)
        k.cap(98.5, 22 + b, 5, 107, 33 + b, 3.8, 12, 's'); k.ball(99.5, 24 + b, 1.6, 17, 'g')
    else:
        # a blue saddle blanket, edged in gold
        k.poly([(46, 41 + b), (70, 41 + b), (72, 46 + b), (72, 57 + b), (69, 60 + b), (47, 60 + b), (44, 57 + b), (44, 46 + b)], 't')
        k.poly([(47, 42 + b), (69, 42 + b), (70, 46 + b), (47, 46 + b)], 'u')
        k.line([(44, 57 + b), (47, 60 + b), (69, 60 + b), (72, 57 + b)], 'y', 1.3)
    # the saddle: seat, pommel and cantle
    k.cap(50, 41 + b, 4, 66, 41 + b, 4, 20, 'l'); k.ball(68.5, 38 + b, 3.2, 21, 'l'); k.ball(47.5, 37.5 + b, 3.6, 21, 'l')
    # bridle and reins
    k.line([(95, 19 + b), (99, 28 + b), (107, 35 + b)], 'l', 1.2); k.line([(100, 21 + b), (104, 29 + b)], 'l', 1.1)
    k.line([(107, 37 + b), (96, 42 + b), (82, 42 + b), (70, 40 + b)], 'n', .9)
    # eye, nostril
    k.ell(100.6, 25.4 + b, 1.5, 1.3, 'e'); k.ell(112, 38.6 + b, 1, .9, 'f')
    # near legs, in front
    leg(k, (80, 68 + b), (83 + f['nf'][0], GY - f['nf'][1]), 5.6, 1, 10, True)
    leg(k, (40, 66 + b), (37 + f['nh'][0], GY - f['nh'][1]), 8, 0, 10, False)
    if barded:
        # the caparison: round over his back and rump, then hanging down his side in folds to a gold hem
        k.ball(38, 53 + b, 17.6, 28, 'r'); k.cap(44, 55 + b, 16.6, 76, 54 + b, 17, 29, 'r'); k.ball(84, 54 + b, 15.6, 30, 'r')
        hem = [(21 + i * 5.6, 82 + (1.6 if i % 2 else 0) + b) for i in range(15)]
        side = [(23, 58 + b), (40, 61 + b), (60, 62 + b), (80, 61 + b), (97, 58 + b), (100, 66 + b), (101, 81 + b)] + hem[::-1] + [(19.5, 81 + b), (20, 66 + b)]
        k.poly(side, 't')
        k.poly([(20, 74 + b), (101, 74 + b), (101, 81 + b)] + hem[::-1] + [(19.5, 81 + b)], 's')
        k.poly([(24, 59 + b), (40, 62 + b), (60, 63 + b), (80, 62 + b), (96, 59 + b), (97, 62 + b), (24, 63 + b)], 'u')
        for x in (28, 40, 56, 68, 84, 94):
            k.line([(x, 63 + b), (x - 1, 81 + b)], 'r', 1)
        for x in (34, 62, 78, 89):
            k.line([(x, 64 + b), (x, 79 + b)], 'u', .9)
        k.line([(19.5, 81 + b)] + hem + [(101, 81 + b)], 'y', 1.8)
        k.line([(23, 58 + b), (40, 61 + b), (60, 62 + b), (80, 61 + b), (97, 58 + b)], 'y', 1.3)
        cx, cy = 52, 70 + b
        for a in range(8):
            ca, sa = math.cos(a * math.pi / 4), math.sin(a * math.pi / 4)
            k.line([(cx + ca * 4.6, cy + sa * 4.6), (cx + ca * (7.4 if a % 2 == 0 else 6.2), cy + sa * (7.4 if a % 2 == 0 else 6.2))], 'y', 1.3)
        k.ell(cx, cy, 3.4, 3.4, 'y'); k.ell(cx - .7, cy - .7, 1.6, 1.6, 'z')
        k.cap(50, 41 + b, 4, 66, 41 + b, 4, 40, 'l'); k.ball(68.5, 38 + b, 3.2, 41, 'l'); k.ball(47.5, 37.5 + b, 3.6, 41, 'l')
    return k.render(PW, PH), b
def rider_leg():
    # the near leg astride: thigh forward and down the flank from the hip at SEAT, knee bent, the foot in a stirrup
    k = K(); hx, hy = 58, 44
    k.cap(hx, hy, 5.2, hx + 9, hy + 9, 4.6, 20, 's'); k.ball(hx + 9, hy + 9, 3.6, 24, 'g')
    k.cap(hx + 9, hy + 10, 4.4, hx + 6, hy + 22, 3.8, 21, 's'); k.cap(hx + 5.5, hy + 23.5, 3.6, hx + 11, hy + 24.5, 3, 22, 's')
    k.line([(hx + 3, hy - 1), (hx + 4, hy + 20)], 'n', .9)
    k.line([(hx + 3, hy + 25.6), (hx + 12, hy + 25.6)], 'D', 1.1)
    return k.render(PW, PH)
PAL = dict(ka.PAL, **{'1': '#6c7488', '2': '#8f98ac', '3': '#b2bacb', '4': '#ced5e2', '5': '#e4e9f1', '6': '#f4f6fa', '7': '#ffffff',
                       'M': '#76809a', 'N': '#a2abc2', 'O': '#ccd3e2', 'P': '#eef1f7', 'Q': '#2a2630', 'R': '#4a4452', 'S': '#6e6676',
                       'e': '#141018', 'f': '#5a5060'})
# the Paladin's colors for the tack and barding: blue cloth, gold, silver steel
PAL.update({'A': '#2a3042', 'B': '#4c566c', 'C': '#7a849e', 'D': '#a8b2c8', 'E': '#ccd4e4', 'F': '#e8eef8', 'G': '#ffffff',
            'x': '#8a5c14', 'y': '#eab43a', 'z': '#fff0a4', 'r': '#0e1c50', 's': '#1a3488', 't': '#2850b6', 'u': '#3c72da', 'v': '#68a2f6'})
def frames():
    F = {}
    for bd in (False, True):
        p = 'B' if bd else ''
        F[p + 'S'] = horse('S', 0, bd)[0]
        for i in range(4):
            F[p + 'W%d' % i] = horse('W', i / 4, bd)[0]
            F[p + 'G%d' % i] = horse('G', i / 4, bd)[0]
    F['LEG'] = rider_leg()
    return F
def pic(rows, pal, z=4):
    im = Image.new('RGBA', (PW, PH))
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            if c != '.' and c in pal: im.putpixel((x, y), tuple(int(pal[c][i:i + 2], 16) for i in (1, 3, 5)) + (255,))
    return im.resize((PW * z, PH * z), Image.NEAREST)
if __name__ == '__main__':
    F = frames(); json.dump(F, open('horse.json', 'w'))
    keys = ['S', 'W0', 'W1', 'W2', 'W3', 'G0', 'BS', 'BW1', 'BG1', 'BG2']
    z = 4; im = Image.new('RGBA', (PW * z * 5, PH * z * 2), (56, 52, 47, 255))
    for n, key in enumerate(keys):
        im.alpha_composite(pic(F[key], PAL, z), (n % 5 * PW * z, n // 5 * PH * z))
    im.save('/root/src/bm/12/out/p92/horse-sheet.png'); print('seat', SEAT, 'size', PW, PH)
