const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+require('path').resolve('index.html')+'');await p.waitForTimeout(800);
const r=await p.evaluate(()=>{const o={};for(const id of STAGE_ORDER){const s=STAGES[id];
 const F=v=>{if(typeof v!=='function')return v;return v({},{})};
 const src={};for(const k of Object.keys(s))if(typeof s[k]==='function')src[k]=s[k].toString().match(/\bf\.\w+|\?[^.]/g);
 for(const t of s.talks||[])src['talk_'+t.id]=t.lines.toString().slice(0,60)+' || '+t.when.toString();
 const c=l=>(F(l)||[]).map(x=>({who:x.who,text:x.text,narr:x.narr,alt:x.alt}));
 const g=a=>(a||[]).map(t=>({id:t.id,turn:t.turn,phase:t.phase,key:t.key,below:t.below,a:t.a,b:t.b,lines:c(t.lines)}));
 o[id]={name:s.name,keys:Object.keys(s),src,pre:c(s.pre),start:c(s.start),talks:g(s.talks),events:g(s.events),meet:g(s.meetTalks),down:g(s.downTalks),hp:g(s.hpTalks),retreat:s.retreat&&{key:s.retreat.key,lines:c(s.retreat.lines)},bossDown:c(s.bossDown),allDown:c(s.allDown),lose:c(s.lose),loseBy:Object.fromEntries(Object.entries(s.loseBy||{}).map(([k,v])=>[k,c(v)])),epilogue:c(s.epilogue)}}
 return o});
fs.writeFileSync(process.argv[2]||'d.json',JSON.stringify(r,null,1));await b.close()})()
