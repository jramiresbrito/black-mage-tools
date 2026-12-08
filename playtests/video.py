#!/usr/bin/env python3
# video.py: render the Archer tour as frames, then encode it with ffmpeg.
#   python3 video.py            render every scene, then encode
#   python3 video.py S3 S4      render only those scenes (keeps the rest), then encode
import json, os, subprocess, sys, textwrap, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BM = os.path.dirname(os.path.abspath(sys.argv[0])) or '.'
OUT = os.path.join(BM, 'video')
F = os.path.expanduser('~/.config/omalauncher/widgets/black-mage-dev.owl')
FPS = 8
VW, VH = 1080, 1920
SC_Y, SC_H = 300, 941           # where the tile goes
ft = lambda n, sz: ImageFont.truetype(n, sz)
F_TITLE = ft('/usr/share/fonts/TTF/JetBrainsMono-ExtraBold.ttf', 60)
F_CH = ft('/usr/share/fonts/TTF/JetBrainsMono-ExtraBold.ttf', 30)
F_CAP = ft('/usr/share/fonts/noto/NotoSans-Regular.ttf', 40)
F_CAPB = ft('/usr/share/fonts/noto/NotoSans-Bold.ttf', 40)
F_BIG = ft('/usr/share/fonts/TTF/JetBrainsMono-ExtraBold.ttf', 92)
F_SMALL = ft('/usr/share/fonts/noto/NotoSans-Regular.ttf', 30)
BG = (16, 20, 34)
GOLD = (255, 224, 112)
INK = (232, 236, 248)
DIM = (150, 160, 190)


def send(k, v):
    subprocess.run(['owl-send', F, 'set', k, json.dumps(v)], check=True, capture_output=True)


def persist(**kv):
    """Persisted states survive the file being rewritten, so set them once per scene."""
    if not os.path.exists(F):
        subprocess.run([os.path.join(BM, 'rs.sh'), '_warm', '{}'], check=True)
    for k, v in kv.items():
        send(k, v)


def lit(v):
    """A Python value as an OWL literal."""
    if isinstance(v, bool):
        return 'true' if v else 'false'
    if isinstance(v, (int, float)):
        return repr(round(v, 4))
    if isinstance(v, str):
        return json.dumps(v, ensure_ascii=False)
    if isinstance(v, list):
        return '[' + ', '.join(lit(x) for x in v) + ']'
    if isinstance(v, dict):
        return '{' + ', '.join(f'{k}: {lit(x)}' for k, x in v.items()) + '}'
    if v is None:
        return 'null'
    raise TypeError(v)


def render(name, D, after=None):
    args = [os.path.join(BM, 'rs.sh'), name, lit(D)]
    for k, v in (after or {}).items():
        args += [k, json.dumps(v)]
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f'{name}: {r.stdout}{r.stderr}')
    return os.path.join(BM, 'shots', name + '.png'), os.path.join(BM, 'shots', name + '.screen.png')


def tile_img(path):
    # the tile without the bottom box, which shows the phone's own calendar
    im = Image.open(path).convert('RGB')
    im = im.crop((0, 0, im.width, int(im.height * 0.838)))
    return im.resize((VW, int(VW * im.height / im.width)), Image.LANCZOS)


def screen_img(path, top, h=1480):
    im = Image.open(path).convert('RGB')
    im = im.crop((0, top, im.width, min(im.height, top + h)))
    return im.resize((VW, int(VW * im.height / im.width)), Image.LANCZOS)


