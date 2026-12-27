"""マップのページで、ブルーノに必殺技「ドタマかち割り」を足す。 python3 addbrunobt.py <マップのhtml>"""
import sys
p=sys.argv[1];s=open(p).read()
if 'ドタマかち割り' in s:print('済み',p);sys.exit()
a="graywolf:[{n:'大鉈'";assert s.count(a)==1
s=s.replace(a,"bru:[{n:'バトルアックス',w:'melee',p:1300,r:[1,1]},{n:'ライフル',w:'shot',p:1400,r:[1,3]},{n:'ドタマかち割り',w:'cross',p:2400,r:[1,1]}],"+a);open(p,'w').write(s);print('OK',p)
