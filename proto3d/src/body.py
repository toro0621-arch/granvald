"""決まった体型：カラドリウス=約9頭身・細身・盾1.22倍、ゼクト=約7.5頭身"""
from mech import *
import cal_hd,zekt_hd,slim
from anim import IDLE_C,IDLE_Z
def make(name):
    if name=='hound': import hound_hd; return hound_hd.build()
    if name=='cal': m=cal_hd.build(); slim.slim(m); m.shw=1.62; m.shs=1.22; m.kl,m.ka,m.kt,m.kh,m.kw=1.36,1.2,1.,.78,1.; I=IDLE_C; H=10.2; top=V((0,.08,1.38))
    else: m=zekt_hd.build(); slim.slim(m,1.,slim.ZK); m.shs=1.08; m.kl,m.ka,m.kt,m.kh,m.kw=1.2,1.1,1.03,.86,.98; I=IDLE_Z; H=9.95; top=V((0,0,1.3))
    m.pose(I,yaw=0); C.view_layer.update(); t=(m.out['head']@top).z; h=t-(m.out['head']@V((0,-.7,-.42 if name=='cal' else -.33))).z; m.sc=H/t; print('頭身',name,round(t/h,2)); return m
