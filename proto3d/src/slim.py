"""体の太さを、骨ごとに高さに応じて変える（デザインはそのまま、体型だけ変える）"""
import bpy
from mathutils import Vector as V
def cur(t,z):   # t=[(z,倍率x,倍率y)] z は小さい順
    if z<=t[0][0]: return t[0][1:]
    for a,b in zip(t,t[1:]):
        if z<=b[0]: q=(z-a[0])/(b[0]-a[0]); q=q*q*(3-2*q); return tuple(a[i]+(b[i]-a[i])*q for i in(1,2))
    return t[-1][1:]
SH={
 'tor':[(-.1,.62,.72),(.55,.62,.74),(1.15,.90,.92),(1.7,1.02,.95),(2.5,.92,.88)],
 'hip':[(-1.3,.74,.88),(.0,.74,.88),(.5,.72,.82)],
 'sk': [(-1.3,.80,.92),(.2,.74,.86)],
 'th': [(-1.9,.86,.86),(-1.35,1.24,1.18),(-.8,1.18,1.16),(-.2,.86,.90),(.2,.78,.82)],
 'sh': [(-2.05,.54,.56),(-1.5,.60,.64),(-.85,.88,.96),(-.35,.90,.92),(.1,.92,.92),(.8,.80,.86)],
 'ua': [(-1.5,.74,.74),(0,.80,.80)],
 'fa': [(-1.6,.80,.80),(-1.1,.94,.92),(-.4,.84,.84),(.2,.80,.80)],
 'hn': [(-1,.82,.82),(1,.82,.82)],
 'ft': [(-.7,.80,1.12),(-.3,.74,1.02),(.3,.66,.72)],
}
SZ={'sk':.86,'hip':.88}
def slim(s,k=1.):
    seen=set()
    for ob in s.parts:
        b=ob.parent.name.split('_',1)[1]; key=b if b in SH else b[:2]
        if key not in SH or ob.data.name in seen: continue
        seen.add(ob.data.name); m=ob.matrix_basis.copy(); mi=m.inverted(); zs=SZ.get(key,1.)
        for v in ob.data.vertices:
            p=m@v.co; fx,fy=cur(SH[key],p.z); p=V((p.x*(1+(fx-1)*k),p.y*(1+(fy-1)*k),p.z*(1+(zs-1)*k) if p.z<0 else p.z)); v.co=mi@p
        ob.data.update()
