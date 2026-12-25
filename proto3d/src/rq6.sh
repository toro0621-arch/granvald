cd /home/claude/proto; B=/tmp/bv/bin/python; mkdir -p f6
one(){ n=$1
 if [ $n = 1 ]; then P=e6.py; A=""; else P=fmap6.py; A=$n; fi
 [ -f f6/${n}_ids.ok ] || { $B $P $A 5760 3180 11 f6/${n}_ids.exr $([ $n = 1 ] && echo id || echo ids) > f6/${n}i.log 2>&1 && touch f6/${n}_ids.ok; }
 for t in 1 2 3; do [ -f f6/${n}_full_21.png ] || $B $P $A 5760 3180 11 f6/${n}_full.png > f6/${n}.log 2>&1; done
 [ $n = 1 ] && { [ -f f6/wm1.png ] || $B e6.py 2880 1590 11 f6/wm1.png wm > f6/1m.log 2>&1; }
 if [ $n = 3 ] || [ $n = 8 ]; then [ -f f6/b$n.ok ] || { $B fboat6.py $n 5760 3180 11 x.png boats > f6/b$n.log 2>&1 && touch f6/b$n.ok; }; fi
 touch f6/$n.done; }
for n in ${@:-1 2 3 4 5 6 7 8}; do [ -f f6/$n.done ] || one $n; done
