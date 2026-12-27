// 1機ずつ表示して、見本の絵と（同じ向きの）元のページの絵を撮る
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const L=(process.argv[2]||'caladrius,zekt,zektc,zektehre,truck,hound,golm,grauwolf,acker').split(',');
for(const k of L)for(const [tag,u,w] of [['old','hg/'+k],['new','pub/hangar/'+k]]){const p=await b.newPage({viewport:{width:500,height:600}});const er=[];await require('./cdn.js')(p);p.on('pageerror',e=>er.push(e.message));p.on('console',m=>m.type()=='error'&&er.push(m.text()));p.on('requestfailed',r=>er.push(r.url()));
 await p.goto('http://localhost:8770/'+u+'/index.html#still');await p.waitForFunction('window.__ok',{timeout:120000}).catch(e=>er.push('timeout'));
 await p.evaluate(()=>{__v.spin(false);for(const q of ['#ui','h1','#hb'])document.querySelector(q)?.style.setProperty('opacity',0);});
 for(const v of ['斜め','顔']){await p.evaluate(v=>{try{__v.view(v,1);__v.frame()}catch(e){}},v);const d=await p.evaluate(()=>{__v.frame();return __v.R.domElement.toDataURL('image/png')});require('fs').writeFileSync(`/tmp/hs/${k}_${v=='斜め'?'a':'f'}_${tag}.png`,Buffer.from(d.split(',')[1],'base64'));}
 console.log(k,tag,er.join('|')||'ok');await p.close();}await b.close()})()