def frame(scene_img, chapter, title, caption, badge=None):
    fr = Image.new('RGB', (VW, VH), BG)
    d = ImageDraw.Draw(fr)
    d.rectangle((0, 0, VW, 8), fill=GOLD)
    d.text((56, 70), chapter.upper(), font=F_CH, fill=DIM)
    d.text((56, 120), title, font=F_TITLE, fill=GOLD)
    if scene_img is not None:
        h = min(scene_img.height, VH - SC_Y - 480)
        sc = scene_img.crop((0, 0, VW, h))
        fr.paste(sc, (0, SC_Y))
        d.rectangle((0, SC_Y - 4, VW, SC_Y - 1), fill=(60, 70, 110))
        d.rectangle((0, SC_Y + h, VW, SC_Y + h + 3), fill=(60, 70, 110))
        cy = SC_Y + h + 50
    else:
        cy = SC_Y + 40
    for para in caption.split('\n'):
        bold = para.startswith('*')
        para = para.lstrip('*')
        for ln in textwrap.wrap(para, 44) or ['']:
            d.text((56, cy), ln, font=F_CAPB if bold else F_CAP, fill=GOLD if bold else INK)
            cy += 54
        cy += 14
    if badge:
        tw = d.textlength(badge, font=F_SMALL)
        d.rounded_rectangle((VW - 56 - tw - 36, 60, VW - 56, 112), radius=24, outline=GOLD, width=3)
        d.text((VW - 56 - tw - 18, 66), badge, font=F_SMALL, fill=GOLD)
    d.text((56, VH - 70), 'Black Mage 7.0  ·  The Archer  ·  OWL widget for omalauncher', font=F_SMALL, fill=(90, 100, 140))
    return fr


def card(lines, sub=None):
    fr = Image.new('RGB', (VW, VH), BG)
    d = ImageDraw.Draw(fr)
    y = 700
    for ln in lines:
        w = d.textlength(ln, font=F_BIG)
        d.text(((VW - w) / 2, y), ln, font=F_BIG, fill=GOLD)
        y += 120
    if sub:
        y += 30
        for s in sub:
            for ln in textwrap.wrap(s, 40):
                w = d.textlength(ln, font=F_CAP)
                d.text(((VW - w) / 2, y), ln, font=F_CAP, fill=INK)
                y += 56
            y += 10
    return fr


class Scene:
    def __init__(self, sid):
        self.sid = sid
        self.dir = os.path.join(OUT, sid)
        shutil.rmtree(self.dir, ignore_errors=True)
        os.makedirs(self.dir)
        self.n = 0

    def put(self, img, hold=1):
        for _ in range(hold):
            img.save(os.path.join(self.dir, f'{self.n:05d}.png'))
            self.n += 1

    def anim(self, chapter, title, caption, D, t0, secs, dt=0.125, after=None, badge=None, screen=None, hold_last=0, dfn=None):
        """Render the tile (or the screen at a scroll offset) from T = t0 for secs of game time."""
        steps = max(1, round(secs / dt))
        last = None
        for i in range(steps):
            T = t0 + i * dt
            d = dict(D)
            d['T'] = T
            if dfn:
                d.update(dfn(T, i))
            tp, sp = render(f'v_{self.sid}', d, after(T, i) if callable(after) else after)
            if screen is not None:
                top = screen(i, steps) if callable(screen) else screen
                img = screen_img(sp, top)
            else:
                img = tile_img(tp)
            last = frame(img, chapter, title, caption, badge)
            self.put(last)
        if hold_last:
            self.put(last, hold_last)


# ---- the saves the scenes play from ------------------------------------------------------
MAGE_OWNED = ['black', 'default', 'staff', 'cape', 'boots', 'firaga', 'ward', 'tome', 'moogle', 'sage']
MAGE_TRO = ['ruins', 'caves', 'keep', 'shrine', 'gold', 'tower', 'rift', 'throne', 'sage']
AR_ALL = ['archer', 'autumn', 'snow', 'shadow', 'ranger', 'scout', 'falcon', 'yew', 'quiver', 'bracer', 'aim', 'volley', 'hawkeye', 'elven', 'snare']
BOSSES = ['ruins', 'caves', 'keep', 'shrine', 'tower', 'rift', 'throne']
NOW = int(__import__('time').time())


def mage_sage(tro=MAGE_TRO):
    persist(cls='mage', job='sage', robe='default', owned=MAGE_OWNED, trophies=tro, xp=6400, mp=90, gil=2400, herbs=4, ethers=2)


