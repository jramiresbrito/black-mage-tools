// Does each scene play once, when it should? Runs the real game: presses its buttons on the screen, which has a clock of its own,
// goes back to the tile, then loads the widget again (the states stay, the clock starts over). java -cp ... Scenes <widget.owl>...
import dev.omalauncher.widgets.lang.*; import java.nio.file.*; import java.util.*;
public class Scenes extends Fps {
  // press2: the button tapped twice before the view is drawn again (a second tap on a button that the first took away)
  int presses=1;
  String mark; boolean seen; String around(int pos,int n){ return src.substring(Math.max(0,pos),Math.min(src.length(),pos+n)); }
  void draw(WNode.Draw n,Env env){ if(src.startsWith(n.getOp(),n.getPos())?around(n.getPos(),260).split("\n")[0].contains(mark):src.substring(src.lastIndexOf('\n',n.getPos())+1,src.indexOf('\n',n.getPos())).contains(mark)) seen=true; if(n.getChildren()!=null) paint(n.getChildren(),env); }
  boolean shown(){ seen=false; List<Object[]> cs=new ArrayList<>(); find(p.getRoot(),root,cs); for(Object[] c:cs) try{ paint(((WNode.Element)c[0]).getChildren(),((Env)c[1]).child(num(398),num(414))); }catch(Throwable x){ err=""+x; } return seen; }
  String err=""; void set(String json){ Obj o=(Obj)Json.INSTANCE.parse(json); for(var e:o.getFields().entrySet()) write(slot(e.getKey()),e.getValue()); }
  boolean press(List<WNode> l,Env env,String key){ for(WNode n:l){ if(n instanceof WNode.Element e){ if(e.getKind().equals("Button")&&e.getHandlers().get("onTap")!=null&&around(e.getPos(),150).contains(key)){ for(int r=0;r<presses;r++) e.getHandlers().get("onTap").getRun().invoke(env,List.of()); return true; } if(press(e.getChildren(),env,key)) return true; }
      else if(n instanceof WNode.If i){ if(press(truthy(budget.eval(i.getCond(),env))?i.getThen():i.getOrElse(),env,key)) return true; }
      else if(n instanceof WNode.Lets t){ if(press(t.getChildren(),env.lets(t.getValues()),key)) return true; }
      else if(n instanceof WNode.For f){ List<Value> v=Builtins.INSTANCE.iterable(budget.eval(f.getList(),env)); for(int i=0;i<v.size();i++) if(press(f.getBody(),env.child(v.get(i),num(i)),key)) return true; } } return false; }
  void trigger(String key,Value... a){ for(Trigger g:p.getTriggers()) if(src.substring(src.lastIndexOf('\n',g.getPos())+1,src.indexOf('\n',g.getPos())).contains(key)){ g.getAction().getRun().invoke(root,List.of(a)); return; } throw new RuntimeException("no trigger "+key); }
  double run(double secs){ double s=0; for(int k=0;k<secs*20;k++){ frame(.05); if(k%2==0&&shown()) s+=.1; } return s; }
  static String one(String f,String json,String mark,String button,int taps,String trig,String after) throws Exception{ Scenes x=new Scenes(); x.load(f); x.mark=mark; x.set(json); x.t=30; double before=x.run(2); double tile=x.t;
    if(!button.isEmpty()){ x.t=0; for(int k=0;k<160;k++) x.frame(.05); for(int k=0;k<taps;k++){ if(!x.press(x.p.getScreen(),x.root,button)) return "button not found"; x.frame(.05); } if(x.t>0) x.t=tile+8; }
    if(!after.isEmpty()) x.set(after); if(!trig.isEmpty()) x.trigger(trig,trig.contains("on level")?new Value[]{num(9),num(8)}:new Value[0]);
    double play=x.run(40); x.t=0; double again=x.run(150); return String.format("shown %4.1f s after it starts, %4.1f s again after a reload%s%s",play,again,before>0?"  (and "+before+" s before!)":"",x.err.isEmpty()?"":"  "+x.err); }
  public static void main(String[] a) throws Exception{ String[][] S={
    {"reborn as an Archer","{\"cls\":\"mage\",\"trophies\":[\"eclipse\"],\"tab\":\"status\"}","rbt < 1","str.rebirthGo","2","",""},
    {"reborn as a Druid","{\"cls\":\"archer\",\"job\":\"archer\",\"owned\":[\"black\",\"default\",\"archer\"],\"trophies\":[\"eclipse\"],\"atro\":[\"blight\"],\"duoWon\":true,\"tab\":\"status\"}","rbt < 1","str.duoGo","2","",""},
    {"reborn as a Knight","{\"cls\":\"druid\",\"job\":\"druid\",\"owned\":[\"black\",\"default\",\"archer\",\"druid\"],\"dtro\":[\"nameless\"],\"xp\":90000,\"tab\":\"status\"}","rbt < 1","str.kGo","1","when become",""},
    {"another class","{\"cls\":\"mage\",\"owned\":[\"black\",\"default\",\"archer\"]}","#f0e8ff, max","","0","when become","{\"become\":\"archer\"}"},
    {"a level","{\"cls\":\"mage\"}","str.levelUp, hx,","","0","on level {",""},
    {"a sign of the zodiac","{\"cls\":\"mage\"}","str.zNames[","","0","when gaze","{\"gaze\":true,\"gazeAt\":34,\"starNight\":\"x\"}"},
    {"the zodiac's end","{\"zodDone\":true,\"tab\":\"stars\"}","str.zEnd, cx,","str.zAgain","1","",""},
    {"the zodiac's end, found","{\"cls\":\"mage\"}","str.zEnd, cx,","","0","when zAll",""},
    {"the credits","{\"tab\":\"news\",\"newsPage\":\"credits\"}","min(0.88, ct","str.creditsRoll","1","",""}};
    for(String[] s:S) for(String f:a) System.out.printf("%-24s %-9s %s%n",s[0],Path.of(f).getFileName(),one(f,s[1],s[2],s[3],Integer.parseInt(s[4]),s[5],s[6])); System.exit(0); } }
