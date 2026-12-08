# less to draw: nothing off screen, small art as images, the menu window with the background.
# usage: p69_lean.py in.owl out.owl
import re,io,sys,base64
from PIL import Image,ImageDraw
t=open(sys.argv[1]).read(); A={}
CLK='(D.T ?? time)'
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:140]); t=t.replace(a,b)
rgb=lambda s:tuple(int(s[i:i+2],16) for i in (0,2,4))
def b64(im):
    b=io.BytesIO(); im.save(b,'WEBP',lossless=True,quality=100,method=4); return base64.b64encode(b.getvalue()).decode()
def rows(n): return re.findall(r'"([^"]*)"',re.search(r'(?ms)^  let '+n+r' = \[(.*?)^  \]',t)[1])
def sprite(name,r,pal,z=8):
    w,h=max(map(len,r)),len(r); im=Image.new('RGBA',(w,h))
    for y,l in enumerate(r):
        for x,c in enumerate(l):
            if c in pal: im.putpixel((x,y),rgb(pal[c])+(255,))
    A[name]=b64(im.resize((w*z,h*z),0)); return w,h
# the spikes: both ways, 96 by 64
for name,up in (('spikeUp',1),('spikeDown',0)):
    Z=12; im=Image.new('RGBA',(96*Z,64*Z)); d=ImageDraw.Draw(im)
    for k in range(6):
        x,y=(k%3)*32,k//3*32; d.rectangle([(x+1)*Z,(y+1)*Z,(x+32)*Z-1,(y+32)*Z-1],fill=rgb('2a2630')+(255,))
    for k in range(6):
        x,y=(k%3)*32,k//3*32
        for q in range(4):
            hx,hy=x+8+q%2*16,y+8+q//2*16
            if up: d.polygon([((hx-4)*Z,(hy+3)*Z),(hx*Z,(hy-8)*Z),((hx+4)*Z,(hy+3)*Z)],fill=rgb('c8c8d8')+(255,)); d.line([hx*Z,(hy-8)*Z,(hx+1)*Z,(hy+2)*Z],fill=(255,255,255,255),width=Z)
            else: d.ellipse([(hx-2.5)*Z,(hy-2.5)*Z,(hx+2.5)*Z,(hy+2.5)*Z],fill=rgb('0a080c')+(255,))
    A[name]=b64(im.resize((96*4,64*4),Image.LANCZOS))
i=t.index('        for k in range(2) {\n          let spk = spikes[k]'); j=t.index('        // the side chest, and the key',i)
t=t[:i]+'''        for k in spikeOn {
          image(spikesUp[k] ? spikeUp : spikeDown, spikes[k].x, spikes[k].y, 96, 64)
        }
        }
'''+t[j:]
pal={'k':'1a0e08','B':'8a5428','b':'6a3c1c','y':'e8c050','c':'fff0a0','C':'ffd040'}
w,h=sprite('chestShutI',rows('chestShut'),pal); w2,h2=sprite('chestOpenI',rows('chestOpen'),pal); print('chest',w,h,w2,h2)
m=re.search(r'        sprite\(av\.side == true \? chestOpen : chestShut, sideX, sideY, 2, palette: [^\n]*\n',t)
t=t.replace(m[0],'        if chestNear { if av.side == true { image(chestOpenI, sideX, sideY, %d, %d) } else { image(chestShutI, sideX, sideY, %d, %d) } }\n'%(w2*2,h2*2,w*2,h*2))
# the torches out there
fr=re.search(r'(?ms)^  let flames = \[(.*?)^  \]',t)[1]; frames=[re.findall(r'"([^"]*)"',x) for x in re.findall(r'\[(.*?)\]',fr,re.S)]
fp={'O':'ff9a2a','Y':'ffd860','W':'fff8d0','F':'c83c10'}
sz={sprite('flame%d'%k,f,fp) for k,f in enumerate(frames)}; assert len(sz)==1,sz; w,h=sz.pop()
P=', palette: {O: #ff9a2a, Y: #ffd860, W: #fff8d0, F: #c83c10})'
def flame(m):
    l=m[0][:-len(P)]; px=l[l.rindex(', ')+2:]
    if l.endswith('lowBat ? 1.2 : 2'): px='(lowBat ? 1.2 : 2)'; l=l[:-len(', lowBat ? 1.2 : 2')]
    else: l=l[:l.rindex(', ')]
    return l.replace('sprite(flames[','image(flameArt[',1)+', %d * %s, %d * %s)'%(w,px,h,px)
