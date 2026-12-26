"""撮った絵をマップの画像にまとめる：sppack.py 絵のフォルダ e1mapフォルダ srcフォルダ（ほかの機体の情報はさわらない）"""
import sys,glob,json,os
D,P,S=map(os.path.abspath,sys.argv[1:4]);os.chdir(S)
s=open('gpack.py').read();exec(open('wpack.py').read().split("meta={}")[0]);exec(s[s.index('def cutp'):s.index("for n in('cal'")])
m=open('mini.py').read();exec(m[m.index('import json'):m.index('FOE=')])
M=json.load(open(P+'/meta.json'));C=M['cal']
for pat,out,W,key in(('i','cal',2400,'at'),('[wr]','cal_g',4000,'gt')):
    it=[(p.split('cal_')[-1][:-4],*cutp(p)) for p in sorted(glob.glob(f'{D}/cal_{pat}?_??.png'))];sh,at=shelf(it,W);sh.save(f'{P}/{out}.webp',quality=86,alpha_quality=90,method=4);assert set(at)==set(C[key]);C[key]=at;print(out,sh.size,len(at))
for k,st in(('w',4),('r',2)):
    d=json.load(open(f'/home/claude/cal3d/sp/{k}/run.json'))['dist'];C['gd'][k]=[round(v/2,4) for v in d[:48:st]]
C['run']=[2,840]
M['mini']['cal']=sheet(P+'/cal.webp',C['at'].items(),P+'/cal_s.webp');M['mini']['gait']['cal']=sheet(P+'/cal_g.webp',C['gt'].items(),P+'/cal_gs.webp',MW=3000)
json.dump(M,open(P+'/meta.json','w'),separators=(',',':'))
