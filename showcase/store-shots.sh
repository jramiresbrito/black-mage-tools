#!/bin/bash
# Draws the store's pictures of black-mage in every Omarchy theme, then restores style.toml.
f=~/.config/omalauncher/widgets/bm-store.owl
P=~/.config/omalauncher/widgets/.preview
S=~/.config/omalauncher/style/style.toml
O=./store; rm -rf $O; mkdir -p $O
cp $S ./style.toml.bak
trap 'cp ./style.toml.bak $S' EXIT
tabs=(omen status quest shop)
for th in $(ls ~/.local/share/omarchy/themes); do
  python3 - "$th" <<'PY'
import sys,os
p='style.toml.bak'; s=open(p).read()
s=s.replace('version = 1\n','version = 1\ntheme = "%s"\n'%sys.argv[1],1)
open(os.path.expanduser('~/.config/omalauncher/style/style.toml'),'w').write(s)
PY
  sleep 2
  for i in 0 1 2 3; do
    owl-send $f set tab "\"${tabs[$i]}\""; sleep 1
    timeout 150 owl-check $f >/dev/null 2>&1
    [ $i = 0 ] && cp $P/bm-store.owl.png $O/$th.tile.png
    cp $P/bm-store.owl.screen.png $O/$th.$((i+2)).png
  done
  echo "$th done"
done
