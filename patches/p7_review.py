import sys
p = sys.argv[1]
s = open(p).read()

def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        raise SystemExit(f"anchor count {c} != {n}: {old[:90]!r}")
    s = s.replace(old, new)

# 1. the three dailies come from the whole pool, shuffled by the date, so the
#    calendar coming and going swaps only its own quest; claims are kept by the
#    quest's key, not its place in the list
rep('''  let dqOpen = dqPool.filter(q => q.k != "event" || calOn)
  let dailies = range(len(dqOpen)).sortBy(i => hash(dayN, i + 300)).take(3).map(i => merge(dqOpen[i], {g: floor(dqOpen[i].g * (1 + level * 0.1))}))''',
    '''  let dailies = range(len(dqPool)).sortBy(i => hash(dayN, i + 300)).filter(i => dqPool[i].k != "event" || calOn).take(3).map(i => merge(dqPool[i], {g: floor(dqPool[i].g * (1 + level * 0.1))}))''')
rep('''  let dqReady = count(range(len(dailies)), i => dqHave[i] >= dailies[i].n && indexOf(dqClaimed, i) < 0)''',
    '''  let dqReady = count(range(len(dailies)), i => dqHave[i] >= dailies[i].n && indexOf(dqClaimed, dailies[i].k) < 0)''')
rep('''            let got = indexOf(dqClaimed, i) >= 0''', '''            let got = indexOf(dqClaimed, q.k) >= 0''')
rep('''                    if done && daily.d == dayKey && indexOf(daily.c, i) < 0 {''', '''                    if done && daily.d == dayKey && indexOf(daily.c, q.k) < 0 {''')
rep('''                      daily = merge(daily, {c: daily.c + [i]})''', '''                      daily = merge(daily, {c: daily.c + [q.k]})''')

# 2. a wish once a minute by the clock, which a reload doesn't reset
rep('''  state wishAt = -1
''', '''  state wishS = 0 persist
''')
rep('''          if wishAt != starN {
            wishAt = starN''', '''          if nowS - wishS >= 60 {
            wishS = nowS''')

# 3. the tabs' text follows the screen's width, so six still fit on a narrow phone
rep('''font: pixfont; fontSize: 12; color: tab == t.id ? #ffe070 : #f8f8ff; align: center; maxLines: 1 }''',
    '''font: pixfont; fontSize: clamp((screenWidth ?? 411) / 34, 9, 12); color: tab == t.id ? #ffe070 : #f8f8ff; align: center; maxLines: 1 }''')

open(p, 'w').write(s)
print("ok")
