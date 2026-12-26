set -e
cd /home/claude/z/hm
for m in run walk; do echo "== $m"; python3 hrun.py $m $m.json | grep -v RIV; python3 hhit.py $m | grep -v RIV| cut -c1-220; done
cp run.json sp/r/run.json; cp walk.json sp/w/run.json
