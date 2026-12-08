# the shop's outfits can be changed back there too: what he wore at the start, and his hidden class
t=open('w90.owl').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:150]); t=t.replace(a,b)
rep('{id: "sage", name: str.sageMage}].filter(j => indexOf(owned, j.id) >= 0 && cls == "mage")','{id: "sage", name: str.sageMage}].filter(j => cls == "mage" && (j.id == "black" || indexOf(owned, j.id) >= 0))')
rep('  let inCellar = mode == "room"','''  // the outfits he has that the shop doesn't sell, once there's another to change from
  let wardrobe = (len(jobs) > 1 ? jobs.filter(j => !any(shop, i => i.id == j.id)).map(j => {id: j.id, name: j.name, kind: "job"}) : []) + (len(robes) > 1 ? robes.filter(r => r.id == "default").map(r => {id: r.id, name: r.name, kind: "robe"}) : [])
  let inCellar = mode == "room"''')
rep('          for it in shop.filter(i => i.after == null','''          for w in wardrobe {
            let on = w.kind == "job" ? job == w.id : robe == w.id
            Row {
              gap: 8
              align: center
              Column {
                weight: 1
                gap: 2
                Text { text: w.name; font: pixfont; fontSize: 14; color: #f8f8ff }
                Text { text: on ? str.equipped : str.owned; font: pixfont; fontSize: 11; color: #8ae0ff }
              }
              if !on {
                Button {
                  text: str.equip
                  color: #8ae0ff
                  onTap: { if w.kind == "job" { job = w.id } else { robe = w.id } }
                }
              }
            }
          }
          for it in shop.filter(i => i.after == null''')
rep('robeOwn: "Job\'s own"','robeOwn: "Job\'s own robe"')
open('w90.owl','w').write(t)
