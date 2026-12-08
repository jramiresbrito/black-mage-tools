# every hero, in every outfit, as images. A text sprite costs the launcher a call for each run of a color, about 900 for a
# hero; an image is one. Outfits recolor, and images can't be, so each hero is a few layers: the cloth, by outfit, under the rest,
# by class. usage: p70_heroes.py in.owl out.owl
import re,io,sys,base64,json
from PIL import Image
t=open(sys.argv[1]).read(); src=t; SC=3; A={}; CHECK=[]
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:160]); t=t.replace(a,b)
def rows(b): return re.findall(r'"([^"]*)"',b)
def block(name,o='[',c=']'): return re.search(r'(?ms)^  let '+name+' = '+re.escape(o)+r'\n(.*?)^  '+re.escape(c)+r'\n',src)
def art(name): return {k:rows(b) for k,b in re.findall(r'^    (\w+): \[(.*?)\]',block(name,'{','}')[1],re.M|re.S)}
rgb=lambda h:tuple(int(h[i:i+2],16) for i in (0,2,4)); mix=lambda a,b,k:tuple(int(x*(1-k)+y*k+.5) for x,y in zip(a,b)); K=(0,0,0); W=(255,)*3
def pals(line): return dict(re.findall(r'(\w+): #(\w{6})',line))
def b64(im):
    b=io.BytesIO(); im.save(b,'WEBP',lossless=True,quality=100,method=6); return base64.b64encode(b.getvalue()).decode()
