"""アイゼンヴァハト。部位ごとの資料から作って、全身の資料の比率で組み立てる"""
from lib import *
import body as BD,legs as LG,arms as AR,weapon as WP,head as HD,pose as PO
def build(state='rest'):
    LG.build();BD.build();HD.build();AR.build();PO.setup(AR.PV);PO.bracket()
    if state:PO.apply(state)
    return PARTS
