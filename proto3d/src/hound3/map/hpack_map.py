"""撮った絵をマップの画像にまとめる：hpack_map.py 絵のフォルダ e1mapフォルダ srcフォルダ（ハウンドだけ書きかえる）"""
import sys,glob,json,os
D,P,S=map(os.path.abspath,sys.argv[1:4]);HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(S)
s=open('gpack.py').read();exec(open('wpack.py').read().split("meta={}")[0]);exec(s[s.index('def cutp'):s.index("for n in('cal'")])
m=open('mini.py').read();exec(m[m.index('import json'):m.index("M=json")])
M=json.load(open(P+'/meta.json'));C=M['hound']
for pat,out,W,key in(('i','hound',2400,'at'),('[wr]','hound_g',4000,'gt')):
    it=[(p.split('hound_')[-1][:-4],*cutp(p)) for p in sorted(glob.glob(f'{D}/hound_{pat}?_??.png'))];sh,at=shelf(it,W);sh.save(f'{P}/{out}.webp',quality=86,alpha_quality=90,method=4);assert set(at)==set(C[key]),set(C[key])^set(at);C[key]=at;print(out,sh.size,len(at))
for k in 'wr':C['gd'][k]=[round(v/2,4) for v in json.load(open(f'{HERE}/sp/{k}/run.json'))['dist'][:48:4]]
M['mini']['hound']=sheet(P+'/hound.webp',C['at'].items(),P+'/hound_s.webp');M['mini']['gait']['hound']=sheet(P+'/hound_g.webp',C['gt'].items(),P+'/hound_gs.webp',MW=3000)
json.dump(M,open(P+'/meta.json','w'),separators=(',',':'))