def archer(owned, atro, xp, arrows, wood, stones, earr, grove_age, job='archer', robe='default', ammo='plain', adaily=0):
    persist(cls='archer', job=job, robe=robe, owned=owned, atro=atro, xp=xp, mp=200, arrows=arrows, wood=wood,
            stones=stones, earr=earr, ammo=ammo, grove=[NOW - a for a in grove_age], gil=1800,
            stats={'adaily': adaily, 'fletch': 120, 'wood': 20, 'weak': 14})
    send('rebirthAt', -100)
    send('castAt', -100)


def adv(dg, bhp, bmax, bat=990, **extra):
    a = {'on': True, 'leaveAt': 980, 'at': 990, 'endAt': 99999, 'hp': 6, 'maxHp': 7, 'gil': 140, 'kills': 3, 'fainted': False,
         'hurtAt': -100, 'dg': dg, 'bMax': bmax, 'bHp': bhp, 'bAt': bat, 'bNext': 99999, 'mx0': 1800, 'mtx': 1800, 'my0': 150,
         'mty': 150, 'mat': 990, 'sAt': -100, 'sRes': True, 'sTX': 0, 'sTY': 0, 'sx': 0, 'sy': 0, 'key': True, 'side': True}
    a.update(extra)
    return a


SCENES = {}


def scene(fn):
    SCENES[fn.__name__] = fn
    return fn


@scene
def S00():
    s = Scene('S00')
    s.put(card(['BLACK MAGE', '7.0', 'THE ARCHER'], ['A tour of everything new, for review.', 'The mage beats one last boss, and is reborn.']), FPS * 4)


@scene
def S01():
    s = Scene('S01')
    mage_sage()
    s.anim('Where 6.0 left off', 'The Astral Sage', 'The mage cleared every dungeon, bought out the shop and became the Astral Sage. 7.0 starts here.',
           {'hour': 22}, 1000, 3, badge='6.0 recap')


@scene
def S02():
    s = Scene('S02')
    mage_sage()
    s.anim('New mage final boss', 'The Eclipse', '*Past the Crystal Throne, for a Sage of LV 20.\nIt shuts its eye 2.5 s out of every 7: spells bounce off. Strike while it is open.',
           {'lv': 21, 'mode': 'adventure', 'adv': adv('eclipse', 70, 90, bat=993), 'bshot': {'every': 1.0, 'el': ''}}, 1000, 7, dt=0.2)


@scene
def S03():
    s = Scene('S03')
    mage_sage(MAGE_TRO + ['eclipse'])
    s.anim('The last mage trophy', 'Eclipse broken', 'Beating it gives the tenth and last mage trophy, and a choice on the Status page: be reborn as an Archer. Level and wardrobe of the mage are kept.',
           {'hour': 13}, 1000, 1, dt=1, after={'tab': 'status'}, screen=lambda i, n: 860, hold_last=FPS * 4)


@scene
def S04():
    s = Scene('S04')
    archer(['archer'], [], 0, 30, 3, {}, {}, [3000, 1500, 0])
    s.anim('Rebirth', 'Reborn: the Archer', 'A flash of light and falling leaves. He wakes up at level 1, in a home of his own.',
           {'hour': 13}, 1000, 5.5, dt=0.125, after={'rebirthAt': 1000})


@scene
def S05():
    s = Scene('S05')
    archer(['archer', 'falcon'], [], 300, 30, 3, {'fire': 2, 'ice': 1, 'holy': 1}, {}, [3000, 1500, 0])
    s.anim('A new home, from scratch', 'The Grove', 'Grass and a forest instead of the cave. A great trunk with his bows, a fletching bench, a campfire in a hollow tree, a hammock, the element shrine, and three trees.',
           {'hour': 13}, 1000, 4, dt=0.125)


@scene
def S06():
    s = Scene('S06')
    archer(['archer', 'falcon'], [], 300, 30, 3, {}, {}, [3000, 1500, 0])
    s.anim('Companions', 'A falcon and a fox', 'The moogle is now a falcon that flies with him, and the cat is a fox: orange, with a white tip on its tail.',
           {'hour': 17, 'cat': 'yarn'}, 1010, 4, dt=0.125)


