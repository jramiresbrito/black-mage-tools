// Plays the real game from a script, as the launcher would: every frame its `every frame` triggers, its `every Ns`
// triggers when due, and each `when` trigger on its rising edge. For checking a rule, a boss or a debug tool
// without the phone. java -cp ... Play <widget.owl> <script>   (the script: a file, or - for stdin)
//
//   set {"cls": "mage", "xp": 1500}       states, as JSON (paths not allowed: give the whole value)
//   merge adv {"hp": 3, "mtx": 900}       only those fields of an object state change
//   wait 2.5                              seconds of play, at 60 frames a second
//   press call a rainbow                  taps the first Button whose source mentions the text (str.dbgRainbow…)
//   print xp level foe.kind adv.hp        values, dotted paths into objects
//   json adv                              a value as JSON, whole (to stage it in a picture: owl-send … set D {"adv": …})
//   expect level 16                       fails (exit 1) unless the value prints as that
//   (values longer than 80 characters are cut, unless run with -Dfull=1)
//   # a comment
import dev.omalauncher.widgets.lang.*; import java.nio.file.*; import java.util.*;
public class Play extends Motion {
  List<Trigger> whens = new ArrayList<>(), everys = new ArrayList<>(); boolean[] was; double[] due, step; int fails;
  void ready() {
    for (Trigger g : p.getTriggers()) { if (g.getKind() == TriggerKind.WHEN) whens.add(g); else if (g.getKind() == TriggerKind.EVERY) everys.add(g); }
    was = new boolean[whens.size()]; due = new double[everys.size()]; step = new double[everys.size()];
    for (int k = 0; k < everys.size(); k++) { step[k] = ((Num) budget.eval(everys.get(k).getExpr(), root)).getV(); due[k] = t + step[k]; }
    for (int k = 0; k < whens.size(); k++) was[k] = cond(k);
  }
  // -Dw=465 -Dh=320: the tile's size in dp, as the launcher gives it (tileWidth, tileHeight), to match a picture
  @Override public Value tile(String n) { String l = n.toLowerCase(), v = l.endsWith("width") ? System.getProperty("w") : l.endsWith("height") ? System.getProperty("h") : null;
    return v != null ? Json.INSTANCE.parse(v) : super.tile(n); }
  boolean cond(int k) { try { return truthy(budget.eval(whens.get(k).getExpr(), root)); } catch (Throwable x) { return false; } }
  void run(Trigger g, List<Value> args) { try { g.getAction().getRun().invoke(root, args); } catch (Throwable x) { System.out.println("  ! trigger at line " + lineOf(g.getPos()) + ": " + x); } }
  int lineOf(int pos) { int n = 1; for (int i = 0; i < pos && i < src.length(); i++) if (src.charAt(i) == '\n') n++; return n; }
  // the `when` triggers settle: each that has turned true runs, until none does (at most 20 rounds)
  void settle() { for (int round = 0; round < 20; round++) { boolean any = false;
      for (int k = 0; k < whens.size(); k++) { boolean c = cond(k); if (c && !was[k]) { was[k] = true; run(whens.get(k), List.of()); any = true; } else was[k] = c; }
      if (!any) return; } }
  void tick(double dt) {
    frame(dt);
    for (int k = 0; k < everys.size(); k++) if (t >= due[k]) { due[k] += step[k]; run(everys.get(k), List.of()); }
    settle();
  }
  Value at(String path) { String[] s = path.split("\\."); Value v = read(slot(s[0]));
    for (int i = 1; i < s.length; i++) v = v instanceof Obj o ? o.getFields().getOrDefault(s[i], Null.INSTANCE) : Null.INSTANCE; return v; }
  String show(Value v) { if (v instanceof Num n) { double d = n.getV(); return d == Math.rint(d) && Math.abs(d) < 1e15 ? "" + (long) d : String.format("%.3f", d); } String s = "" + v; return s.length() > 80 && System.getProperty("full") == null ? s.substring(0, 80) + "…" : s; }
  public static void main(String[] a) throws Exception {
    Play g = new Play(); g.load(a[0]); g.t = 100;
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
        case "print" -> { StringBuilder b = new StringBuilder(String.format("t=%.2f", g.t)); for (String n : arg.split("\\s+")) b.append("  ").append(n).append("=").append(g.show(g.at(n))); System.out.println(b); }
        case "json" -> System.out.println(Json.INSTANCE.write(g.at(arg), 4_000_000));
        case "expect" -> { String[] q = arg.split("\\s+", 2); String got = g.show(g.at(q[0])); boolean ok = got.equals(q[1]); if (!ok) g.fails++; System.out.println((ok ? "  ok   " : "  FAIL ") + q[0] + " = " + got + (ok ? "" : " (wanted " + q[1] + ")")); }
        default -> System.out.println("  ? " + l);
      } }
    System.exit(g.fails > 0 ? 1 : 0);
  }
}
