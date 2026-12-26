"""マップの足音も作りこんだ音にする（addw2.py のあとに実行）"""
p='/home/claude/proto/e2page_tpl.html'; s=open(p).read(); import hashlib,json,re
J=json.load(open('/home/claude/proto/e2page/battle2/se.json')); h=hashlib.md5(open('/home/claude/proto/e2page/battle2/se.mp3','rb').read()).hexdigest()[:6]
i=s.index("const step=(v=1)=>{"); j=s.index("\n",i); old=s[i:j]
new="const SJ="+json.dumps({k:J[k] for k in('step','stomp')},separators=(',',':'))+";let SB=null,SR_=null;fetch('battle2/se.mp3?v="+h+"').then(r=>r.arrayBuffer()).then(b=>new(window.OfflineAudioContext||window.webkitOfflineAudioContext)(1,1,44100).decodeAudioData(b,q=>{SB=q;},()=>{SR_=true;})).catch(()=>{SR_=true;});\n"+old.replace("const step=(v=1)=>{","const step=(v=1)=>{if(!SB&&!SR_)return;if(SB){if(!snd||!AC)return;const L=SJ[v>1.3?'stomp':'step'],[p,d]=L[Math.random()*L.length|0],s=AC.createBufferSource(),a=AC.createGain();s.buffer=SB;s.playbackRate.value=.94+Math.random()*.12;a.gain.value=v>1.3?.75:.5;s.connect(a).connect(AC.destination);s.start(0,p,d);return;}",1)
if 'const SJ=' not in s: s=s[:i]+new+s[j:]
s=s.replace("u.k=='golm'?1.6:1","u.k=='golm'||u.k=='graywolf'?1.6:1"); open(p,'w').write(s); print('map se ok')
