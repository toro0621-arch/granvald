"""ゴルム改（盗賊の頭目機）。部位ごとの資料から作って、全身の資料の比率で組み立てる"""
from lib import *
import body as BD,legs as LG,arms as AR,weapons as WP
MT={}
def build():
    BD.build()
    with both():LG.leg()
    c,W,B=AR.build();WP.hammer(c,W,B);WP.cannon();MT.update(WP.mount());return PARTS
