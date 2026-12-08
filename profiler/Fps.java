// Does the on-screen counter tell the truth? Runs the game's own counter at known frame rates. java -cp ... Fps <widget.owl>
import dev.omalauncher.widgets.lang.*; import java.nio.file.*; import java.util.*;
public class Fps extends Bench {
  int slot(String n){ for(int i=0;i<p.getGlobals().size();i++) if(p.getGlobals().get(i).getName().equals(n)) return i; throw new RuntimeException(n); }
  @SuppressWarnings("unchecked") void load(String f) throws Exception{ src=Files.readString(Path.of(f)); p=dev.omalauncher.widgets.lang.Compiler.Companion.compile(src,"w"); int n=p.getGlobals().size(); st=new androidx.compose.runtime.State[n]; readN=new long[n]; root=Env.Companion.root(this);
    for(int i=0;i<n;i++){ Global g=p.getGlobals().get(i); if(g instanceof Global.Let le) st[i]=androidx.compose.runtime.SnapshotStateKt.derivedStateOf(androidx.compose.runtime.SnapshotStateKt.structuralEqualityPolicy(),()->inst(le.getValue(),le.getName())); else st[i]=androidx.compose.runtime.SnapshotStateKt.mutableStateOf(g instanceof Global.Asset?str("asset:"+g.getName()):Null.INSTANCE,androidx.compose.runtime.SnapshotStateKt.structuralEqualityPolicy()); }
    for(int i=0;i<n;i++) if(p.getGlobals().get(i) instanceof Global.State s) write(i,budget.eval(s.getInit(),root)); }
  double t=5; void frame(double dt){ t+=dt; ft.setDoubleValue(t); for(Trigger g:p.getTriggers()) if(g.getKind()==TriggerKind.FRAME) g.getAction().getRun().invoke(root,List.of(num(dt))); }
  public static void main(String[] a) throws Exception{ Fps f=new Fps(); f.load(a[0]); int s=f.slot("fpsNow");
    for(double hz:new double[]{60,30,45,24,15,10,5,60}){ for(int k=0;k<hz*4;k++) f.frame(1/hz); System.out.println("steady "+hz+" -> shows "+f.read(s)); }
    for(int k=0;k<120;k++) f.frame(1/60.0); StringBuilder b=new StringBuilder(); double flip=f.t; double end=f.t+6,last=-1; while(f.t<end){ boolean fast=((int)((f.t-flip)/0.5))%2==0; f.frame(fast?1/60.0:1/30.0); double v=((Num)f.read(s)).getV(); if(v!=last){ b.append(v).append(' '); last=v; } } System.out.println("half a second at 60, half at 30 -> shows "+b);
    Random r=new Random(1); for(int k=0;k<300;k++) f.frame((1/60.0)*(r.nextInt(10)==0?3:1)); System.out.println("60 with one frame in ten taking three -> shows "+f.read(s)+" (really 50)");
    f.t+=20; for(int k=0;k<90;k++) f.frame(1/60.0); System.out.println("after 20 s off screen, at 60 -> shows "+f.read(s)); System.exit(0); } }
