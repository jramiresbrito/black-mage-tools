// What a frame of the game really costs: plays the launcher's own drawing rules (Canvas.kt's kept runs) over the owl engine.
// java -cp owl.jar Prof.java <widget.owl> <scene.json> [fps] : redrawn calls per frame, by line
import dev.omalauncher.widgets.lang.*;
import java.nio.file.*; import java.util.*;
public class Prof implements Host {
  Program p; Value[] cell; BitSet dirtyLet=new BitSet(); List<BitSet> deps=new ArrayList<>(); boolean[] letTime; boolean[] fresh;
  double now=100; long timeReads=0; Budget budget=new Budget(200000,1000000000L); Env root; String src; int[] lineAt;
  Deque<BitSet> track=new ArrayDeque<>(); Deque<boolean[]> trackT=new ArrayDeque<>(); BitSet changed=new BitSet();
  long letEvals=0; Map<String,Integer> letChurn=new HashMap<>();
  public Value read(int s){ for(BitSet b:track) { b.set(s); break; } 
    if(p.getGlobals().get(s) instanceof Global.Let && !fresh[s]) recompute(s);
    return cell[s]==null?Null.INSTANCE:cell[s]; }
  void recompute(int s){ fresh[s]=true;
    boolean need=cell[s]==null||letTime[s]; 
    if(!need) for(int d=deps.get(s).nextSetBit(0);d>=0;d=deps.get(s).nextSetBit(d+1)){ if(p.getGlobals().get(d) instanceof Global.Let && !fresh[d]) recompute(d); if(changed.get(d)){need=true;break;} }
    if(!need) return;
    BitSet b=new BitSet(); boolean[] t={false}; track.push(b); trackT.push(t); Value v;
    try{ v=budget.eval(((Global.Let)p.getGlobals().get(s)).getValue(),root); }catch(Throwable e){ v=Null.INSTANCE; errs.putIfAbsent(p.getGlobals().get(s).getName(),""+e); }
    track.pop(); trackT.pop(); letEvals++; deps.set(s,b); letTime[s]=t[0];
    if(cell[s]==null||!cell[s].equals(v)){ cell[s]=v; changed.set(s); letChurn.merge(p.getGlobals().get(s).getName(),1,Integer::sum);} }
  Map<String,String> errs=new TreeMap<>();
  public double time(){ timeReads++; if(!trackT.isEmpty()) trackT.peek()[0]=true; return now; }
  public void write(int s,Value v){ cell[s]=v; changed.set(s); }
  public Integer theme(String n){ return 0xff808080; }
  public Value tile(String n){ return Null.INSTANCE; }
  public void act(String n,List<? extends Value> a){}
  public void runInto(String c,int s){} public void shortcutsInto(String k,int s){} public void pasteInto(int s){}
  public void post(String u,Value b,Map<String,String> h,Integer s,String m,String q){} public void send(int s,Value m){} public void report(String m){}
  public Budget getBudget(){ return budget; }
  static java.lang.reflect.Method NB,SB; static{ try{ NB=Num.class.getMethod("box-impl",double.class); SB=Str.class.getMethod("box-impl",String.class);}catch(Exception e){throw new RuntimeException(e);} }
  static Value num(double d){ try{ return (Value)NB.invoke(null,d);}catch(Exception e){throw new RuntimeException(e);} }
  static Value str(String d){ try{ return (Value)SB.invoke(null,d);}catch(Exception e){throw new RuntimeException(e);} }
  // ---- the painter
  static class Run{int end=-1; boolean stale=true; long recorded=-1,used=-1; int streak=0; int ops; BitSet reads=new BitSet(); boolean t;}
  class Cv{ WNode.Element el; IdentityHashMap<List<WNode>,HashMap<Integer,Run>> runs=new IdentityHashMap<>(); IdentityHashMap<WNode,Long> moving=new IdentityHashMap<>(); long frame=0; boolean animating=false; double w,h; BitSet reads=new BitSet(); boolean dirty(Prof p){ return reads.intersects(p.changed); } }
  Cv cv; boolean keptInside; double ops; Map<Integer,double[]> cost=new TreeMap<>(); boolean counting;
  IdentityHashMap<Value,Integer> sprites=new IdentityHashMap<>();
  Value ev(Ev e,Env env){ return budget.eval(e,env); }
  int deep=0; Map<Integer,Integer> depthAt=new HashMap<>(); void count(WNode.Draw n,double k){ ops+=k; if(counting) { double[] c=cost.computeIfAbsent(n.getPos(),x->new double[2]); c[0]+=k; c[1]++; } }
  void paint(List<WNode> l,Env env){ for(WNode n:l) paintNode(n,env); }
  void paintNode(WNode n,Env env){
    if(n instanceof WNode.Draw d) draw(d,env);
    else if(n instanceof WNode.If i) paint(truthy(ev(i.getCond(),env))?i.getThen():i.getOrElse(),env);
    else if(n instanceof WNode.For f){ List<Value> l=Builtins.INSTANCE.iterable(ev(f.getList(),env)); for(int i=0;i<l.size();i++) paint(f.getBody(),env.child(l.get(i),num(i))); }
    else if(n instanceof WNode.Lets t) paint(t.getChildren(),env.lets(t.getValues())); }
  static boolean truthy(Value v){ return v.getTruthy(); }
  int nest=0; boolean kept(){ return cv.animating; }
  void draw(WNode.Draw n,Env env){
    String op=n.getOp(); Value first=null; List<Ev> a=n.getArgs(); double k=1;
    boolean val=Set.of("path","text","image","sprite","scene","model").contains(op); if(val) first=ev(a.get(0),env);
    for(int i=val?1:0;i<a.size();i++) a.get(i).num(env,0);
    boolean box=Set.of("translate","rotate","scale","clip","layer").contains(op);
    if(op.equals("layer")){ double al=a.get(0).num(env,0); if(al<=0) return; }
    if(!box) for(Ev e:n.getNamed().values()) ev(e,env);
    if(op.equals("sprite")){ Value fv=first; k=sprites.computeIfAbsent(fv,x->Sprite.Companion.parse(fv).getSize()); }
    count(n,k);
    if(n.getChildren()!=null){ boolean ki=keptInside; keptInside=false; if(ki) paintKept(n.getChildren(),env); else paint(n.getChildren(),env); } }
  boolean isMoving(WNode n){ Long u=cv.moving.get(n); if(u==null) return false; if(u>cv.frame) return true; cv.moving.remove(n); return false; }
  void paintKept(List<WNode> l,Env env){ int j=0; while(j<l.size()){ WNode n=l.get(j); if(isMoving(n)){ paintMoving(n,env); j++; continue; } int e=j+1; while(e<l.size()&&!isMoving(l.get(e))) e++; paintRun(l,j,e,env); j=e; } }
  void paintMoving(WNode n,Env env){
    if(n instanceof WNode.If i) paintKept(truthy(ev(i.getCond(),env))?i.getThen():i.getOrElse(),env);
    else if(n instanceof WNode.Lets t){ Env x=env.lets(t.getValues()); letsOf.put(x,t.getValues()); paintKept(t.getChildren(),x); }
    else if(n instanceof WNode.Draw d){ if(d.getChildren()==null) draw(d,env); else { keptInside=true; try{draw(d,env);}finally{keptInside=false;} } }
    else paintNode(n,env); }
  Env refresh(Env e){ if(e.getParent()==null) return e; Object[] s=e.getSlots().clone(); return new Env(this,refresh(e.getParent()),s); }
  Env freshLets(Env env){ // the launcher records with its lets worked out again, so what they read counts as read
    if(env==root||env.getParent()==null) return env; Object[] o=orig.get(env); return env; }
  IdentityHashMap<Env,Object[]> orig=new IdentityHashMap<>();
  void paintRun(List<WNode> l,int s,int e,Env env){
    Run r=cv.runs.computeIfAbsent(l,x->new HashMap<>()).computeIfAbsent(s,x->new Run()); r.used=cv.frame;
    if(!r.stale&&r.end==e){ replays++; return; }
    r.streak=(r.end==e&&r.recorded==cv.frame-1)?r.streak+1:0;
    if(r.streak>=3){ for(int k=s;k<e;k++) cv.moving.put(l.get(k),cv.frame+60); for(int k=s;k<e;k++) paintNode(l.get(k),env); return; }
    r.end=e; r.stale=false; r.recorded=cv.frame; r.reads=new BitSet(); boolean[] t={false};
    track.push(r.reads); trackT.push(t);
    Env re=rebuild(env);
    for(int k=s;k<e;k++){ long before=timeReads; paintNode(l.get(k),re); if(timeReads!=before) cv.moving.put(l.get(k),cv.frame+60); }
    track.pop(); trackT.pop(); r.t=t[0];
    for(int k=s;k<e;k++) if(isMoving(l.get(k))) r.stale=true; }
  // an Env whose lets are unevaluated again (Env.lets caches what it works out): the parse keeps them in letsOf
  Env rebuild(Env env){ if(env.getParent()==null) return env; List<Ev> lv=letsOf.get(env); Env par=rebuild(env.getParent()); Env x; if(lv!=null){ x=par.lets(lv); letsOf.put(x,lv);} else x=new Env(this,par,env.getSlots().clone()); return x; }
  IdentityHashMap<Env,List<Ev>> letsOf=new IdentityHashMap<>();
  long replays=0;
  void find(List<WNode> l,Env env,List<Object[]> out){ for(WNode n:l){ if(n instanceof WNode.Element e){ if(e.getKind().equals("Canvas")) out.add(new Object[]{e,env}); else find(e.getChildren(),env,out);} else if(n instanceof WNode.If i) find(truthy(ev(i.getCond(),env))?i.getThen():i.getOrElse(),env,out); else if(n instanceof WNode.Lets t) find(t.getChildren(),env.lets(t.getValues()),out); } }
  public static void main(String[] a) throws Exception{ new Prof().go(a); }
  void go(String[] a) throws Exception{
    src=Files.readString(Path.of(a[0])); p=dev.omalauncher.widgets.lang.Compiler.Companion.compile(src,"w"); int n=p.getGlobals().size(); cell=new Value[n]; letTime=new boolean[n]; fresh=new boolean[n]; for(int i=0;i<n;i++) deps.add(new BitSet()); root=Env.Companion.root(this);
    double W=Double.parseDouble(System.getProperty("w","398")),H=Double.parseDouble(System.getProperty("h","414"));
    for(int i=0;i<n;i++){ Global g=p.getGlobals().get(i); if(g instanceof Global.Asset) cell[i]=str("asset:"+g.getName()); else if(!(g instanceof Global.Let)) cell[i]=Null.INSTANCE; }
    for(int i=0;i<n;i++) if(p.getGlobals().get(i) instanceof Global.State s) cell[i]=ev(s.getInit(),root);
    Obj o=(Obj)Json.INSTANCE.parse(Files.readString(Path.of(a[1])));
    for(var e:o.getFields().entrySet()){ boolean hit=false; for(int i=0;i<n;i++) if(p.getGlobals().get(i).getName().equals(e.getKey())){ cell[i]=e.getValue(); hit=true; } if(!hit) System.out.println("no state "+e.getKey()); }
    double fps=a.length>2?Double.parseDouble(a[2]):30; int warm=150,meas=90; List<Cv> cvs=new ArrayList<>(); double total=0; long ns=0,le=0; double[] perCv=null; Map<Integer,String> dump;
    for(int f=0;f<warm+meas;f++){
      now=100+f/fps; changed.clear(); Arrays.fill(fresh,false); if(f==0) for(int i=0;i<n;i++) changed.set(i);
      long t0=System.nanoTime(); long l0=letEvals; if(f==warm) letChurn.clear();
      for(int i=0;i<n;i++) if(p.getGlobals().get(i) instanceof Global.Let && !fresh[i]) recompute(i);
      if(f==0){ List<Object[]> out=new ArrayList<>(); find(p.getRoot(),root,out); for(Object[] x:out){ Cv c=new Cv(); c.el=(WNode.Element)x[0]; c.w=W; c.h=H; cvs.add(c);} perCv=new double[cvs.size()]; }
      counting=f>=warm; int ci=0;
      for(Cv c:cvs){ cv=c; c.frame++; 
        for(var m:c.runs.values()) for(Run r:m.values()) if(!r.stale&&(r.t||r.reads.intersects(changed))) r.stale=true;
        Env env=root.child(num(c.w),num(c.h)); long tr=timeReads; ops=0; keptInside=false;
        boolean need=c.frame==1||c.animating||c.dirty(this);
        if(need){ c.reads.clear(); track.push(c.reads); trackT.push(new boolean[1]); try{ if(c.animating) paintKept(c.el.getChildren(),env); else paint(c.el.getChildren(),env);}catch(Throwable e){ errs.put("canvas",""+e);} track.pop(); trackT.pop(); }
        if(need){ c.animating=timeReads!=tr; if(!c.animating){ c.runs.clear(); c.moving.clear(); } } for(var m:c.runs.values()) m.values().removeIf(r->r.used!=c.frame);
        if(counting){ perCv[ci]+=ops; if(Boolean.getBoolean("series")&&ops>0) System.out.print(Math.round(ops)+" "); } ci++; }
      if(counting){ ns+=System.nanoTime()-t0; le+=letEvals-l0; } }
    int F=meas; double all=0; for(double x:perCv) all+=x; System.out.printf("%s: %.0f calls drawn a frame (canvases %s), %d lets worked out a frame, %d replays, engine %.2f ms%n",a[1],all/F,Arrays.toString(Arrays.stream(perCv).mapToLong(x->Math.round(x/F)).toArray()),le/F,replays/(warm+meas),ns/1e6/F);
    String[] lines=src.split("\n",-1); cost.entrySet().stream().sorted((x,y)->Double.compare(y.getValue()[0],x.getValue()[0])).limit(Integer.getInteger("top",14)).forEach(e->{ int[] lc=line(e.getKey()); System.out.printf("%8.1f  x%-5.1f line %d: %s%n",e.getValue()[0]/F,e.getValue()[1]/F,lc[0],cut(lines[Math.min(lc[0]-1,lines.length-1)].trim())); });
    if(Boolean.getBoolean("lets")) letChurn.entrySet().stream().sorted((x,y)->y.getValue()-x.getValue()).limit(60).forEach(e->System.out.print(e.getKey()+":"+e.getValue()+" ")); if(!errs.isEmpty()) System.out.println("\nerrors "+errs.size()+" "+errs.toString().substring(0,Math.min(600,errs.toString().length()))); }
  String cut(String s){ return s.length()>110?s.substring(0,110):s; }
  int[] line(int pos){ if(Boolean.getBoolean("posline")) return new int[]{pos,0}; int l=1; for(int i=0;i<Math.min(pos,src.length());i++) if(src.charAt(i)=='\n') l++; return new int[]{l,0}; }
}
