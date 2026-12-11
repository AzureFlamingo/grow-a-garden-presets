#!/bin/sh
set -eu
test -s presets.txt
grep -q . presets.txt
# k5kp-d0b1
