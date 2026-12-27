"""マップのページで、オットーに「アイゼンハーゲル」、クラーラに「シュテルンレーゲン」を足す。 python3 addduobt.py <マップのhtml>"""
import sys
p=sys.argv[1];s=open(p).read()
if 'アイゼンハーゲル' in s:print('済み',p);sys.exit()
a="graywolf:[{n:'大鉈'";assert s.count(a)==1
s=s.replace(a,"otto:[{n:'バトルアックス',w:'melee',p:1300,r:[1,1]},{n:'ライフル',w:'shot',p:1400,r:[1,3]},{n:'アイゼンハーゲル',w:'cross',p:2200,r:[2,4]}],cla:[{n:'マシンガン',w:'mg',p:1200,r:[1,2]},{n:'キャノン',w:'shot',p:1700,r:[2,5]},{n:'シュテルンレーゲン',w:'cross',p:2700,r:[3,5]}],"+a);open(p,'w').write(s);print('OK',p)
