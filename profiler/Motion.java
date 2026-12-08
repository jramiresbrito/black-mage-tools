// What moves, over time, in the real game: the pet following him at home, and which way he faces in a fight.
// java -cp ... Motion <widget.owl>
import dev.omalauncher.widgets.lang.*; import java.util.*;
public class Motion extends Scenes {
  Value v(String n){ return read(slot(n)); } double n(String k){ return ((Num)v(k)).getV(); }
  static Motion make(String f,String json) throws Exception{ Motion m=new Motion(); m.load(f); m.set(json); m.t=100; return m; }
  public static void main(String[] a) throws Exception{
    Motion m=make(a[0],"{\"cls\":\"mage\",\"D\":{\"cat\":\"follow\"}}"); for(int k=0;k<40;k++) m.frame(.05);
    m.set("{\"go\":{\"at\":"+m.t+",\"fx\":60,\"fy\":120,\"tx\":250,\"ty\":110,\"hold\":4}}"); double px=m.n("catX"),jump=0,slid=0;
    for(int k=0;k<200;k++){ m.frame(.05); double x=m.n("catX"),d=Math.abs(x-px); px=x; jump=Math.max(jump,d); String pose=""+m.v("catPose"); if(!pose.contains("walk")&&d>.6) slid+=d;
      if(k%10==0) System.out.printf("%4.1f s  he %s at %5.1f, the pet at %5.1f %s left=%s%n",k*.05,m.v("mode"),m.n("mageX"),x,pose,m.v("catLeft")); }
    System.out.printf("biggest step %.1f px, slid while sitting %.1f px%n",jump,slid);
    for(String cls:new String[]{"mage","archer","druid","knight"}) for(int[] q:new int[][]{{0,-110},{0,110},{-110,0},{110,0}}){
      String D="{\"mode\":\"adventure\",\"adv\":{\"on\":true,\"leaveAt\":-90,\"at\":-80,\"endAt\":1000000000,\"hp\":12,\"maxHp\":13,\"fainted\":false,\"hurtAt\":-100,\"next\":1000000000,\"dg\":\"keep\",\"bMax\":0,\"bHp\":0,\"bAt\":-100,\"bNext\":1000000000,\"bDeadAt\":-100,\"mat\":50,\"mx0\":300,\"mtx\":300,\"my0\":200,\"mty\":200,\"sAt\":-100,\"sRes\":true},\"foe\":{\"adv\":true,\"kind\":\"goblin\",\"side\":1,\"at\":90,\"x\":0,\"y\":0,\"sx\":"+(310+q[0])+",\"sy\":"+(220+q[1])+",\"tx\":"+(310+q[0])+",\"ty\":"+(220+q[1])+",\"hp\":9,\"until\":100000,\"deadAt\":-100,\"hitAt\":-100,\"reward\":0}}";
      Motion f=make(a[0],"{\"cls\":\""+cls+"\",\"job\":\""+(cls.equals("mage")?"black":cls)+"\",\"D\":"+D+"}"); for(int k=0;k<10;k++) f.frame(.05); StringBuilder b=new StringBuilder();
      double l=Math.hypot(q[0],q[1]); f.set(cls.equals("knight")?"{\"swing\":{\"at\":"+f.t+",\"left\":"+(q[0]<0)+",\"ux\":"+q[0]/l+",\"uy\":"+q[1]/l+"}}":"{\"shot\":{\"at\":"+f.t+",\"tx\":"+(320+q[0])+",\"ty\":"+(232+q[1])+",\"crit\":false,\"el\":\"fire\"}}");
      for(int k=0;k<60;k++){ if(k%6==0) b.append(" "+f.v("face").toString().replaceAll(".*v=([A-Z]?).*","$1")+"/"+(cls.equals("knight")?f.v("hdF"):f.v("chB")).toString().replaceAll(".*v=([^)]*)\\).*","$1")); f.frame(.05); }
      System.out.printf("%-7s enemy at %4d,%4d:%s%n",cls,q[0],q[1],b); }
    System.exit(0); } }
