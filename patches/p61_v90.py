# 9.0: its number, what the store says, what's new
t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:150]); t=t.replace(a,b)
rep('version: "8.3"; license','version: "9.0"; license')
rep("a mage, archer or druid fights monsters","a mage, archer, druid or knight fights monsters")
rep('Weather from wttr.in, mail from notifications, events from your calendar.','Weather from wttr.in, mail from notifications, calendar events.')
N=["The Knight, a fourth class and the last: the first to fight up close. His Stamina comes back at the weight bench, his shield takes monsters' blows, and his gear wears: mend it at home, or out there with a Whetstone.",
"To be him: beat the Nameless Beast, then reach level 25 as the Druid.",
"Everyone is drawn anew in fine pixels: the four classes, their outfits and weapons, companions, pets, spirit beasts, monsters and all ten bosses. New attacks and spell effects, too.",
"The mage learns seven more elements from tomes in the shop: Blizzard, Thunder, Water, Aero, Stone, Dark and Holy. Each boss is weak to one. Fire is as it was.",
"Every companion has a skill to buy. All skills sit along the bottom left now, and can be practised on the cellar's dummy.",
"Find all twelve signs of the zodiac and the sky has something to show you.",
"Zombies in the dungeons, green Draughts in three sizes for the Druid, and in the shop, every outfit he owns."]
for k,s in zip('abcdefg',N): assert '"' not in s
rep('      n83b: "',''.join('      n90%s: "%s"\n'%(k,s) for k,s in zip('abcdefg',N))+'      n83b: "')
rep('    {v: "8.3", date:','    {v: "9.0", date: str.d7dec, items: [%s]},\n    {v: "8.3", date:'%', '.join('str.n90'+k for k in'abcdefg'))
rep("The Druid keeps a purse of his own, and changing to or from him starts the day's quests over.","The Druid and the Knight each keep a purse of their own, and changing to or from either starts the day's quests over.")
open('w90.owl','w').write(t)
