exec(open('hudtest.py').read().split("walk=lambda")[0])
w=open('widget.owl').read()
# run the real button's handler from a state, as taps can't be sent
b=w[w.index("                    if !outThere {\n                      // he puts this life"):]
b=b[:b.index("\n                    }\n")]+"\n                    }"
b=b.replace("                      close()\n","")
w=w.replace("  state transAt = -100\n","  state transAt = -100\n  state go2 = \"\"\n")
w=w.replace("  on cls {","  on go2 {\n if go2 != \"\" {\n let c = classList.find(q => q.id == go2)\n"+b+"\n }\n }\n  on cls {")
w=w.replace('  let D = {}\n','  let D = {T: 1000, hour: 13}\n')
a="      // ---- the menu window: the omen, his level and his MP ----"
assert w.count(a)==1
w=w.replace(a,'''      rect(0, 60, width, 100, fill: alpha(#000000, 0.85))
      text("cls=${cls} job=${job} robe=${robe} LV${level} xp=${xp} mp=${floor(mp)}/${maxMp}", 4, 72, size: 11, color: #ffffff, align: start)
      text("lives=${lives}", 4, 90, size: 9, color: #ffffff, align: start)
      text("out=${outThere} lvl=${lvlUpAt} rebirthReady=${rebirthReady} atro=${len(atro)} tro=${len(trophies)}", 4, 106, size: 10, color: #ffffff, align: start)
      text("bHp=${adv.bHp} paid=${adv.bPaid} rew=${adv.bReward} gil=${gil} wins=${wins} boss=${get(stats,"boss",0)} chaos=${get(stats,"chaos",0)}", 4, 122, size: 10, color: #ffffff, align: start)
      text("stones=${stones} trees=${treeG}", 4, 140, size: 9, color: #ffffff, align: start)
'''+a)
open(F,'w').write(w); time.sleep(3); size(6,6)
r=subprocess.run(['owl-check',F],capture_output=True,text=True).stdout; print(r[:400])
P=os.path.expanduser('~/.config/omalauncher/widgets/.preview/black-mage-dev.owl.png')
IDLE=dict(on=False,leaveAt=-100,at=-100,endAt=-100,hp=3,maxHp=3,gil=0,kills=0,fainted=False,hurtAt=-100,bHp=0,bMax=0,opened=-100,next=0)
out=[]
def snap(t):
    time.sleep(1); subprocess.run(['owl-check',F],capture_output=True); im=Image.open(P).convert('RGB'); out.append((t,im.crop((0,235,im.width,640))))
N=int(time.time())
send('adv',IDLE)
persist(cls='mage',job='sage',robe='night',owned=MAGE_OWNED+AR_ALL+['night','shield'],trophies=MAGE_TRO+['eclipse'],atro=['ruins'],xp=6400,mp=90,gil=1000,wins=10,
  lives={'archer':{'xp':2000,'job':'ranger','robe':'autumn'}},stats={},stones={},grove=[N-3000,N-1500,N],arrows=30,earr={},ammo='plain',wood=3)
snap('1 mage, both unlocked'); send('go2','archer'); snap('2 -> archer'); send('go2','mage'); snap('3 -> mage again')
send('adv',adv('throne',5,60,mx0=1800,mtx=1800,opened=-100,next=99999,bDeadAt=-100,bHitAt=-100,endAt=999999,bNext=99999,bReward=0)); snap('4 mage on a trip')
send('go2','archer'); snap('5 switch tried mid-trip: must stay mage')
send('adv',adv('throne',0,60,mx0=1800,mtx=1800,opened=-100,next=99999,bDeadAt=1000.6,bHitAt=-100,endAt=999999,bNext=99999,bReward=0)); snap('6 mage kills Chaos: paid once')
send('adv',IDLE); send('go2',''); time.sleep(.5); send('go2','archer'); time.sleep(1)
send('adv',adv('tower',0,60,mx0=1800,mtx=1800,opened=-100,next=99999,bDeadAt=1000.6,bHitAt=-100,endAt=999999,bNext=99999,bReward=0)); snap('7 archer kills Golem: atro+1, stone')
h=250; c=Image.new('RGB',(1300,len(out)*(h+30)),(40,40,40)); d=ImageDraw.Draw(c)
for i,(t,m) in enumerate(out):
    d.text((6,i*(h+30)+3),t,fill=(255,224,112),font=F_SMALL if False else ft('/usr/share/fonts/noto/NotoSans-Bold.ttf',20)); c.paste(m.resize((int(m.width*h/m.height),h)),(0,i*(h+30)+30))
c.crop((0,0,870,c.height)).save('out/tr.png')
