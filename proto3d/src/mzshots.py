import json
L=lambda d,h:36*d/h
S={'talk':dict(base=(13.2,-15,0),cam=(-1.5,-26,2.6),look=(-1.2,0,6.6),lens=L(26,15.5)),
 'gun':dict(base=(13.2,-26,0),cam=(6.5,-17,8.2),look=(1.2,20,5.2),lens=30),
 'hit':dict(base=(4.5,-6,0),cam=(2.5,-24,2.4),look=(1.0,0,6.3),lens=L(24,14.5)),
 'slash':dict(base=(15,-17,0),cam=(0,-30,3.0),look=(0,0,6.6),lens=L(30,20))}
json.dump(S,open('mz/shots.json','w'))
