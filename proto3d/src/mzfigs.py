import json
json.dump([dict(shot='talk',m='cal',at=(0,0,0),yaw=38),
 dict(shot='gun',m='cal',at=(0,0,0),yaw=182,a='shot',i=8),dict(shot='gun',m='zekt',at=(-1.5,46,0),yaw=8),
 dict(shot='hit',m='zekt',at=(1.2,0,0),yaw=-42,a='hit',i=2),
 dict(shot='slash',m='cal',at=(-2.6,0,0),yaw=78,a='melee',i=9),dict(shot='slash',m='zekt',at=(4.4,.6,0),yaw=-70,a='hit',i=2)],open('mz/figs.json','w'))
