// What a frame really costs in time: the real engine over the real Compose runtime, as the launcher wires them.
// java -cp owl.jar:lib/*:. Bench <widget.owl> <scene.json>...
import dev.omalauncher.widgets.lang.*; import androidx.compose.runtime.*; import androidx.compose.runtime.snapshots.*; import kotlin.Unit; import kotlin.jvm.functions.*;
import java.nio.file.*; import java.util.*;
public class Bench extends Prof {
  State<Value>[] st; MutableDoubleState ft=SnapshotDoubleStateKt.mutableDoubleStateOf(0.0); boolean inDraw,ticked; int timed=0; long tick=0; long evals=0; double at=0;
  SnapshotStateObserver owner=new SnapshotStateObserver(f->{f.invoke();return Unit.INSTANCE;}), runObs=new SnapshotStateObserver(f->{f.invoke();return Unit.INSTANCE;});
  boolean drawDirty; Map<String,long[]> letNs=new HashMap<>();
  long[] readN; boolean cnt=Boolean.getBoolean("reads"); public Value read(int s){ if(cnt&&inDraw&&timed==0&&inLet==0) readN[s]++; return st[s].getValue(); }
  public double time(){ timeReads++; return ft.getDoubleValue(); }
  public void write(int s,Value v){ ((MutableState<Value>)st[s]).setValue(v); }
  int inLet=0; Value inst(Ev e,String name){ inLet++; try{ return inst0(e,name);} finally{ inLet--; } }
  Value inst0(Ev e,String name){ if(e.getConst()!=null) return e.getConst(); evals++; boolean t=ticked&&!inDraw&&timed==0; long a=System.nanoTime(); if(t) timed++; try{ return budget.eval(e,root);}catch(Throwable x){ return Null.INSTANCE; }finally{ long d=System.nanoTime()-a; if(t){ timed--; tick+=d; } long[] q=letNs.computeIfAbsent(name,k->new long[2]); q[0]+=d; q[1]++; } }
  class Flow{ Ev e; Set<Object> reads=new HashSet<>(); boolean hit=true; String n; void run(){ if(!hit) return; hit=false; reads.clear(); Snapshot s=Snapshot.Companion.takeSnapshot(o->{reads.add(o);return Unit.INSTANCE;}); try{ s.enter(()->inst(e,n)); }finally{ s.dispose(); } } }
  List<Flow> flows=new ArrayList<>();
  Function1<Object,Unit> onDraw=x->{ drawDirty=true; return Unit.INSTANCE; };
  Function1<Run,Unit> onStale=r->{ r.stale=true; drawDirty=true; return Unit.INSTANCE; };
  void paintRun(List<WNode> l,int s,int e,Env env){
    Run r=cv.runs.computeIfAbsent(l,x->new HashMap<>()).computeIfAbsent(s,x->new Run()); r.used=cv.frame;
    if(!r.stale&&r.end==e){ replays++; return; }
    r.streak=(r.end==e&&r.recorded==cv.frame-1)?r.streak+1:0;
    if(r.streak>=3){ for(int k=s;k<e;k++) cv.moving.put(l.get(k),cv.frame+60); for(int k=s;k<e;k++) paintNode(l.get(k),env); return; }
    r.end=e; r.stale=false; r.recorded=cv.frame; Env re=rebuild(env);
    runObs.observeReads(r,onStale,()->{ for(int k=s;k<e;k++){ long b=timeReads; paintNode(l.get(k),re); if(timeReads!=b) cv.moving.put(l.get(k),cv.frame+60); } return Unit.INSTANCE; });
    for(int k=s;k<e;k++) if(isMoving(l.get(k))) r.stale=true; }
  @SuppressWarnings("unchecked") void run(String f,String scene) throws Exception{
    src=Files.readString(Path.of(f)); p=dev.omalauncher.widgets.lang.Compiler.Companion.compile(src,"w"); int n=p.getGlobals().size(); st=new State[n]; readN=new long[n]; root=Env.Companion.root(this);
    for(int i=0;i<n;i++){ Global g=p.getGlobals().get(i); if(g instanceof Global.Let le) st[i]=SnapshotStateKt.derivedStateOf(SnapshotStateKt.structuralEqualityPolicy(),()->inst(le.getValue(),le.getName())); else st[i]=SnapshotStateKt.mutableStateOf(g instanceof Global.Asset?str("asset:"+g.getName()):Null.INSTANCE,SnapshotStateKt.structuralEqualityPolicy()); }
    for(int i=0;i<n;i++) if(p.getGlobals().get(i) instanceof Global.State s) write(i,budget.eval(s.getInit(),root));
    Obj o=(Obj)Json.INSTANCE.parse(Files.readString(Path.of(scene))); for(var e:o.getFields().entrySet()) for(int i=0;i<n;i++) if(p.getGlobals().get(i).getName().equals(e.getKey())) write(i,e.getValue());
    for(Trigger t:p.getTriggers()) if(t.getKind()==TriggerKind.WHEN||t.getKind()==TriggerKind.ON){ Flow q=new Flow(); q.e=t.getExpr(); q.n="when:"+t.getPos(); flows.add(q); Snapshot.Companion.registerApplyObserver((ch,sn)->{ for(Object c:ch) if(q.reads.contains(c)){ q.hit=true; break; } return Unit.INSTANCE; }); }
    owner.start(); runObs.start(); List<Object[]> cs=new ArrayList<>(); find(p.getRoot(),root,cs); Cv c=new Cv(); c.el=(WNode.Element)cs.get(cs.size()-1)[0]; c.w=398; c.h=414; Env env=root.child(num(398),num(414)); Object scope=new Object();
    int warm=Integer.getInteger("warm",2500),meas=Integer.getInteger("meas",600); long A=0,B=0,C=0,TK=0,EV=0; double OP=0; double[] fr=new double[meas]; boolean frameTrig=p.getTriggers().stream().anyMatch(t->t.getKind()==TriggerKind.FRAME);
    for(int k=0;k<warm+meas;k++){ if(k==warm){ Arrays.fill(readN,0); letNs.clear(); selfNs.clear(); } tick=0; long e0=evals; ticked=true; long t0=System.nanoTime(); ft.setDoubleValue(100+k/60.0);
      if(frameTrig) for(Trigger t:p.getTriggers()) if(t.getKind()==TriggerKind.FRAME) t.getAction().getRun().invoke(root,List.of(num(1/60.0)));
      Snapshot.Companion.sendApplyNotifications(); long t1=System.nanoTime(); for(Flow q:flows) q.run(); long t2=System.nanoTime();
      cv=c; c.frame++; inDraw=true; ops=0; keptInside=false; long tr=timeReads;
      owner.observeReads(scope,onDraw,()->{ try{ if(c.animating) paintKept(c.el.getChildren(),env); else paint(c.el.getChildren(),env);}catch(Throwable x){errs.put("canvas",""+x);} return Unit.INSTANCE; });
      c.animating=timeReads!=tr; if(!c.animating){ c.runs.clear(); c.moving.clear(); runObs.clear(); } else for(var m:c.runs.values()) m.values().removeIf(r->{ if(r.used!=c.frame){ runObs.clear(r); return true;} return false; });
      inDraw=false; ticked=false; long t3=System.nanoTime(); if(k>=warm){ A+=t1-t0; B+=t2-t1; C+=t3-t2; TK+=tick; EV+=evals-e0; OP+=ops; fr[k-warm]=(tick+t3-t2)/1e6; if(Boolean.getBoolean("series")&&k-warm<240) System.out.printf("F %d %.2f calls=%.0f moving=%d runs=%d tick=%.2f%n",k-warm,fr[k-warm],(double)ops,c.moving.size(),c.runs.values().stream().mapToInt(Map::size).sum(),tick/1e6); } }
    double m=1e6*meas; System.out.printf("%-12s %-18s whole %.2f ms = lets %.2f + triggers %.2f + drawing %.2f | launcher's count %.2f | %d evals, %.0f calls%s%n",Path.of(f).getFileName(),scene.replace(".json",""),(A+B+C)/m,A/m,B/m,C/m,(TK+C)/m,EV/meas,OP/meas,errs.isEmpty()?"":" "+errs);
    double ema=fr[0],hi=0,lo=9e9; for(double x:fr){ ema=ema*.9+x*.1; hi=Math.max(hi,ema); lo=Math.min(lo,ema); } double[] q=fr.clone(); Arrays.sort(q);
    System.out.printf("   per frame: median %.3f, p90 %.3f, p99 %.3f, worst %.3f | launcher's 10-draw average: %.3f to %.3f%n",q[meas/2],q[meas*9/10],q[meas*99/100],q[meas-1],lo,hi);
    if(cnt){ long tot=0; List<Integer> ix=new ArrayList<>(); for(int i=0;i<n;i++){ tot+=readN[i]; ix.add(i); } ix.sort((x,y)->Long.compare(readN[y],readN[x])); StringBuilder b=new StringBuilder(); for(int i=0;i<40;i++) b.append(p.getGlobals().get(ix.get(i)).getName()).append(p.getGlobals().get(ix.get(i)) instanceof Global.Let?"* ":" ").append(readN[ix.get(i)]/meas).append(", "); System.out.println("   reads a frame "+tot/meas+": "+b); }
    if(prof) selfNs.entrySet().stream().sorted((x,y)->Long.compare(y.getValue()[0],x.getValue()[0])).limit(Integer.getInteger("nl",22)).forEach(e->{ int l=e.getKey()<0?0:(int)src.substring(0,Math.min(e.getKey(),src.length())).chars().filter(ch->ch==10).count()+1; System.out.printf("   %6.1f us x%.1f %s%n",e.getValue()[0]/1e3/meas,e.getValue()[1]/(double)meas,l==0?"(if/let nodes)":l+": "+src.split("\n",-1)[l-1].trim()); });
    if(Boolean.getBoolean("lets")) letNs.entrySet().stream().sorted((x,y)->Long.compare(y.getValue()[0],x.getValue()[0])).limit(25).forEach(e->System.out.printf("   %6.1f us x%.2f %s%n",e.getValue()[0]/1e3/meas,e.getValue()[1]/(double)meas,e.getKey())); }
  Map<Integer,long[]> selfNs=new HashMap<>(); long childNs=0; boolean prof=Boolean.getBoolean("lines");
  void paintNode(WNode n,Env env){ if(!prof){ super.paintNode(n,env); return; } int pos=n instanceof WNode.Draw d?d.getPos():n instanceof WNode.If i?-1-System.identityHashCode(i.getCond())%1:-2; long saved=childNs; childNs=0; long a=System.nanoTime(); super.paintNode(n,env); long d=System.nanoTime()-a; long[] q=selfNs.computeIfAbsent(pos,k->new long[2]); q[0]+=d-childNs; q[1]++; childNs=saved+d; }
  public static void main(String[] a) throws Exception{ for(int i=1;i<a.length;i++) new Bench().run(a[0],a[i]); System.exit(0); }
}