class Sheet:
    def __init__(s,w,h,cols,n): s.w,s.h,s.cols,s.n=w,h,cols,n; s.cw,s.ch=w+2,h+2; s.W,s.H=s.cw*cols,s.ch*-(-n//cols)
    # frames: lists of rows; pal: the letters this layer draws; under: letters of the layers on top, which it runs a pixel below, so
    # no seam shows where they meet (the outline keeps its color, as it can be at the very edge); true: draw those too, next to its own
    def bake(s,name,frames,pal,under='',true={}):
        im=Image.new('RGBA',(s.W,s.H)); px=im.load(); O=rgb('0a0812')
        for i,a in enumerate(frames):
            if a is None: continue
            X,Y=i%s.cols*s.cw+1,i//s.cols*s.ch+1; at=lambda x,y:a[y][x] if 0<=y<len(a) and 0<=x<len(a[y]) else '.'
            assert len(a)<=s.h and max(map(len,a))<=s.w,(name,i,len(a),max(map(len,a)))
            for y in range(len(a)):
                for x in range(len(a[y])):
                    c=a[y][x]; col=pal.get(c)
                    if col is None and (c in under or c in true):
                        N=[at(x+u,y+v) for u,v in ((-1,0),(1,0),(0,-1),(0,1),(-1,-1),(1,-1),(-1,1),(1,1))]; mine=[q for q in N if q in pal]
                        if mine: col=true[c] if c in true else O if c=='o' else pal[mine[0]] if '.' not in N else None
                    if col: px[X+x,Y+y]=col+(255,)
        A_im[name]=im.resize((s.W*SC,s.H*SC),0); A[name]=b64(A_im[name]) if name!='_' else ''
A_im={}
def pic(s,x,y,px,imgs,col,row):
    off='0 - %s * %d - 1, 0 - %s * %d - 1, %d, %d'%(col,s.cw,row,s.ch,s.W,s.H); out=[]
    for cond,a in imgs: i='image(%s, %s)'%(a,off); out.append('if %s { %s }'%(cond,i) if cond else i)
    return 'translate(%s, %s) { scale(%s, %s, 0, 0) { clip(0, 0, %d, %d) { %s } } }'%(x,y,px,px,s.w,s.h,' '.join(out))
# ---- the mage, the Archer and the Druid
TU,RO,HD=art('chTunic'),art('chRobe'),art('chHead'); BK=list(RO); assert BK==list(TU)
jl=re.search(r'(?m)^  let jobPal = (.*)$',src)[1]; JOB={n:pals(b) for k,n,b in re.findall(r'(cls|job) == "([\w-]+)" \? \{([^}]*)\}',jl)}; JOB['black']=pals(jl[jl.rindex('{'):])
ROBE={n:pals(b) for n,b in re.findall(r'robe == "([\w-]+)" \? \{([^}]*)\}',re.search(r'(?m)^  let robePal = (.*)$',src)[1])}
XM=pals(re.search(r'(?m)^  let hatPal = (.*)$',src)[1])
def chpal(job,robe='',boots=False,xmas=False):
    p={'g':rgb('b07840'),'s':rgb('2e7a44' if boots else '5a3420')}; 
    for d in (JOB[job],ROBE.get(robe,{}),XM if xmas else {}): p.update({k:rgb(v) for k,v in d.items()})
    hair=rgb(JOB[job].get('s','5a3420')); f,e=p['f'],p['e']; dark=job in ('black','sage')
    q={'o':rgb('0a0812'),'C':mix(p['B'],K,.35),'D':mix(p['B'],p['R'],.5),'E':p['R'],'F':mix(p['R'],p['r'],.6),'G':mix(p['r'],W,.12),'U':mix(p['d'],K,.35),'V':p['d'],'W':p['h'],'X':mix(p['h'],p['H'],.6),'Y':p['H'],'x':mix(p['y'],K,.45),'y':p['y'],'z':mix(p['y'],W,.5),'l':mix(p['s'],K,.5),'m':p['s'],'n':mix(p['s'],W,.25),'L':mix(hair,K,.5),'M':hair,'N':mix(hair,W,.25),'P':mix(p['g'],K,.4),'Q':p['g'],'p':p.get('p',rgb('fafafa')),'q':p.get('q',rgb('e8c050')),'j':f,'e':e}
    q.update({'h':f,'i':f,'k':mix(f,rgb('403860'),.35),'w':mix(e,W,.7),'f':e,'b':f,'J':f} if dark else {'h':mix(f,rgb('502010'),.45),'i':mix(f,rgb('a05030'),.25),'k':mix(f,W,.3),'w':W,'f':mix(e,rgb('8a6a90'),.4),'b':rgb('3a2214'),'J':rgb('ee9c80')})
    s=dict(q); s.update({'e':f,'w':f,'f':mix(f,e,.6) if dark else rgb('5a3828')}); return q,s
CLS={'mage':(['black','white','red','sage'],['crimson','forest','violet','night'],RO),'archer':(['archer','ranger','scout','warden'],['autumn','snow','shadow'],TU),'druid':(['druid','shaman','caller','elder'],['dusk','birch','ember'],RO)}
kind=lambda c,j:'cowl' if c=='archer' else 'red' if j=='red' else 'hood' if c=='druid' or j=='white' else 'hat'
sub=lambda p,l:{k:p[k] for k in l if k in p}
CL='CDEFG'; BO='lmn'; REST='PQUVWXYoxyz'
B=Sheet(59,43,7,14); H=Sheet(62,58,5,5); S=Sheet(62,58,3,12)
for c,(jobs,robes,a) in CLS.items():
    fr=[a[k] for k in BK]; rest=REST+('' if c=='mage' else BO)
    for j in jobs:
        P,Sh=chpal(j); B.bake('hc_'+j,fr,sub(P,CL),under=rest); B.bake('hb_'+j,fr,sub(P,rest))
        k=kind(c,j); F=[HD[k+x] for x in 'FSB']
        for n,(o,sh) in ((j,(P,Sh)),)+(((j+'x',chpal(j,xmas=True)),) if j=='black' else ()):
            # open and shut in one sheet: two palettes, so bake the shut ones apart and paste
            H.bake('hh_'+n,F+[None,None],o); im=A_im['hh_'+n]; H.bake('_',[None]*3+F[:2],sh); im.alpha_composite(A_im['_']); A['hh_'+n]=b64(im)
    for r in robes: B.bake('hc_'+r,fr,sub(chpal(jobs[0],r)[0],CL),under=rest)
fr=[RO[k] for k in BK]
for n,b in (('hBoots0',False),('hBoots1',True)): B.bake(n,fr,sub(chpal('black',boots=b)[0],BO),under=REST+CL)
KINDS=['hat','red','hood','cowl']; SG={k:rgb(v) for k,v in re.findall(r'(\w): #(\w{6})',re.search(r'(?m)^  let chSinged = .*$',src)[0])}
S.bake('hSinged',[HD[k+x] for k in KINDS for x in 'FSB'],SG)
del A['_']
# the quiver: its feathers show the arrow
EL=re.findall(r'(\w+): #(\w{6})',re.search(r'(?m)^  let elCol = .*$',src)[0]); EL=[(k,'d83a3a' if k=='plain' else v) for k,v in EL]; assert EL[0][0]=='plain'
bow=pals(re.search(r'"elven"\) >= 0 \? \{([^}]*)\}',re.search(r'(?m)^  let wpBow = .*$',src)[0])[1]); qv=art('wpArt')['quiver']; Q=Sheet(19,45,len(EL),len(EL)); im=None
for i,(k,v) in enumerate(EL):
    p={x:rgb(y) for x,y in bow.items()}; p.update({x:rgb(y) for x,y in dict(a='2e1a10',b='543420',c='7c5232',d='a87848',r='3a1e14',s='64381f',t='8e5a34').items()}); fl=rgb(v); p.update(m=mix(fl,K,.45),n=fl,p=mix(fl,W,.45))
    Q.bake('_',[None]*i+[qv],p); im=A_im['_'].copy() if im is None else Image.alpha_composite(im,A_im['_'])
del A['_']; A['hQuiver']=b64(im); A_im['hQuiver']=im
# ---- the Knight
KN='F FW FX FN B BW BX S0 S1 S2 S3 L U T H1 H2'.split(); KF=[rows(block('hd'+k)[1]) for k in KN]; arms=[rows(x) for x in re.findall(r'(?m)^    \[(.*)\],?$',block('knArms')[1])]; assert len(arms)==10; fist=rows(re.search(r'(?m)^  let knFist = (.*)$',src)[1])
m=re.search(r'(?ms)^  let hdPal = merge\(\{(.*?)\},\n(.*?)\n(.*?)\)\n',src); base=pals(m[1]); KJ={'knight':{},**{n:pals(b) for n,b in re.findall(r'job == "([\w-]+)" \? \{([^}]*)\}',m[2])}}; KR={n:pals(b) for n,b in re.findall(r'robe == "([\w-]+)" \? \{([^}]*)\}',m[3])}
assert set(KJ)=={'knight','kn-dark','kn-gold'} and set(KR)=={'kn-azure','kn-emerald','kn-violet'},(KJ.keys(),KR.keys())
def kpal(j,r=''): return {k:rgb(v) for k,v in {**base,**KJ[j],**KR.get(r,{})}.items()}
CAPE='rstuv'; KG=Sheet(55,87,8,16); AR=Sheet(max(len(r) for a in arms for r in a),max(map(len,arms)),5,11); print('arms',AR.w,AR.h)
al=set(''.join(''.join(a) for a in arms+[fist])); krest=''.join(k for k in base if k not in CAPE); assert not al&set(CAPE),al
us=lambda n:n.replace('-','_')
for j in KJ:
    p=kpal(j); KG.bake('kb_'+us(j),KF,sub(p,krest)); KG.bake('kc_'+us(j),KF,sub(p,CAPE),under=krest); AR.bake('ka_'+us(j),arms+[fist],p)
for r in KR: KG.bake('kc_'+us(r),KF,sub(kpal('knight',r),CAPE),under=krest)
SKIN='hijkJo'; p=kpal('knight'); shut={'e':p['j'],'w':p['j'],'f':rgb('6a4030')}
KG.bake('kShut',KF[:14],shut,true=sub(p,SKIN))
# ---- checks: the layers, put together, are the very pixels the sprites drew
def flat(s,layers,i):
    out=Image.new('RGBA',(s.w*SC,s.h*SC)); X,Y=(i%s.cols*s.cw+1)*SC,(i//s.cols*s.ch+1)*SC
    for l in layers: out.alpha_composite(A_im[l].crop((X,Y,X+s.w*SC,Y+s.h*SC)))
    return out
def ref(s,a,pal):
    im=Image.new('RGBA',(s.w,s.h)); px=im.load()
    for y,r in enumerate(a):
        for x,c in enumerate(r):
            if c in pal: px[x,y]=pal[c]+(255,)
    return im.resize((s.w*SC,s.h*SC),0)
PALS=json.load(open('pals.json')) if len(sys.argv)>3 else None   # the engine's own palettes
def epal(key): return {k:rgb(v[2:]) for k,v in PALS[key].items()} if PALS else None
n=0
def same(a,b,what):
    global n
    n+=1; assert a.tobytes()==b.tobytes(),what
for c,(jobs,robes,a) in CLS.items():
    for j in jobs:
        for r in ['default']+robes:
            for bt in ((0,1) if c=='mage' else (0,)):
                P,Sh=chpal(j,r,bool(bt),xmas=bool(PALS) and j=='black'); key='%s/%s/%d'%(j,r,bt)
                if PALS: 
                    E,ES=epal(key),epal(key+'/shut')
                    for l in set(''.join(''.join(x) for x in a.values())+''.join(''.join(HD[kind(c,j)+x]) for x in 'FSB'))-{'.'}:
                        assert E[l]==P[l] and ES[l]==Sh[l],(key,l,E[l],P[l],ES[l],Sh[l])
                lay=['hc_'+(j if r=='default' else r)]; lay=(['hBoots%d'%bt] if c=='mage' else [])+lay+['hb_'+j]
                for i,k in enumerate(BK): same(flat(B,lay,i),ref(B,a[k],P),(key,k))
        P,Sh=chpal(j)
        for i,x in enumerate('FSB'): same(flat(H,['hh_'+j],i),ref(H,HD[kind(c,j)+x],P),(j,x))
        for i,x in enumerate('FS'): same(flat(H,['hh_'+j],3+i),ref(H,HD[kind(c,j)+x],Sh),(j,x,'shut'))
for j in KJ:
    for r in ['default']+list(KR):
        P=kpal(j,r); key='%s/%s/0'%(j,r)
        if PALS:
            E,ES=epal(key),epal(key+'/shut')
            for l in P: assert E[l]==P[l],(key,l)
            assert all(ES[l]==shut[l] for l in shut),key
        lay=['kc_'+us(j if r=='default' else r),'kb_'+us(j)]
        for i,k in enumerate(KN): same(flat(KG,lay,i),ref(KG,KF[i],P),(key,k))
        for i,k in enumerate(KN[:14]): same(flat(KG,lay+['kShut'],i),ref(KG,KF[i],{**P,**shut}),(key,k,'shut'))
print(n,'pictures compared, all the same','(palettes from the engine)' if PALS else '')
# ---- into the game
def drop(name,o='[',c=']'):
    m=re.search(r'(?ms)^  let '+name+' = '+re.escape(o)+r'\n(.*?)^  '+re.escape(c)+r'\n',t); rep(m[0],'')
for x in KN: drop('hd'+x)
for x in ('chHead','chRobe','chTunic','wpArt'): drop(x,'{','}')
drop('knArms'); rep(re.search(r'(?m)^  let knFist = .*\n',t)[0],'')
for x in ('chPal','chShut','chSinged','chDark','hairC','wpQuiv','wpFl','chHd','hdShut','chSet'):
    m=re.findall(r'(?m)^  let %s = .*\n'%x,t); assert len(m)==1,(x,len(m)); t=t.replace(m[0],'')
for a in ('  // his hair: L, M and N on the heads\n','  // the feathers in his quiver show the arrow he\'ll shoot\n','  // the mage, the Archer and the Druid in fine pixels: heads by hat and the way they face, bodies by what they do\n'): rep(a,'')
obj=lambda pre,ks:'{'+', '.join(('"%s"'%k if '-' in k else k)+': '+pre+us(k) for k in ks)+'}'
pick=lambda pre,ks,key,d:'get(%s, %s, %s)'%(obj(pre,ks),key,d)
M,Ar,D=(CLS[c] for c in ('mage','archer','druid'))
cloth=lambda c,d:pick('hc_',CLS[c][0]+CLS[c][1],'hWear','hc_'+d)
m=re.search(r'(?m)^  let chKind = .*\n',t)
t=t.replace(m[0],m[0]+'''  // The heroes are images, in layers, as images can't be recolored: the cloth by outfit, the rest by class.
  let hWear = robe == "default" ? job : robe
  let hCloth = isKnight ? %s : isArcher ? %s : isDruid ? %s : %s
  let hBody = isKnight ? %s : %s
  let hHead = xmas && job == "black" ? hh_blackx : %s
  let hArms = %s
  let hQ = max(0, indexOf(%s, shotEl))
  let hKindN = indexOf(%s, chKind)
'''%(pick('kc_',list(KJ)+list(KR),'hWear','kc_knight'),cloth('archer','archer'),cloth('druid','druid'),cloth('mage','black'),
     pick('kb_',KJ,'job','kb_knight'),pick('hb_',M[0]+Ar[0]+D[0],'job','hb_black'),pick('hh_',M[0]+Ar[0]+D[0],'job','hh_black'),pick('ka_',KJ,'job','ka_knight'),
     json.dumps([k for k,_ in EL]),json.dumps(KINDS)))
m=re.search(r'(?m)^  let hdArt = (.*)\n',t); ix=re.sub(r'\bhd([A-Z][A-Z0-9]?)\b',lambda q:str(KN.index(q[1])),m[1])
rep(m[0],'  // which picture of him: %s\n  let hdF = %s\n'%(', '.join(KN[:14]),ix))
m=re.search(r'(?m)^  let chDy = ',t); t=t[:m.start()]+'  let hF = max(0, indexOf(%s, chB))\n  let hHF = chSide ? (shut ? 4 : 1) : chUp ? 2 : shut ? 3 : 0\n'%json.dumps(BK)+t[m.start():]
def mod(i,n): return (str(int(i)%n),str(int(i)//n)) if i.isdigit() else ('(%s %% %d)'%(i,n),'floor(%s / %d)'%(i,n))
def body(x,y,px,i): return pic(B,x,y,px,[('cls == "mage"','hasBoots ? hBoots1 : hBoots0'),('','hCloth'),('','hBody')],*mod(i,7))
def head(x,y,px,i,sing=False):
    s=pic(H,x,y,px,[('','hHead')],i,'0')
    return s+(' if singed { %s }'%pic(S,x,y,px,[('','hSinged')],'(chSide ? 1 : chUp ? 2 : 0)','hKindN') if sing else '')
def kn(x,y,px,i,shut): return pic(KG,x,y,px,[('','hCloth'),('','hBody')]+([(shut if shut!='true' else '','kShut')] if shut else []),*mod(i,8))
# the bed, and fainted
for ind,xx in ((14,1),(16,1)):pass
rep('sprite(hdF, -sprW / 2 - 2 * mpx, -sprH / 2 - 2.667 * mpx, hdPx, palette: hdShut)',kn('-sprW / 2 - 2 * mpx','-sprH / 2 - 2.667 * mpx','hdPx','0','true'),2)
rep('sprite(chSet.F, -sprW / 2 - 2 * mpx, -sprH / 2 + 14.933 * mpx, hdPx, palette: chShut)',body('-sprW / 2 - 2 * mpx','-sprH / 2 + 14.933 * mpx','hdPx','0'),2)
rep('sprite(get(chHead, chKind + "F"), -sprW / 2 - 2 * mpx, -sprH / 2 - 2.667 * mpx, hdPx, palette: chShut)',head('-sprW / 2 - 2 * mpx','-sprH / 2 - 2.667 * mpx','hdPx','3'),2)
# up and about
rep('sprite(get(chSet, chB), 0 - 2 * mpx, 0 + 14.933 * mpx, hdPx, palette: shut ? chShut : chPal)',body('0 - 2 * mpx','14.933 * mpx','hdPx','hF'),2)
rep('sprite(chHd, 0 - 2 * mpx, headY - pop + chDy - 2.667 * mpx, hdPx, palette: shut ? chShut : singed ? chSinged : chPal)',head('0 - 2 * mpx','headY - pop + chDy - 2.667 * mpx','hdPx','hHF',True),2)
quiv=lambda x,y:pic(Q,x,y,'0.33 * mpx',[('','hQuiver')],'hQ','0')
rep('sprite(wpArt.quiver, 0.6 * mpx, bodyY - 6 * mpx, 0.33 * mpx, palette: wpQuiv)',quiv('0.6 * mpx','bodyY - 6 * mpx'),2)
rep('sprite(wpArt.quiver, 8.4 * mpx, bodyY - 4 * mpx, 0.33 * mpx, palette: wpQuiv)',quiv('8.4 * mpx','bodyY - 4 * mpx'),2)
rep('sprite(hdArt, kLean - 2 * mpx, 0 - 2.667 * mpx, hdPx, palette: shut ? hdShut : hdPal)',kn('kLean - 2 * mpx','0 - 2.667 * mpx','hdPx','hdF','shut'),2)
shield=lambda x:pic(KG,x,'hdShY','hdPx',[('','hCloth'),('','hBody')],'(kSh == 2 ? 7 : 6)','1').replace('clip(0, 0, 55, 87)','clip(0, 0, 21, 27)')
rep('sprite(kSh == 2 ? hdH2 : hdH1, kUpW ? 15.2 * mpx : hdShX, hdShY, hdPx, palette: hdPal)',shield('kUpW ? 15.2 * mpx : hdShX'),2)
rep('sprite(kSh == 2 ? hdH2 : hdH1, kLean + hdShX, hdShY, hdPx, palette: hdPal)',shield('kLean + hdShX'),2)
# the bench press
rep('sprite(hdFN, benchX - 12 * mpx - 2 * mpx, bt - 2.667 * mpx, hdPx, palette: kPush5 || blink ? hdShut : hdPal)',kn('benchX - 12 * mpx - 2 * mpx','bt - 2.667 * mpx','hdPx','3','kPush5 || blink'))
rep('sprite(knArms[kFr], bx5 - 14 * mpx, bt - 2.667 * mpx + 30 * hdPx, hdPx, palette: hdPal)',pic(AR,'bx5 - 14 * mpx','bt - 2.667 * mpx + 30 * hdPx','hdPx',[('','hArms')],*mod('kFr',5)))
rep('sprite(knFist, bx5 + sd * 8.533 * mpx - 5.5 * hdPx, by5 + dip * 0.2 * mpx - 3.8 * hdPx, hdPx, palette: hdPal)',pic(AR,'bx5 + sd * 8.533 * mpx - 5.5 * hdPx','by5 + dip * 0.2 * mpx - 3.8 * hdPx','hdPx',[('','hArms')],'0','2').replace('clip(0, 0, %d, %d)'%(AR.w,AR.h),'clip(0, 0, 11, 8)'))
# the portrait in the menu
rep('sprite(hdF, -6, -8, 1.2, palette: blink ? hdShut : hdPal)',kn('-6','-8','1.2','0','blink'))
rep('sprite(live ? chSet.C : chSet.F, 0 - 2 * 3, 0 + 14.933 * 3, 1.2, palette: blink ? chShut : chPal)',body('-6','44.8','1.2','(live ? 10 : 0)').replace('floor((live ? 10 : 0) / 7)','(live ? 1 : 0)').replace('((live ? 10 : 0) % 7)','(live ? 3 : 0)'))
rep('sprite(get(chHead, chKind + "F"), 0 - 2 * 3, 0 - 2.667 * 3, 1.2, palette: blink ? chShut : chPal)',head('-6','-8','1.2','(blink ? 3 : 0)'))
for w in ('chSet','chHead','chPal','chShut','chSinged','hdShut','hdArt','wpArt','knArms','knFist','wpQuiv','chRobe','chTunic'):
    assert not re.search(r'\b%s\b'%w,t),(w,re.search(r'.*\b%s\b.*'%w,t)[0][:200])
i=t.index('\n  asset '); t=t[:i]+''.join('\n  asset %s = base64"%s"'%x for x in A.items())+t[i:]
open(sys.argv[2],'w').write(t); tot=lambda p:sum(len(v) for k,v in A.items() if k.startswith(p)); print({p:tot(p) for p in ('hc_','hb_','hh_','hBo','hSi','hQu','kb_','kc_','ka_','kS')},'assets',tot(''),'file',len(t.encode()),'of 1048576')
