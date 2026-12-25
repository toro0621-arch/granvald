// ゲーム本体のデータから会話だけを取り出す
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const p=await b.newPage();await p.goto('file:///home/claude/granvald/index.html');await p.waitForTimeout(1500);
const r=await p.evaluate(()=>{const o={};const cl=l=>typeof l=='function'?(()=>{try{return l({})}catch(e){try{return l(new Proxy({},{get:()=>false}))}catch(e2){return'ERR '+e2}}})():l;
for(const id of STAGE_ORDER){const S=STAGES[id];const e=o[id]={name:S.name,ep:S.ep,goal:S.goal,music:S.music,startSolid:!!S.startSolid,keys:Object.keys(S),sec:{}};
for(const k of ['pre','start','bossDown','allDown','epilogue','lose'])if(S[k])e.sec[k]=cl(S[k]);
for(const k of ['talks','meetTalks','downTalks','hpTalks','events','retreat','loseBy'])if(S[k])e.sec[k]=Array.isArray(S[k])?S[k].map(x=>({id:x.id,key:x.key,turn:x.turn,phase:x.phase,lines:cl(x.lines)})):S[k].lines?[{id:'r',lines:cl(S[k].lines)}]:Object.fromEntries(Object.entries(S[k]).map(([a,c])=>[a,cl(c)]))}
return {o,FACE,BG,MAP_PLACES,BG_WHOLE}});require('fs').writeFileSync('/home/claude/proto/talk/ext.json',JSON.stringify(r));
for(const k in r.o){const e=r.o[k];console.log(k,e.name,JSON.stringify(e.music),Object.entries(e.sec).map(([a,c])=>a+':'+(Array.isArray(c)?c.length:typeof c=='string'?c:JSON.stringify(Object.keys(c)))).join(' '))}
await b.close()})()
