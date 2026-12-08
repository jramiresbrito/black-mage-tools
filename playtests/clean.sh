#!/bin/bash
# takes the preview tile off the phone; the launcher then drops its page
D=~/.config/omalauncher
rm -f $D/widgets/black-mage-dev.owl $D/widgets/black-mage-test.owl
sleep 6
rm -f $D/widgets/.preview/black-mage-dev* $D/widgets/.preview/black-mage-test* $D/widgets/.errors/black-mage-dev* $D/widgets/.errors/black-mage-test* $D/home/layout.toml.new
ls $D/widgets | grep -E 'black-mage-(dev|test)'; grep -nE 'black-mage-(dev|test)' $D/home/layout.toml
true
