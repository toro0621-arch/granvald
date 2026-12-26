"""ハウンド（盗賊の改造作業機）。部位ごとの資料から作って、関節の位置で組み立てる"""
from lib import *
import body as BD,legs as LG,arms as AR
DRILL=[None,None]
def build():
    BD.allbody()
    with both():LG.leg()
    AR.shoulder(1);AR.shoulder(-1);AR.foreL();DRILL[:]=AR.foreR();return PARTS
def clash(a,b):
    A_=[o for o in PARTS if o['bone']==a];B_=[o for o in PARTS if o['bone']==b];n=0
    for x in A_:
        t=bvh(x)
        for y in B_:n+=len(t.overlap(bvh(y)))
    return n
