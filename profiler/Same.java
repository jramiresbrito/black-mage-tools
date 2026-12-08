// java Same <old.owl> <new.owl> <scene.json>... : does the new file draw exactly what the old one does, at many moments?
import dev.omalauncher.widgets.lang.*; import java.nio.file.*; import java.util.*;
public class Same extends Prof {
  List<String> out; double ox,oy; StringBuilder ctx=new StringBuilder();
  void draw(WNode.Draw n,Env env){ String op=n.getOp(); List<Ev> a=n.getArgs(); boolean val=Set.of("path","text","image","sprite").contains(op); StringBuilder s=new StringBuilder(op);
    double[] v=new double[a.size()]; for(int i=0;i<a.size();i++){ if(i==0&&val) s.append(' ').append(Integer.toHexString(ev(a.get(0),env).toString().hashCode())); else { v[i]=a.get(i).num(env,0); } }
    if(op.equals("translate")){ double x=ox,y=oy; ox+=v[0]; oy+=v[1]; paint(n.getChildren(),env); ox=x; oy=y; return; }
    for(int i=val?1:0;i<v.length;i++) s.append(' ').append(String.format("%.4f",v[i]));
    for(var e:new TreeMap<>(n.getNamed()).entrySet()) s.append(' ').append(e.getKey()).append('=').append(ev(e.getValue(),env));
    if(n.getChildren()!=null){ int l=ctx.length(); double x=ox,y=oy; ctx.append(String.format("[%s @%.3f,%.3f]",s,ox,oy)); if(!(op.equals("layer")&&v[0]<=0)) paint(n.getChildren(),env); ctx.setLength(l); ox=x; oy=y; return; }
    out.add(ctx+String.format("%s @%.3f,%.3f",s,ox,oy)); }
  void load(String f,String scene) throws Exception{ src=Files.readString(Path.of(f)); p=dev.omalauncher.widgets.lang.Compiler.Companion.compile(src,"w"); int n=p.getGlobals().size(); cell=new Value[n]; letTime=new boolean[n]; fresh=new boolean[n]; deps=new ArrayList<>(); for(int i=0;i<n;i++) deps.add(new BitSet()); root=Env.Companion.root(this);
    for(int i=0;i<n;i++){ Global g=p.getGlobals().get(i); if(g instanceof Global.Asset) cell[i]=str("asset:"+g.getName()); else if(!(g instanceof Global.Let)) cell[i]=Null.INSTANCE; }
    for(int i=0;i<n;i++) if(p.getGlobals().get(i) instanceof Global.State s) cell[i]=ev(s.getInit(),root);
    Obj o=(Obj)Json.INSTANCE.parse(Files.readString(Path.of(scene))); for(var e:o.getFields().entrySet()) for(int i=0;i<n;i++) if(p.getGlobals().get(i).getName().equals(e.getKey())) cell[i]=e.getValue(); }
  List<String> frame(double t){ now=t; out=new ArrayList<>(); changed.clear(); for(int i=0;i<cell.length;i++) changed.set(i); Arrays.fill(fresh,false); for(int i=0;i<cell.length;i++) if(p.getGlobals().get(i) instanceof Global.Let){ if(!fresh[i]) recompute(i); }
    List<Object[]> cs=new ArrayList<>(); find(p.getRoot(),root,cs); cv=new Cv(); for(Object[] c:cs){ ox=oy=0; ctx.setLength(0); try{ paint(((WNode.Element)c[0]).getChildren(),root.child(num(398),num(414))); }catch(Throwable e){ out.add("ERR "+e); } out.add("--canvas"); } return out; }
  public static void main(String[] a) throws Exception{ int bad=0,tot=0; long ops=0; for(int k=2;k<a.length;k++){ Same x=new Same(),y=new Same(); x.load(a[0],a[k]); y.load(a[1],a[k]); int diff=0; String first="";
      for(int f=0;f<160;f++){ double t=100+f*0.0371*(f%3==0?7:1); List<String> p=x.frame(t),q=y.frame(t); tot++; ops+=p.size(); if(!p.equals(q)){ List<String> ps=new ArrayList<>(p),qs=new ArrayList<>(q); Collections.sort(ps); Collections.sort(qs); if(ps.equals(qs)){ reorder++; continue; } diff++; if(first.isEmpty()){ List<String> m=new ArrayList<>(ps); for(String s:qs) m.remove(s); List<String> e=new ArrayList<>(qs); for(String s:ps) e.remove(s); first="t="+t+" missing "+m.size()+" "+(m.isEmpty()?"":m.get(0).substring(0,Math.min(300,m.get(0).length())))+" | extra "+e.size()+" "+(e.isEmpty()?"":e.get(0).substring(0,Math.min(300,e.get(0).length()))); } } }
      if(diff>0){ bad++; System.out.println("DIFFERENT "+a[k]+" "+diff+"/160 "+first); } if(!x.errs.isEmpty()||!y.errs.isEmpty()) System.out.println(a[k]+" errs "+x.errs.keySet()+" / "+y.errs.keySet()); }
    System.out.println((a.length-2)+" scenes, "+tot+" moments, "+ops+" commands: "+(bad==0?"all the same":bad+" scenes differ")+", same but in another order "+reorder); }
  static int reorder=0;
}
