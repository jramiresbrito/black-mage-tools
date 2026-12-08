#!/bin/bash
# rs.sh <name> '<D>' [state json]... : write the dev widget with D, then set non-persisted states, then render
set -e
cd "$(dirname "$0")"; mkdir -p shots
name=$1; d=$2; shift 2
python3 - "$d" <<'PY'
import sys
s=open('widget.owl').read()
s=s.replace('  let D = {}\n','  let D = '+sys.argv[1]+'\n').replace('  state D = {}\n','  let D = '+sys.argv[1]+'\n')
s=s.replace('  let sv = D.shot ?? shot', '  let sv = D.bshot != null ? {at: T - (T % D.bshot.every) + 0.01, tx: bossCX, ty: bossCY, crit: D.bshot.crit ?? false, el: D.bshot.el} : D.shot ?? shot')
s=s.replace('          for it in shop {', '          for it in shop.drop(D.shopFrom ?? 0) {')
open(__import__('os').path.expanduser('~/.config/omalauncher/widgets/black-mage-dev.owl'),'w').write(s)
PY
F=~/.config/omalauncher/widgets/black-mage-dev.owl
if [ $# -gt 0 ]; then
  sleep 1.2
  while [ $# -gt 1 ]; do owl-send $F set "$1" "$2" >/dev/null; shift 2; done
  sleep 0.4
fi
out=$(timeout 100 owl-check $F 2>&1); echo "$out" | grep -q ": compiles" || { echo "$out" | head; exit 1; }
cp ~/.config/omalauncher/widgets/.preview/black-mage-dev.owl.png shots/$name.png
cp ~/.config/omalauncher/widgets/.preview/black-mage-dev.owl.screen.png shots/$name.screen.png 2>/dev/null || true
