// 第2話の3人の戦闘テスト：node bt6.js 場面,... [コマの間隔]。場面＝味方_相手_攻める側_武器_結果  例 cla_zekt_a_shot_hit
const {chromium}=require('playwright');const fs=require('fs');const MX={cal:4000,bru:2200,otto:2200,mat:3000,cla:2400,leo:3000,zekt:2200,hound:1500,golm:5000,graywolf:5500};
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const p=await b.newPage({viewport:{width:400,height:592}});const er=[];p.on('pageerror',e=>er.push(e.message));p.on('console',m=>m.type()=='error'&&er.push(m.text()));p.on('requestfailed',r=>er.push('NG '+r.url()));
await p.goto('http://localhost:8804/battle2/index.html');await p.waitForFunction('window.__ok',null,{timeout:60000});await p.waitForTimeout(1200);
for(const n of process.argv[2].split(',')){const gap=+(process.argv[3]||10),D='tst/'+n;fs.rmSync(D,{recursive:true,force:true});fs.mkdirSync(D,{recursive:true});const[al,fo,sd,w,rs]=n.split('_'),hp=sd=='a'?MX[fo]:MX[al];
await p.evaluate(([al,fo,sd,w,rs,A,F,hp])=>{window.__man=1;window.__done=0;postMessage({t:'battle',ally:al,cal:{hp:A,max:A},zekt:{hp:F,max:F},turns:[{k:sd=='a'?'cal':'zekt',w,hit:rs!='miss',dmg:rs=='miss'?0:rs=='kill'?hp:Math.round(hp*.4)}],solo:rs!='kill',snd:false,foe:{m:fo,name:fo}},'*');},[al,fo,sd,w,rs,MX[al],MX[fo],hp]);await p.waitForTimeout(900);
let i=0,f=0;for(;i<1400;i++){const d=await p.evaluate(async()=>{__t.tick(1/30);__t.draw();await new Promise(r=>setTimeout(r));return window.__done;});if(d)break;if(i%gap==0)await p.screenshot({path:`${D}/${String(f++).padStart(3,0)}.jpg`,type:'jpeg',quality:70});}
console.log(n,'秒',(i/30).toFixed(1),'完了',i<1400,await p.evaluate(()=>[__t.al().hp,__t.fo().hp]).then(x=>x.join('/')));await p.waitForTimeout(600);}
console.log('エラー',er.filter(e=>!/accounts/.test(e)));await b.close();})();
