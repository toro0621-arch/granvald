(cd /home/claude/z/em; rm -rf f; GD=r SKIP=w python3 vshot.py f 1.70; GD=w ONLY=w python3 vshot.py f 1.70) &
(cd /home/claude/z/am; rm -rf f?; for w in 0 1 2 3; do WHO=$w GD=r SKIP=w python3 vshot.py f$w 1.60; WHO=$w GD=w ONLY=w python3 vshot.py f$w 1.60; done) &
wait; echo ALLDONE
