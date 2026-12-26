"""撮った絵をマップの画像にまとめる：mappack.py 絵のフォルダ e1mapフォルダ srcフォルダ（整備車両だけ書きかえる）"""
import sys,glob,json,os
D,P,S=map(os.path.abspath,sys.argv[1:4]);os.chdir(S)
s=open('gpack.py').read();exec(open('wpack.py').read().split("meta={}")[0]);exec(s[s.index('def cutp'):s.index("for n in('cal'")])
m=open('mini.py').read();exec(m[m.index('import json'):m.index('FOE=')])
C=dict(org=[8.75,13.015037328004837])      # 大きさの基準はほかの新しい機体と同じ
it=[(p.split('truck_')[-1][:-4],*cutp(p)) for p in sorted(glob.glob(f'{D}/truck_*.png'))];sh,at=shelf(it,3000);sh.save(f'{P}/truck2.webp',quality=88,alpha_quality=90,method=4);C['at']=at
C['mini']=sheet(P+'/truck2.webp',at.items(),P+'/truck2_s.webp');json.dump(C,open(P+'/truck.json','w'),separators=(',',':'));print(sh.size,len(at))
