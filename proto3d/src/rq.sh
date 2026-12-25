# 描き出しの順番待ち：eps/eN.py ができたら queue.txt に番号を足す
cd /home/claude/proto
while true; do
  n=$(head -1 queue.txt 2>/dev/null)
  if [ "$n" = end ]; then echo QEND >> rq.log; exit; fi
  if [ -z "$n" ]; then sleep 5; continue; fi
  for t in 1 2 3; do [ -s m${n}_ids.json ] || /tmp/bv/bin/python fmap.py $n 5760 3180 1 m${n}_ids.exr ids > r${n}i.log 2>&1; done
  for t in 1 2 3; do [ -f m${n}_full_21.png ] || /tmp/bv/bin/python fmap.py $n 5760 3180 11 m${n}_full.png > r${n}.log 2>&1; done
  echo "DONE $n $(date +%H:%M)" >> rq.log; sed -i 1d queue.txt
done
