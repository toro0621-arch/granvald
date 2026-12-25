cd /home/claude/proto
B=/tmp/bv/bin/python
[ -f wm1.png ] || $B e4w.py 2880 1590 11 wm1.png wm > qw1m.log 2>&1
[ -f wm3.png ] || $B fmapw.py 3 2880 1590 11 wm3.png wm > qw3m.log 2>&1
[ -f wm8.png ] || $B fmapw.py 8 2880 1590 11 wm8.png wm > qw8m.log 2>&1
for t in 00 10 20 21; do [ -f w1_full_$t.png ] || cp m9_full_$t.png w1_full_$t.png; done
for t in 1 2; do [ -f w1_full_01.png ] && [ -f w1_full_11.png ] || $B e4w.py 5760 3180 11 w1_full.png > qw1.log 2>&1; done; echo "DONE 1" >> rqw.log
[ -f w3_ids.done ] || { $B fmapw.py 3 5760 3180 11 n3_ids.exr ids > qw3i.log 2>&1 && touch w3_ids.done; }
for t in 1 2; do [ -f w3_full_21.png ] || $B fmapw.py 3 5760 3180 11 w3_full.png > qw3.log 2>&1; done; echo "DONE 3" >> rqw.log
for t in 1 2; do [ -f w8_full_21.png ] || $B fmapw.py 8 5760 3180 11 w8_full.png > qw8.log 2>&1; done; echo "DONE 8" >> rqw.log
