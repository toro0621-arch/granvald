cd /home/claude/proto
for n in 3 8; do /tmp/bv/bin/python fboat.py $n 5760 3180 11 x.png boats > qb$n.log 2>&1; done; echo DONE > rqb.done
