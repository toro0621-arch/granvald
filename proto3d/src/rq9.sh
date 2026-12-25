cd /home/claude/proto
while pgrep -f rbf.sh >/dev/null; do sleep 5; done
/tmp/bv/bin/python e4.py 5760 3180 11 m9_full.png > m9.log 2>&1; echo FIN >> m9.log
