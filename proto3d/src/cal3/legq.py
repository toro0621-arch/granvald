"""立ち姿の脚を真っすぐに戻す回転（ページの点検用）"""
import sys,json;sys.argv=['x'];from run import *
Y=lambda a:Rz(-14)@V((1,0,0))
Ft=fl(J['thigh_R'],J['shin_R'],Rz(-20)@V((1,0,0)));Fs=fl(J['shin_R'],J['foot_R'],Rz(-20)@V((1,0,0)))
Wt=Ft.inverted();Ws=Fs.inverted();Wf=Rz(27)
Qn=lambda m:(lambda q:[q.x,q.z,-q.y,q.w])(m.to_quaternion())
json.dump({'thigh_R':Qn(Wt),'shin_R':Qn(Wt.inverted()@Ws),'foot_R':Qn(Ws.inverted()@Wf)},open('legq.json','w'))