@scene
def S07():
    s = Scene('S07')
    # the trees grow over 45 minutes: show three ages, then the harvest
    for i, age in enumerate([0, 900, 1800, 2700]):
        archer(['archer', 'falcon'], [], 300, 22, 1 + i, {}, {}, [age, age, age])
        s.anim('Arrows grow on trees', 'Grow, cut, fletch',
               'Arrows are what hold the Archer back, as MP held the mage. Trees grow in 45 minutes (faster in the rain). Tap a grown tree for 2 wood; tap the bench: 1 wood makes 5 arrows.',
               {'hour': 13}, 1000 + i, 1, dt=0.25)
    archer(['archer', 'falcon'], [], 300, 27, 3, {}, {}, [0, 2700, 2700])
    s.anim('Arrows grow on trees', 'Grow, cut, fletch',
           'Arrows are what hold the Archer back, as MP held the mage. Trees grow in 45 minutes (faster in the rain). Tap a grown tree for 2 wood; tap the bench: 1 wood makes 5 arrows.',
           {'hour': 13, 'say': {'at': 1004, 'text': 'fletched 5 arrows', 'color': '#e8c060'}}, 1004, 2, dt=0.25)


@scene
def S08():
    s = Scene('S08')
    archer(['archer', 'falcon'], [], 900, 30, 4, {'fire': 2, 'ice': 1, 'bolt': 3, 'holy': 1}, {'fire': 5}, [2700, 2700, 900])
    s.anim('Elements', 'The element shrine', 'Element stones drop from bosses and the cellar chest. Tap a stone on the shrine: 1 stone + 1 wood = 5 fire, ice, thunder or holy arrows.',
           {'hour': 13, 'say': {'at': 1000, 'text': 'thunder arrows fletched', 'color': '#ffe040'}}, 1000, 3, dt=0.125)


@scene
def S09():
    s = Scene('S09')
    archer(['archer', 'falcon', 'yew', 'quiver', 'aim', 'volley', 'snare'], ['ruins', 'caves', 'keep', 'shrine'], 2500, 60, 4,
           {'fire': 1, 'bolt': 2}, {'fire': 10, 'bolt': 15, 'holy': 5}, [0, 0, 0], ammo='bolt')
    s.anim('Bosses have weaknesses', 'Weak spot!', '*Every boss is weak to one element and resists another.\nThe Iron Golem is weak to thunder: thunder arrows do 2.5x damage. The label next to its name says so. Tap the quiver to switch arrows.',
           {'lv': 16, 'mode': 'adventure', 'adv': adv('tower', 44, 60), 'bshot': {'every': 0.6, 'el': 'bolt'}, 'say': {'at': 1000.4, 'text': 'Weak spot!', 'color': '#ffe040'}}, 1000, 3.6, dt=0.15)


@scene
def S10():
    s = Scene('S10')
    archer(['archer', 'falcon', 'yew', 'quiver', 'aim', 'volley', 'snare'], ['ruins', 'caves', 'keep', 'shrine'], 2500, 60, 4,
           {'fire': 1, 'bolt': 2}, {'fire': 10, 'bolt': 15, 'holy': 5}, [0, 0, 0], ammo='fire')
    s.anim('Bosses have weaknesses', 'Resisted…', 'Shoot the wrong element and it is resisted: half damage. Plain arrows always do normal damage.',
           {'lv': 16, 'mode': 'adventure', 'adv': adv('tower', 44, 60), 'bshot': {'every': 0.6, 'el': 'fire'},
            'say': {'at': 1000.2, 'text': 'Resisted…', 'color': '#c4ccf4'}}, 1000, 2.4, dt=0.15)


