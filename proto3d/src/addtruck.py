"""マップの整備車両の走り：発進の沈みこみ → 加速 → 減速 → 停車のゆれ。音はエンジンとブレーキ（足音は鳴らさない）。 python addtruck.py ../pages/e1map/index.html"""
import sys
p=sys.argv[1];s=open(p).read()
def r(a,b):
    global s;assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
r("<script>{","<script src=\"drive.js\"></script>\n<script>{")      # 走りの中身は pages/e1map/drive.js
r(" for(const n of path){if(u.d!=n.d){await turn(u,n.d);await sleep(40);}"," if(u.k=='truck'){await TRUCK({get snd(){return snd},get AC(){return AC},turn,sleep,wx,wy,cells,key,hAt,flat,dust,leaves,TY})(u,path);u.busy=false;u.follow=false;calc();say(here(u)+'にいます。次に進むマスをタップするか、向きを変えられます。');return;}\n for(const n of path){if(u.d!=n.d){await turn(u,n.d);await sleep(40);}")
r("[fetch('meta.json').then(r=>r.json()).then(j=>{M=j;","[Promise.all(['meta.json','truck.json'].map(u=>fetch(u).then(r=>r.json()))).then(([j,tk])=>{j.truck=tk;j.mini.truck=tk.mini;M=j;")      # 整備車両の絵の位置は truck.json
r("truck:'truck.webp'","truck:'truck2.webp'");r("truck_s:'truck_s.webp'","truck_s:'truck2_s.webp'")
r("function say(t){","function say(t){if(U[sel].k=='truck')t=t.replace('歩きます','走ります');")
r("u.fr='i'+u.d+(u.d%2?","u.fr='i'+u.d+(u.d%2&&u.k!='truck'?")      # 車両は息をしない
open(p,'w').write(s)
