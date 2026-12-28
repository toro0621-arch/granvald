"""ゼクト・シュッツェ。部位ごとの資料から作って、全身の資料の比率で組み立てる"""
from lib import *
import body as BD,legs as LG,arms as AR,head as HD
def build(cloth=False):
    LG.build();BD.build();HD.build();AR.build()
    if cloth:import cloth as CL;CL.build()
    return PARTS