@scene
def S11():
    s = Scene('S11')
    archer(['archer', 'falcon', 'yew', 'quiver', 'aim', 'volley', 'snare'], ['ruins', 'caves', 'keep', 'shrine'], 2500, 60, 4,
           {'fire': 1}, {'fire': 10, 'ice': 12, 'holy': 5}, [0, 0, 0], ammo='ice')
    cap = 'MP is for skills, under the hearts: Aim (8 MP, the next shot does triple damage), Volley (14 MP, three arrows at everything), Snare (12 MP, vines hold the boss 5 s).'
    s.anim('Skills cost MP', 'Volley', cap, {'lv': 16, 'mode': 'adventure', 'adv': adv('caves', 40, 60, vAt=1000.2, vEl='ice'),
                                              'say': {'at': 1000.2, 'text': 'Volley!', 'color': '#8ae0ff'}}, 1000, 1.4, dt=0.1)
    s.anim('Skills cost MP', 'Snare', cap, {'lv': 16, 'mode': 'adventure', 'adv': adv('caves', 30, 60, snUntil=1006),
                                             'say': {'at': 1001, 'text': 'Snared!', 'color': '#7ae08a'}}, 1001, 2, dt=0.125)


@scene
def S12():
    s = Scene('S12')
    archer(AR_ALL, BOSSES + ['gold'], 9000, 80, 6, {'fire': 3, 'ice': 2, 'bolt': 2, 'holy': 2}, {'fire': 20, 'ice': 20, 'bolt': 20, 'holy': 20},
           [2700, 2700, 2700], robe='autumn')
    persist(trophies=MAGE_TRO + ['eclipse'])
    s.anim('The full kit', 'Shop, cloaks, gear', 'The shop sells to the Archer now: autumn, snow and shadow cloaks, ranger and scout looks, the falcon, element stones, a yew bow, a bigger quiver, a bracer, and the skills.',
           {'hour': 13}, 1000, 1, dt=1, after={'tab': 'shop'}, screen=lambda i, n: 640, hold_last=FPS * 3)
    s.anim('The full kit', 'Shop, cloaks, gear', 'The shop sells to the Archer now: autumn, snow and shadow cloaks, ranger and scout looks, the falcon, element stones, a yew bow, a bigger quiver, a bracer, and the skills.',
           {'hour': 13, 'shopFrom': 10}, 1000, 1, dt=1, after={'tab': 'shop'}, screen=lambda i, n: 640, hold_last=FPS * 3)


@scene
def S13():
    s = Scene('S13')
    for r in ['default', 'autumn', 'snow', 'shadow']:
        job = 'archer'
        archer(AR_ALL, BOSSES, 9000, 80, 6, {}, {}, [2700, 2700, 2700], robe=r)
        s.anim('The full kit', 'Cloaks', f'Four cloaks: green, autumn, snow and shadow, plus the ranger and scout looks. This one: {r if r != "default" else "green"}.',
               {'hour': 13}, 1000, 1, dt=0.25)
    for j in ['ranger', 'scout']:
        archer(AR_ALL, BOSSES, 9000, 80, 6, {}, {}, [2700, 2700, 2700], job=j)
        s.anim('The full kit', 'Ranger and Scout', 'The ranger wears a feather, the scout a headband.', {'hour': 13}, 1000, 1, dt=0.25)


@scene
def S14():
    s = Scene('S14')
    archer(AR_ALL, BOSSES + ['gold'], 9000, 80, 6, {'fire': 3}, {}, [2700, 2700, 2700])
    s.anim('Dungeons', 'The map', 'The map lists each dungeon with what its boss is weak to, so you fletch the right arrows before you go.',
           {'hour': 13}, 1000, 1, dt=1, after={'tab': 'quest'}, screen=lambda i, n: 1880, hold_last=FPS * 4)


@scene
def S15():
    s = Scene('S15')
    archer(AR_ALL, BOSSES + ['gold'], 9000, 80, 6, {'fire': 3}, {}, [2700, 2700, 2700], adaily=10)
    s.anim('Hidden job', 'The World Tree', '*Every boss beaten, the shop bought out, ten dailies done:\nthe World Tree grows in the grove. Tap it to become its Warden.',
           {'hour': 13}, 1000, 3, dt=0.125)


@scene
def S16():
    s = Scene('S16')
    archer(AR_ALL + ['warden'], BOSSES + ['gold', 'warden'], 9000, 80, 6, {'fire': 3, 'holy': 2}, {'holy': 20}, [2700, 2700, 2700], job='warden', adaily=10)
    s.anim('Hidden job', 'The Warden', 'A golden-green look with a leaf crown. Warden arrows are 25% free, his quiver refills slowly at home, and he gets one Verdant Rain each trip.',
           {'hour': 13}, 1000, 3, dt=0.125)


