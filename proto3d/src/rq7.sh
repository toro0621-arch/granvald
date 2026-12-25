cd /home/claude/proto; B=/tmp/bv/bin/python
[ -f f6/fl1.png ] || FLM=1 $B e6.py 5760 3180 11 f6/fl1.png flm > f6/fl1.log 2>&1
for n in 2 3 4; do [ -f f6/fl$n.png ] || FLM=1 $B fmap6.py $n 5760 3180 11 f6/fl$n.png flm > f6/fl$n.log 2>&1; done
bash rq6.sh 5 6 7 8
