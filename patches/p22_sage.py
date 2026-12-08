# the Sage's constellation: three clear nights instead of seven
import sys
p=sys.argv[1]; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
rep('      sageStar: n => "a star for the chart! ${n}/7"\n','      sageStar: (n, of) => "a star for the chart! ${n}/${of}"\n')
rep('each clear night at the telescope fills a star, and the seventh falls on the roof','each clear night at the telescope fills a star, and the third falls on the roof')
rep('  let sageReady = sageQuest && len(sageStars) >= 7\n','''  // the Sage's constellation: a star for each clear night at the telescope
  let sageSky = [[6, 3.2], [15, 0.6], [24, 3.4]]
  let sageReady = sageQuest && len(sageStars) >= len(sageSky)
''')
rep('          let sq = [[4, 3.5], [8, 1], [12, 2.5], [15, 0.2], [19, 3], [23, 1.2], [26, 3.6]]\n','')
rep('path(sq.map(q =>','path(sageSky.map(q =>'); rep('for q, k in sq {','for q, k in sageSky {')
rep('if sageQuest && len(sageStars) < 7 {','if sageQuest && len(sageStars) < len(sageSky) {')
rep('len(sageStars) == 6 ? str.sageFell : str.sageStar(len(sageStars) + 1)','len(sageStars) == len(sageSky) - 1 ? str.sageFell : str.sageStar(len(sageStars) + 1, len(sageSky))')
rep('"${len(sageStars)}/7"','"${min(len(sageStars), len(sageSky))}/${len(sageSky)}"')
rep('version: "8.1"','version: "8.2"')
rep('    {v: "8.1", date: str.d7dec,','    {v: "8.2", date: str.d7dec, items: [str.n82a]},\n    {v: "8.1", date: str.d7dec,')
rep('      n81a: "','      n82a: "The Astral Sage takes three clear nights at the telescope now, not seven. Stars already found count."\n      n81a: "')
open(p,'w').write(t)
