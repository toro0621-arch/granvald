"""戦闘ページに声を入れる。使い方: python3 addvoice.py <battle2/index.html> <voice/lines.json>
戦闘ページを作り直したら、いちばん最後（addlight.py のあと）に実行する。二重にはかからない"""
import sys,re,json,hashlib,os,glob
p,l=sys.argv[1:3]; s=open(p).read()
if '/*voice*/' in s: sys.exit('済み')
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
v=hashlib.md5(b''.join(open(f,'rb').read() for f in sorted(glob.glob(os.path.dirname(l)+'/*.dat')))).hexdigest()[:6]
D=json.load(open(l))
# 技名は、画面では正しい字で出す（台本の「、」とひらがなは、声を作るときの間と読みのため）
for i,t in {'ern_x1':'ファルケンシュトース！','bru_x3':'ドライシュラーク！','ott_x2':'アイゼンハーゲル！','cla_x1':'シュテルンレーゲン！','leo_x1':'ランスチャージ！','leo_x2':'シュトゥルムランツェ！','ger_x1':'狼牙断ち！','nin_x1':'一点狙撃！','die_x1':'鉄壁の構えぇっ！','joh_x1':'名誉の突撃ぃっ！'}.items(): c,k=i.split('_'); D['L'][c][k][0]=t
D['L']['ern'].pop('x1_b',None)
J=json.dumps(D,ensure_ascii=False,separators=(',',':'))
JS='''/*voice*/// ---- 声：人ごとに1つにまとめた voice/<人>.dat を、戦う2人の分だけ読む。番号は bt_<人>_<場面><連番>（a近づく s撃つ p必殺技の前 x叫び h受けた b大きく受けた dよけた k倒した lやられた）、組み合わせは vs_<相手> ----
const VD='''+J+''',VB={},VP={},VU=[],SEEN=new Set(),LASTV={};let VS=null,VE=0,VG=null,vq=null,vdone=0,BV={},SEG=null,MST=null;
function vload(c){if(!c||!VD.L[c])return Promise.resolve();const i=VU.indexOf(c);if(i>=0)VU.splice(i,1);VU.push(c);while(VU.length>4){const x=VU.shift();delete VB[x];delete VP[x];}
 return VP[c]??=fetch('voice/'+c+'.dat?v='''+v+"""').then(q=>{if(!q.ok)throw 0;return q.arrayBuffer();}).then(async b=>{const n=new DataView(b).getUint32(0,true),H=JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,n))),O=new(window.OfflineAudioContext||window.webkitOfflineAudioContext)(1,1,44100),B={};VB[c]=B;await Promise.all(Object.entries(H).map(([k,[o,l]])=>new Promise(r=>O.decodeAudioData(b.slice(4+n+o,4+n+o+l),q=>{B[k]=q;r();},()=>r()))));}).catch(()=>{delete VP[c];});}
const vcode=u=>u&&VD.who[u.who],vrem=()=>AC&&VS?Math.max(0,VE-AC.currentTime):0;
function vstop(t=.07){vq=null;if(VS){const r=vrem();if(r>.25)(window.__vcut??=[]).push([(window.__voice||[]).slice(-2).map(x=>x[0]).join('>'),+r.toFixed(2)]);try{VG.gain.setTargetAtTime(0,AC.currentTime,t/3);VS.stop(AC.currentTime+t*1.5);}catch(e){}VS=null;}duck(0);}
// 声のあいだは、効果音を少し下げる
function duck(on){if(SEG&&AC){const t=AC.currentTime;SEG.gain.cancelScheduledValues(t);SEG.gain.setTargetAtTime(on?.6:1.25,t,on?.03:.12);}}
function vplay(u,L){if(!L||L.pl||!snd||!AC||rate>base)return;L.pl=1;const B=VB[vcode(u)];let k=L.k;if(k=='x1'&&B?.x1_b&&Math.random()<.5)k='x1_b';const b=B?.[k];(window.__voice??=[]).push([vcode(u)+'_'+L.k,!!b]);if(!b)return;const q=vq;vstop();vq=q;out();const s=AC.createBufferSource(),g=AC.createGain();s.buffer=b;g.gain.value=1.75;s.connect(g).connect(MST);s.start();VS=s;VG=g;VE=AC.currentTime+b.duration;duck(1);s.onended=()=>{if(VS==s){VS=null;duck(0);}};}
// 場面のセリフを1つ選ぶ：声のないセリフ（★）は、同じ場面に声のあるものがあれば選ばない。前と同じものは続けない
const VNO={ger_a1:u=>AL.who=='エルンスト',leo_a3:u=>u.k=='lance'};
function V(u,g){const c=vcode(u),Q=VD.L[c];if(!Q)return null;let K=Object.keys(Q).filter(k=>k.replace(/\\d+$/,'')==g&&/\\d$/.test(k)&&(!VNO[c+'_'+k]||VNO[c+'_'+k](u)));if(!K.length)return null;const on=K.filter(k=>Q[k][1]);if(on.length)K=on;if(K.length>1)K=K.filter(k=>k!=LASTV[c+g]);const k=pick(K);LASTV[c+g]=k;return{k,t:Q[k][0]};}
const VL_=(u,k)=>{const q=VD.L[vcode(u)]?.[k];return q?{k,t:q[0]}:null;};
// 攻撃のセリフ：特別な相手なら掛け合い（初めての相手は必ず、2回目からはときどき。敵は、味方に言われたときだけ返す）
function vatk(u,g){if(u.vp){const p=u.vp;u.vp=null;return p;}const o=u==AL?FO:AL,q=VL_(u,'vs_'+vcode(o)),id=vcode(u)+vcode(o);if(q&&vcode(o)!='far'){if(u==AL&&!BV.a&&(!SEEN.has(id)||Math.random()<.35)){SEEN.add(id);BV.a=1;return q;}if(u==FO&&BV.a&&!BV.f){BV.f=1;return q;}}return V(u,g)||V(u,g=='a'?'s':'a');}
function vset(u){if(u.vc||!vcode(u))return;u.vc=1;u.ln={get melee(){return vatk(u,'a');},get shot(){return vatk(u,'s');},get mg(){return vatk(u,u.k=='cannon'?'a':'s');},get cross(){return vatk(u,'p');}};}
// 必殺技：カットインで前のひとこと、決めの瞬間に叫び
function vcut(a){a.vp=null;const L=V(a,'p')||V(a,'a');say=null;$('msg').classList.remove('on');if(L){vplay(a,L);a.vp=L;}}
function shout(a,n,w=.35){const L=VL_(a,'x'+n);if(!L)return;L.au=1;if(vrem()>0&&vrem()<w)vq={u:a,L};else talk(a,L);}
// 受けた側の声。攻めた側がしゃべり終わってから
function vreact(d,g){if(vdone||!vcode(d))return;vdone=1;const a=d==AL?FO:AL,L=(vcode(a)=='far'&&VL_(d,'vs_far'))||V(d,g)||(g=='b'?V(d,'h'):null);if(L){L.au=1;vq={u:d,L};}}
const vhurt=(d,t)=>{if(d.hp>0)vreact(d,t>=d.max*.38||d.hp<d.max*.3?'b':'h');};
function vtick(){if(vq&&vrem()<=.02){const{u,L}=vq;vq=null;talk(u,L);}if(say?.au&&say.t>say.line.length/26+.35&&vrem()<=0)talk();}
const vtail=async m=>{const t=performance.now();while((vq||vrem()>.12)&&rate==base&&snd&&performance.now()-t<m*1000)await new Promise(r=>setTimeout(r,30));};
"""
r('let say=null;const talk=(u,line)=>{say=null;if(!u){',JS+"let say=null;const talk=(u,line)=>{let au=0;if(!u&&say&&vrem()>.15){say.au=1;return;}if(line&&line.t!==undefined){vplay(u,line);au=line.au;line=line.t;}say=null;if(!u){")
r("say={line,t:-.15};};","say={line,t:au?.12:-.15,au};};")
# 音の出口：効果音と声をいっしょに、最後の1段へ
r("c.connect(a);a.connect(AC.destination);BUS=c;}","SEG=a;MST=AC.createDynamicsCompressor();MST.threshold.value=-3;MST.knee.value=2;MST.ratio.value=16;MST.attack.value=.002;MST.release.value=.1;MST.connect(AC.destination);c.connect(a);a.connect(MST);BUS=c;}")
r("async function cutin(a,name){","async function cutin(a,name){vcut(a);")
r("async function evade(d,shot){","async function evade(d,shot){vreact(d,'d');"); r("const evadeEnd=async d=>{","const evadeEnd=async d=>{vreact(d,'d');")
r("d.hp=Math.max(0,d.hp-dmg);const off=","d.hp=Math.max(0,d.hp-dmg);vhurt(d,total);const off=")
r("async function down(d){","async function down(d){vq=null;await vtail(1);")
i=s.index("if(d.dn||!d.ally||d.k=='cal')talk("); j=s.index(";const cx=",i); s=s[:i]+"{const L=V(d,'l');if(L)talk(d,L);else "+s[i:j]+";}"+s[j+1:]
r("async function attack(q){orient(q);","async function attack(q){vdone=0;orient(q);"); r("if(d.hp<=0)await down(d);}","if(d.hp<=0)await down(d);await vtail(3.2);}")
r("x&&AL==U.cal?'ファルケン中隊、続け！':''","x?V(AL,'k')||'':''"); r("await front(k,FO==U.acker?0:1,'',FO);","await front(k,FO==U.acker?0:1,V(FO,'k')||'',FO);")
r("window.__done=1;parent.postMessage({t:'done'}","await vtail(3.5);vstop();talk();window.__done=1;parent.postMessage({t:'done'}")
r("talk(a,'こ、来ないで……！')","talk(a,a.ln.shot)")
r("size();await prep(m);","BV={};a_=[AL,FO];a_.forEach(vset);size();const vw=Promise.race([Promise.all(a_.map(u=>vload(vcode(u)))),new Promise(q=>setTimeout(q,2500))]);await prep(m);await vw;".replace('a_=[AL,FO];a_','[AL,FO]').replace('a_.map','[AL,FO].map'))
r("AC.resume();hp();talk();","AC.resume();vstop();say=null;hp();talk();")
r("if(live){rate=rate==base?3:base;","if(live){rate=rate==base?3:base;if(rate>base)vstop();")
r("function step(dt){tick(dt);","function step(dt){tick(dt);vtick();")
r("e.data?.t=='want')want(e.data.L);","e.data?.t=='want'){want(e.data.L);for(const m of e.data.L.slice(0,1)){vload(vcode(U[m.foe?.m]));vload(vcode(U[m.ally]));}}")
# 叫びの場所
r("on('w',(LD+SW+6)/30,()=>{","on('w',(LD+SW+6)/30,()=>{shout(a,1);")                       # エルンスト：剣を引いて、突き刺すところ
r(" S.boost();await cut(13/24,"," shout(a,1);S.boost();await cut(13/24,")                         # ゲルト：跳び上がって、叩きつけるところ
r("on('f',0,S.fly);on('f2',.45,S.boost);","on('f',0,()=>{S.fly();shout(a,1);});on('f2',.45,S.boost);")  # ヨハン：突進
r("on('b',.52,()=>{S.boost();S.boom(.6);","on('b',.52,()=>{shout(a,1);S.boost();S.boom(.6);")     # レオ：加速から激突
r(" S.boost();S.zipp();await cut(.46,"," shout(a,3);S.boost();S.zipp();await cut(.46,")           # レオ：ぶち抜く
r("on('s'+j,(BSH[j]-3)/30,()=>S.swing());","on('s'+j,(BSH[j]-3)/30,()=>{S.swing();shout(a,j+1);});")   # ブルーノ：1発目・2発目
r("talk(a,'もらったぁ！');S.servo();const CC=","shout(a,3,.75);S.servo();const CC=")                  # ブルーノ：3発目
r("on('ck',.44,()=>{S.cock();S.load();});","on('ck',.44,()=>{S.cock();S.load();shout(a,1);});"); r(" talk(a,'……外しません！');S.servo();"," S.servo();")
k=s.index('// CUT6 重い3発'); q=s.index('\n',k); s=s[:q+1]+" shout(a,2);\n"+s[q+1:]                 # オットー：重い3発
k=s.index('// CUT3 空へ向けて、立てつづけに撃ち上げる'); q=s.index('\n',k); s=s[:q+1]+" shout(a,1);\n"+s[q+1:]  # クラーラ：撃ち上げ
r("talk(a,'これで、終わりです！');S.servo();const HD=","shout(a,2);S.servo();const HD=")
r("S.servo();\n await cut((BX.length+SB","shout(a,1);S.servo();\n await cut((BX.length+SB")      # ディートリヒ：盾ごと突っこむ
r("talk(a,'一歩も、通さん！');S.servo();","shout(a,2,.75);S.servo();")                      # ディートリヒ：盾を立て直す
r("/*x1*/","shout(a,1);")                      # ニーナ：ただ一発
r("u.k=='cannon'?'a':'s'","u.k=='cannon'||u.k=='schutze'?'a':'s'")      # 拳銃は近いときのセリフ
open(p,'w').write(s); print('ok',len(s))
