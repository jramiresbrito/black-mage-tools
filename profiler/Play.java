// Plays the real game from a script, as the launcher would: every frame its `every frame` triggers, its `every Ns`
// triggers when due, each `when` trigger on its rising edge, and each `on x` when x changes (not for its first value, nor
// for null, as the launcher has it). For checking a rule, a boss or a debug tool
// without the phone. java -cp ... Play <widget.owl> <script>   (the script: a file, or - for stdin)
//
//   set {"cls": "mage", "xp": 1500}       states, as JSON (paths not allowed: give the whole value)
//   merge adv {"hp": 3, "mtx": 900}       only those fields of an object state change
//   wait 2.5                              seconds of play, at 60 frames a second
//   press call a rainbow                  taps the first Button whose source mentions the text (str.dbgRainbow…)
//   tap 300 140                           taps the tile's Canvas at that point, in dp (its onTap gets x and y)
//   tapscreen 30 40                       the same, on the first Canvas with an onTap in the window it opens (its screen)
//   tapd bossCX camX bossCY camY 0 -6     taps where values say: x = bossCX - camX (+ 0), y = bossCY - camY (- 6)
//   print xp level foe.kind adv.hp        values, dotted paths into objects
//   json adv                              a value as JSON, whole (to stage it in a picture: owl-send … set D {"adv": …})
//   expect level 16                       fails (exit 1) unless the value prints as that
//   recreate 0.5                          the view made again, as when the game is opened after a while away: the states not
//                                         persisted start over, the clock (time) starts again at that value, the every
//                                         triggers count from it, and each `when` already true runs, as a starting widget's does
//   (values longer than 80 characters are cut, unless run with -Dfull=1)
//   -Dt0=1796900000: the clock's start (100), say a real date, for what depends on the day (the map's monsters)
//   # a comment
import dev.omalauncher.widgets.lang.*; import java.nio.file.*; import java.util.*;
public class Play extends Motion {
  List<Trigger> whens = new ArrayList<>(), everys = new ArrayList<>(), ons = new ArrayList<>(); boolean[] was; double[] due, step; int fails; Value[] onWas;
  void ready() {
    for (Trigger g : p.getTriggers()) { if (g.getKind() == TriggerKind.WHEN) whens.add(g); else if (g.getKind() == TriggerKind.EVERY) everys.add(g); else if (g.getKind() == TriggerKind.ON && g.getEach() == null) ons.add(g); }
    was = new boolean[whens.size()]; due = new double[everys.size()]; step = new double[everys.size()];
    for (int k = 0; k < everys.size(); k++) { step[k] = ((Num) budget.eval(everys.get(k).getExpr(), root)).getV(); due[k] = t + step[k]; }
    for (int k = 0; k < whens.size(); k++) was[k] = cond(k);
    onWas = new Value[ons.size()]; for (int k = 0; k < ons.size(); k++) { Value v = onVal(k); onWas[k] = v instanceof Null ? null : v; }
  }
  Value onVal(int k) { try { return budget.eval(ons.get(k).getExpr(), root); } catch (Throwable x) { return Null.INSTANCE; } }
  // an `on` whose value changed runs, with value and old by the names its action takes
  boolean onChanged() { boolean any = false;
    for (int k = 0; k < ons.size(); k++) { Value v = onVal(k); if (v instanceof Null) continue;
      if (onWas[k] == null) { onWas[k] = v; continue; }
      if (!v.equals(onWas[k])) { Value o = onWas[k]; onWas[k] = v; List<Value> args = new ArrayList<>();
        for (String n : ons.get(k).getAction().getParams()) args.add(n.equals("old") ? o : v);
        run(ons.get(k), args); any = true; } }
    return any; }
  // -Dw=465 -Dh=320: the tile's size in dp, as the launcher gives it (tileWidth, tileHeight), to match a picture
  @Override public Value tile(String n) { String l = n.toLowerCase(), v = l.endsWith("width") ? System.getProperty("w") : l.endsWith("height") ? System.getProperty("h") : null;
    return v != null ? Json.INSTANCE.parse(v) : super.tile(n); }
  boolean cond(int k) { try { return truthy(budget.eval(whens.get(k).getExpr(), root)); } catch (Throwable x) { return false; } }
  void run(Trigger g, List<Value> args) { try { g.getAction().getRun().invoke(root, args); } catch (Throwable x) { System.out.println("  ! trigger at line " + lineOf(g.getPos()) + ": " + x); } }
  int lineOf(int pos) { int n = 1; for (int i = 0; i < pos && i < src.length(); i++) if (src.charAt(i) == '\n') n++; return n; }
  // the `when` triggers settle: each that has turned true runs, until none does (at most 20 rounds)
  void settle() { for (int round = 0; round < 20; round++) { boolean any = false;
      for (int k = 0; k < whens.size(); k++) { boolean c = cond(k); if (c && !was[k]) { was[k] = true; run(whens.get(k), List.of()); any = true; } else was[k] = c; }
      if (onChanged()) any = true;
      if (!any) return; } }
  void tick(double dt) {
    frame(dt);
    for (int k = 0; k < everys.size(); k++) if (t >= due[k]) { due[k] += step[k]; run(everys.get(k), List.of()); }
    settle();
  }
  Value at(String path) { String[] s = path.split("\\."); Value v = read(slot(s[0]));
    for (int i = 1; i < s.length; i++) v = v instanceof Obj o ? o.getFields().getOrDefault(s[i], Null.INSTANCE) : Null.INSTANCE; return v; }
  String show(Value v) { if (v instanceof Num n) { double d = n.getV(); return d == Math.rint(d) && Math.abs(d) < 1e15 ? "" + (long) d : String.format("%.3f", d); } String s = "" + v; return s.length() > 80 && System.getProperty("full") == null ? s.substring(0, 80) + "…" : s; }
  double num(String n) { Value v = at(n); return v instanceof Num m ? m.getV() : 0; }
  // the first Canvas with an onTap, walked to as press walks to a Button
  boolean tap(List<WNode> l, Env env, double x, double y) { for (WNode n : l) {
      if (n instanceof WNode.Element e) { if (e.getKind().equals("Canvas") && e.getHandlers().get("onTap") != null) { e.getHandlers().get("onTap").getRun().invoke(env, List.of(num(x), num(y))); return true; } if (tap(e.getChildren(), env, x, y)) return true; }
      else if (n instanceof WNode.If i) { if (tap(truthy(budget.eval(i.getCond(), env)) ? i.getThen() : i.getOrElse(), env, x, y)) return true; }
      else if (n instanceof WNode.Lets t) { if (tap(t.getChildren(), env.lets(t.getValues()), x, y)) return true; } } return false; }
  void recreate(double t0) {
    for (int i = 0; i < p.getGlobals().size(); i++) if (p.getGlobals().get(i) instanceof Global.State s && !s.getPersist()) write(i, budget.eval(s.getInit(), root));
    t = t0; frame(0);
    for (int k = 0; k < everys.size(); k++) due[k] = t + step[k];
    for (int k = 0; k < ons.size(); k++) { Value v = onVal(k); onWas[k] = v instanceof Null ? null : v; }
    Arrays.fill(was, false); settle();
  }
  public static void main(String[] a) throws Exception {
    Play g = new Play(); g.load(a[0]); g.t = Double.parseDouble(System.getProperty("t0", "100"));
    g.ready();
    List<String> lines = a[1].equals("-") ? new java.io.BufferedReader(new java.io.InputStreamReader(System.in)).lines().toList() : Files.readAllLines(Path.of(a[1]));
    for (String raw : lines) { String l = raw.strip(); if (l.isEmpty() || l.startsWith("#")) continue;
      String cmd = l.split("\\s+", 2)[0], arg = l.contains(" ") ? l.substring(l.indexOf(' ') + 1).strip() : "";
      switch (cmd) {
        case "set" -> { g.set(arg); g.settle(); }
        case "merge" -> { String[] q = arg.split("\\s+", 2); Value cur = g.read(g.slot(q[0]));
          Map<String, Value> m = new LinkedHashMap<>(cur instanceof Obj o ? o.getFields() : Map.of()); m.putAll(((Obj) Json.INSTANCE.parse(q[1])).getFields());
          g.write(g.slot(q[0]), new Obj(m)); g.settle(); }
        case "wait" -> { double s = Double.parseDouble(arg); for (int k = 0; k < Math.round(s * 60); k++) g.tick(1 / 60.0); }
        // the tile, then the window it opens (its screen)
        case "press" -> { if (!g.press(g.p.getRoot(), g.root, arg) && !g.press(g.p.getScreen(), g.root, arg)) System.out.println("  ! no button: " + arg); g.settle(); }
        // two taps on it before the view is drawn again, as a quick double tap on a phone can land
        case "press2" -> { g.presses = 2; boolean ok = g.press(g.p.getRoot(), g.root, arg) || g.press(g.p.getScreen(), g.root, arg); g.presses = 1; if (!ok) System.out.println("  ! no button: " + arg); g.settle(); }
        case "tapscreen" -> { String[] q = arg.split("\\s+"); if (!g.tap(g.p.getScreen(), g.root, Double.parseDouble(q[0]), Double.parseDouble(q[1]))) System.out.println("  ! no canvas to tap in the screen"); g.settle(); }
        case "tap" -> { String[] q = arg.split("\\s+"); if (!g.tap(g.p.getRoot(), g.root, Double.parseDouble(q[0]), Double.parseDouble(q[1]))) System.out.println("  ! no canvas to tap"); g.settle(); }
        case "tapd" -> { String[] q = arg.split("\\s+"); double x = g.num(q[0]) - g.num(q[1]) + (q.length > 4 ? Double.parseDouble(q[4]) : 0), y = g.num(q[2]) - g.num(q[3]) + (q.length > 5 ? Double.parseDouble(q[5]) : 0);
          if (!g.tap(g.p.getRoot(), g.root, x, y)) System.out.println("  ! no canvas to tap"); g.settle(); }
        case "print" -> { StringBuilder b = new StringBuilder(String.format("t=%.2f", g.t)); for (String n : arg.split("\\s+")) b.append("  ").append(n).append("=").append(g.show(g.at(n))); System.out.println(b); }
        case "json" -> System.out.println(Json.INSTANCE.write(g.at(arg), 4_000_000));
        case "recreate" -> g.recreate(arg.isEmpty() ? 0 : Double.parseDouble(arg));
        case "expect" -> { String[] q = arg.split("\\s+", 2); String got = g.show(g.at(q[0])); boolean ok = got.equals(q[1]); if (!ok) g.fails++; System.out.println((ok ? "  ok   " : "  FAIL ") + q[0] + " = " + got + (ok ? "" : " (wanted " + q[1] + ")")); }
        default -> System.out.println("  ? " + l);
      } }
    System.exit(g.fails > 0 ? 1 : 0);
  }
}
