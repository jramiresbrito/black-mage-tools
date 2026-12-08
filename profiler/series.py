# every frame's time and calls, for a chart. Runs the versions in turn, several times, and keeps each one's fastest run: the
# phone's clock speed changes from one minute to the next. usage: series.py <scene.json> <out.csv> <name>=<widget.owl>...
import subprocess,re,sys,statistics as st
scene,out=sys.argv[1:3]; V=[a.split('=',1) for a in sys.argv[3:]]; cp=open('cp.txt').read().strip(); d={}
for turn in range(4):
    for n,f in V:
        o=subprocess.run(['java','-Dwarm=1500','-Dmeas=300','-Dseries=true','-cp','.:'+cp,'Bench',f,scene],capture_output=True,text=True,timeout=150).stdout
        r=[(float(a),int(b)) for a,b in re.findall(r'^F \d+ ([\d.]+) calls=(\d+)',o,re.M)]
        if n not in d or st.median(a for a,_ in r)<st.median(a for a,_ in d[n]): d[n]=r
for n,r in d.items():
    ms=[a for a,_ in r]; e=ms[0]; hi=0
    for x in ms: e=e*.9+x*.1; hi=max(hi,e)
    print('%s: median %.2f ms, p90 %.2f, worst %.2f, highest 10-frame average %.2f, calls %d to %d'%(n,st.median(ms),sorted(ms)[len(ms)*9//10],max(ms),hi,min(b for _,b in r),max(b for _,b in r)))
k=list(d); m=min(map(len,d.values()))
with open(out,'w') as f:
    f.write('frame,'+','.join('%s ms,%s calls'%(x,x) for x in k)+'\n')
    for i in range(m): f.write('%d,'%i+','.join('%.2f,%d'%d[x][i] for x in k)+'\n')
