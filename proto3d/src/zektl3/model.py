"""ゼクト・ランス。部位ごとの資料から作って、全身の資料の比率で組み立てる"""
from lib import *
import body as BD,legs as LG,arms as AR,weapon as WP
def build():
    LG.build();BD.build();AR.build();return PARTS
