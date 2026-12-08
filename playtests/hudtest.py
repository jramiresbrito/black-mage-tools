import os,re,subprocess,time
exec(open('video.py').read().split('SCENES = {}')[0])
L=os.path.expanduser('~/.config/omalauncher/home/layout.toml')
def size(w,h):
    # the launcher rewrites this file too: never save unless what was read is whole
    for _ in range(20):
        s=open(L).read()
        if 'version = 1' in s and 'market-madhermit-black-mage.owl' in s and '45-terminal.owl' in s: break
        time.sleep(.5)
    else: raise SystemExit('layout.toml is not whole; left alone')
    s=re.sub(r'\n\n\[\[page\]\]\ntiles = \[\n  \{ widget = "black-mage-dev.owl"[^\n]*\n\]','',s.rstrip())
    s=re.sub(r'  \{ widget = "black-mage-dev.owl"[^\n]*\n','',s)
    open(L+'.new','w').write(s.rstrip()+f'\n\n[[page]]\ntiles = [\n  {{ widget = "black-mage-dev.owl", x = 0, y = 0, w = {w}, h = {h} }},\n]\n')
    os.replace(L+'.new',L); time.sleep(2)
walk=lambda hp,mx,**k: adv('keep',0,0,hp=hp,maxHp=mx,mx0=700,mtx=700,bonus=1.5,gil=1245,**k)
boss=lambda hp,mx,d='tower': adv(d,44,60,hp=hp,maxHp=mx,bonus=1.5,gil=1245)
B={'T':1000.0,'lv':24,'hour':13,'mode':'adventure'}
render('warm',B|{'adv':walk(9,9)})
for w,h in [(6,2),(5,2),(4,2),(4,3),(6,3),(4,6),(6,6)]:
    size(w,h)
    mage_sage(); persist(phoenix=1)
    for n,d in {'walk9':walk(7,9),'walk18':walk(14,18),'walk30':walk(2,30),'boss11':boss(6,11)}.items():
        render(f'hud_{w}x{h}_{n}',B|{'adv':d})
    archer(AR_ALL+['warden'],BOSSES,9000,80,6,{},{'bolt':20},[0,0,0],job='warden',ammo='bolt')
    render(f'hud_{w}x{h}_arch',B|{'adv':boss(9,14)})
    render(f'hud_{w}x{h}_archwalk',B|{'adv':walk(9,14)})
    print(w,h,Image.open(f'shots/hud_{w}x{h}_arch.png').size,flush=True)
