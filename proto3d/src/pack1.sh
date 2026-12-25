cd /home/claude/proto; for t in 00 01 10 11 20 21; do cp w1_full_$t.png m9_full_$t.png; done
python3 mappack.py 9
python3 - <<'P'
import json,shutil,os
d='e2page/';o=json.load(open(d+'maps/9/map.json'));M=json.load(open(d+'meta.json'))
for k in('occ','cells','smoke','q','img','hm'): M[k]=o[k]
M['mini']['occ']=o['occs']; json.dump(M,open(d+'meta.json','w'),separators=(',',':'),ensure_ascii=False)
for f in os.listdir(d+'maps/9'):
    if f!='map.json': print(f); shutil.copy(d+'maps/9/'+f,d+f)
shutil.rmtree(d+'maps/9')
P
python3 wmpack.py 1; python3 mkpage.py
