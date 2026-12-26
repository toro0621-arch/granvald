"""グラウヴォルフ（傭兵の大将機）。部位ごとの資料から作って、全身の資料の比率で組み立てる"""
from lib import *
import body as BD,legs as LG,arms as AR
def build():
    LG.build();BD.ZB=LG.HP.z+(1306-BD.WU-690)*BD.S;BD.C0=BD.Q(0,567,690);BD.build();AR.build(BD.Q(0,530,608).z);return PARTS
