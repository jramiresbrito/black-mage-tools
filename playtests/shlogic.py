exec(open('hudtest.py').read().split("walk=lambda")[0])
w=open('widget.owl').read()
w=w.replace('  let D = {}\n','  let D = {T: 1000, hour: 13}\n')
a="      if hasShield {\n        // the Shield's button"
assert w.count(a)==1
w=w.replace(a,'      text("hp${adv.hp} sh${adv.shield} foe${foe.hp} wins${wins} gil${gil} touch${foeTouch} fx${floor(foePX-advPX)}", 12, sceneH*0.5, size: 12, color: #ffffff, align: start)\n'+a)
open(F,'w').write(w); time.sleep(3); size(6,6)
persist(cls='mage',job='red',owned=MAGE_OWNED+['red','shield'],xp=2646,gil=1000,wins=10,phoenix=0)
P=os.path.expanduser('~/.config/omalauncher/widgets/.preview/black-mage-dev.owl.png')
def foe(kind,hp,x): return {'at':900,'kind':kind,'side':1,'x':0,'y':0,'hp':hp,'mhp':hp,'until':9999,'deadAt':-100,'hitAt':-100,'reward':5,'adv':True,'sx':x,'sy':150,'tx':x,'ty':150,'sat':900}
out=[]
for name,kind,hp,sh in [('slime+shield','slime',1,True),('goblin+shield','goblin',3,True),('slime, none','slime',1,False)]:
    send('foe',foe(kind,0,-900)); send('wins',10); send('gil',1000)
    send('adv',adv('keep',0,0,hp=7,maxHp=9,gil=0,mx0=700,mtx=700,my0=130,mty=130,shield=sh,next=99999,bDeadAt=-100,opened=-100,endAt=999999)); time.sleep(1.5)
    send('foe',foe(kind,hp,712)); time.sleep(.4)
    subprocess.run(['owl-check',F],capture_output=True); im=Image.open(P).convert('RGB'); out.append(im.crop((0,200,im.width,800)))
c=Image.new('RGB',(900,3*390))
for i,m in enumerate(out): c.paste(m.resize((900,387)),(0,i*390))
c.save('out/logic.png')