@scene
def S17():
    s = Scene('S17')
    archer(AR_ALL + ['warden'], BOSSES + ['gold', 'warden'], 9000, 200, 6, {}, {'fire': 20, 'holy': 20, 'bolt': 20}, [2700, 2700, 2700], job='warden', ammo='fire', adaily=10)
    s.anim('Archer final boss', 'The Hollow King', '*Only for the Warden.\nIt resists every element except one, and the one changes as it weakens: fire, then holy, then thunder.',
           {'lv': 24, 'mode': 'adventure', 'adv': adv('blight', 90, 96), 'bshot': {'every': 0.7, 'el': 'fire'}}, 1000, 2.1, dt=0.15)
    s.anim('Archer final boss', 'The Hollow King', '*Only for the Warden.\nIt resists every element except one, and the one changes as it weakens: fire, then holy, then thunder.',
           {'lv': 24, 'mode': 'adventure', 'adv': adv('blight', 55, 96), 'bshot': {'every': 0.7, 'el': 'holy'}}, 1002, 2.1, dt=0.15)
    s.anim('Archer final boss', 'Verdant Rain', 'The Warden\'s Rain: five arrows\' worth on everything, never resisted. Once a trip.',
           {'lv': 24, 'mode': 'adventure', 'adv': adv('blight', 22, 96, rain=True, rAt=1004.2), 'say': {'at': 1004.2, 'text': 'Verdant Rain!', 'color': '#b8ffcf'}},
           1004, 2, dt=0.1)


@scene
def S18():
    s = Scene('S18')
    archer(AR_ALL + ['warden'], BOSSES + ['gold', 'warden', 'blight'], 9000, 80, 6, {}, {}, [2700, 2700, 2700], job='warden', adaily=10)
    persist(stats={'adaily': 10, 'blight': 1, 'fletch': 400, 'wood': 60, 'weak': 80})
    s.anim('After the Hollow King', 'A path beyond', 'The tenth archer trophy, and on the Status page a teaser for the class after the Archer. Not built yet: that is for another day.',
           {'hour': 13}, 1000, 1, dt=1, after={'tab': 'status'}, screen=lambda i, n: 860, hold_last=FPS * 4)


@scene
def S19():
    s = Scene('S19')
    s.put(card(['WHAT CHANGED'], [
        'Eclipse: the mage\'s last boss and tenth trophy.',
        'Rebirth into a new Archer class; mage progress kept.',
        'The Grove: a home drawn from scratch, with a falcon and a fox.',
        'Trees, wood and arrows instead of MP; MP skills.',
        'Element stones and arrows; every boss weak to one element.',
        'Archer shop, cloaks, looks, gear, ten trophies, deeds.',
        'Warden hidden job, the Hollow King, a teaser of what is next.',
        'Mage saves are untouched: everything new is gated by class.']), FPS * 7)


def encode():
    order = sorted(d for d in os.listdir(OUT) if d.startswith('S') and os.path.isdir(os.path.join(OUT, d)))
    lst = os.path.join(OUT, 'all')
    shutil.rmtree(lst, ignore_errors=True)
    os.makedirs(lst)
    n = 0
    for sid in order:
        for f in sorted(os.listdir(os.path.join(OUT, sid))):
            os.symlink(os.path.join(OUT, sid, f), os.path.join(lst, f'{n:06d}.png'))
            n += 1
    dst = os.path.join(OUT, 'black-mage-7.0-archer.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(lst, '%06d.png'),
                    '-vf', 'fps=24,format=yuv420p', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-movflags', '+faststart', dst], check=True)
    print(dst, f'{n / FPS:.1f}s')


if __name__ == '__main__':
    want = sys.argv[1:] or list(SCENES)
    for sid in want:
        print('scene', sid, flush=True)
        SCENES[sid]()
    encode()