t,n=re.subn(r'sprite\(flames\[[^\n]*?'+re.escape(P),flame,t); print('flames',n)
# the cursor
w,h=sprite('handI',rows('hand'),{'k':'10102a','W':'f8f8ff','G':'a8acc8'})
# the crystal, asleep and awake
m=re.search(r'let shardPal = awake \? \{([^}]*)\} : \{([^}]*)\}',t); cw=None
for n,p in (('crystalOn',m[1]),('crystalOff',m[2])): cw=sprite(n,rows('crystal'),dict(re.findall(r'(\w): #(\w{6})',p)),6)
rep('sprite(crystal, crystalX, crystalY, cpx, palette: shardPal)','image(awake ? crystalOn : crystalOff, crystalX, crystalY, %d * cpx, %d * cpx)'%cw)
# the menu window goes with the background; the cursor and the charging glint, which move, stay
i=t.index('      // ---- the menu window: the omen, his level and his MP ----'); j=t.index('      // ---- the credits, rolling up',i); menu=t[i:j]
nu=re.search(r'      let nudge = (.*)\n',menu); ch=re.search(r'      if charging \{\n.*?\n      \}\n',menu,re.S); hn=re.search(r'      sprite\(hand, [^\n]*\n',menu); mk=re.search(r'      let mpk = [^\n]*\n',menu)
menu=menu.replace(nu[0],'').replace(hn[0],'').replace(ch[0],''); assert menu.count(CLK)==1
menu=menu.replace('lvlFlash && floor('+CLK+' * 8) % 2 == 0','lvBlink')
live='    }\n    clip(0, 0, width, height) {\n      // the menu window is with the background; here, what moves in it\n'+nu[0]+'      image(handI, 14 + nudge, wy + wh * 0.3 - 9, %d, %d)\n'%(w*2,h*2)+mk[0]+ch[0]
t=t[:i]+live+t[j:]
lets=re.search(r'(?ms)^    let ww = W - 8\n.*?^    let quiet = [^\n]*\n',t)[0]
a='    clip(0, 0, width, height) {\n     translate(shakeX, shakeY) {\n      if mode != "adventure" {\n'; rep(a,a.replace('width, height','width, sceneH'))
b='      }\n      }\n     }\n    }\n  }\n\n  Canvas {' if '      }\n      }\n     }\n    }\n  }\n\n  Canvas {' in t else '      }\n      }\n     }\n    }\n  }\n  Canvas {'
rep(b,b.replace('     }\n    }\n  }','     }\n    }\n    let size = 15\n'+lets+menu+'  }'))
g='\n  let camB = floor(camX / 20)'; rep(g,g+'''
  // what's on screen out there: asked here, so it's news only when it changes
  let spikeOn = range(2).filter(k => spikes[k].x + 96 > camX && spikes[k].x < camX + W)
  let chestNear = sideX + 40 > camX && sideX < camX + W
  let flameArt = [flame0, flame1, flame2]
  let lvBlink = lvlFlash && floor(T * 8) % 2 == 0''')
i=t.index('\n  asset '); t=t[:i]+''.join('\n  asset %s = base64"%s"'%x for x in A.items())+t[i:]
open(sys.argv[2],'w').write(t); print({k:len(v) for k,v in A.items()},len(t.encode()),'bytes')
