#!/bin/bash
# Builds versions of the game from the patches, in work/<version>/, and checks that each comes out as it was released.
# usage: build.sh 9.0 | 9.0.2 | 9.0.4 | 9.0.5        9.0 and 9.0.2 take a few minutes. Needs Python with Pillow.
case "$1" in 9.0|9.0.2|9.0.4|9.0.5) ;; *) sed -n 2,3p "$0"; exit 1;; esac
cd "$(dirname "$0")" && mkdir -p work/$1/shots && cp art/*.py art/*.json patches/*.py versions/* work/$1/ && cd work/$1 || exit 1
run(){ python3 "$@" > log.txt 2>&1 || { echo "failed: $*"; tail -5 log.txt; exit 1; }; }
case "$1" in
9.0) for p in p3[0-9]_*.py p4[0-9]_*.py p5[0-9]_*.py p60_*.py p61_*.py; do run $p; done; f=w90.owl;;
9.0.2) for p in p62_fast p63_quiver p64_fps; do run $p.py; done; mv w902.owl a.owl
  run p68_scene.py a.owl b.owl; run p69_lean.py b.owl c.owl; run p70_heroes.py c.owl d.owl check; run p71_small.py d.owl e.owl w901.owl
  run p72_v902.py e.owl f.owl; run p73_flat.py f.owl g.owl; run p66_local.py g.owl w902.owl; f=w902.owl;;
9.0.4) run p74_v904.py w903.owl w904.owl; f=w904.owl;;
9.0.5) run p74_v904.py w903.owl w904.owl; run p75_bow.py w904.owl 1; run p76_staff.py 1 2; run p77_face.py 2 3; run p78_pet.py 3 4
  run p79b_stars.py 4 5; run p79_v905.py 5 6; run p80_small.py 6 7; run p81_stargazer.py 7 8; run p82_flash.py 8 w905.owl; f=w905.owl;;
esac
grep " $f\$" SHA256SUMS | sha256sum -c
