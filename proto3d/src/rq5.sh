# なだらか版の本番：途中で止まっても、できた絵は残して続きから
cd /home/claude/proto
for n in 2 3 4 5 6 7 8; do
  for t in 1 2 3; do [ -s n${n}_ids.json ] || /tmp/bv/bin/python fmap5.py $n 5760 3180 11 n${n}_ids.exr ids > q${n}i.log 2>&1; done
  for t in 1 2 3; do [ -f n${n}_full_21.png ] || /tmp/bv/bin/python fmap5.py $n 5760 3180 11 n${n}_full.png > q${n}.log 2>&1; done
  echo "DONE $n $(date +%H:%M)" >> rq5.log
done
echo QEND >> rq5.log
