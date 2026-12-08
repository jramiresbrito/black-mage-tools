// java Pals <widget.owl> : the engine's own hero palettes, for every class, outfit and boots, as JSON
import dev.omalauncher.widgets.lang.*; import java.util.*; import java.nio.file.*;
public class Pals extends Same {
  static String json(Value v){ StringBuilder b=new StringBuilder("{"); for(var e:((Obj)v).getFields().entrySet()){ if(b.length()>1) b.append(','); String s=e.getValue().toString(); b.append('"').append(e.getKey()).append("\":\"").append(s.replace("#","").toLowerCase()).append('"'); } return b.append('}').toString(); }
  Value let(String n){ for(int i=0;i<cell.length;i++) if(p.getGlobals().get(i).getName().equals(n)){ Arrays.fill(fresh,false); changed.set(0,cell.length); return read(i);} throw new RuntimeException(n); }
  public static void main(String[] a) throws Exception{ String[][] C={{"mage","black white red sage","default crimson forest violet night"},{"archer","archer ranger scout warden","default autumn snow shadow"},{"druid","druid shaman caller elder","default dusk birch ember"},{"knight","knight kn-dark kn-gold","default kn-azure kn-emerald kn-violet"}};
    StringBuilder o=new StringBuilder("{"); Path tmp=Files.createTempFile("pal",".json");
    for(String[] c:C) for(String j:c[1].split(" ")) for(String r:c[2].split(" ")) for(int b=0;b<(c[0].equals("mage")?2:1);b++){ Files.writeString(tmp,"{\"cls\":\""+c[0]+"\",\"job\":\""+j+"\",\"robe\":\""+r+"\",\"owned\":["+(b==1?"\"boots\"":"")+"]}"); Pals x=new Pals(); x.load(a[0],tmp.toString()); x.now=100; boolean k=c[0].equals("knight"); String key=j+"/"+r+"/"+b;
      if(o.length()>1) o.append(",\n"); o.append('"').append(key).append("\":").append(json(x.let(k?"hdPal":"chPal"))).append(",\n\"").append(key).append("/shut\":").append(json(x.let(k?"hdShut":"chShut"))); }
    Files.delete(tmp); System.out.println(o.append("}")); }
}
