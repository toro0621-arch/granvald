rm -rf mf;(GD=r ONLY='(i|r1_|r7_)' python3 spshot.py mf 1.94; GD=f_A ONLY=r3_ SOFF=-.3,-.35,-.8 python3 spshot.py mf 1.94) &
(GD=w ONLY='(w1_|w7_)' python3 spshot.py mf 1.94; GD=f_W ONLY=w3_ SOFF=-.3,-.35,-.8 python3 spshot.py mf 1.94; GD=f_W ONLY=w5_ SOFF=-.25,-.6,.2 python3 spshot.py mf 1.94; GD=f_A ONLY=r5_ SOFF=-.25,-.6,.2 python3 spshot.py mf 1.94) &
wait; echo DONE
