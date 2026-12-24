const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const p=await b.newPage({viewport:{width:400,height:760},deviceScaleFactor:2.6});const c=await p.context().newCDPSession(p);
await p.goto('http://localhost:8804/');await p.waitForFunction('window.__ok');await p.waitForTimeout(6000);await c.send('Emulation.setCPUThrottlingRate',{rate:+process.argv[2]||4});
const run=async(k,N)=>{await p.evaluate(k=>__t.pick(k),k);await p.waitForTimeout(900);console.log(k,N,JSON.stringify(await p.evaluate(async([k,N])=>{const u=__t.U[k];let best=null;for(const n of __t.range.values()){let L=0;for(let q=n;q.p;q=q.p)L++;if(L==N){best=n;break;}}
 const D=[],S=[];let last=performance.now(),go=1;const f=t=>{const n=performance.now();D.push(n-last);last=n;S.push([Math.round(t),u.x,u.y,__t.cam.x,__t.cam.y]);if(go)requestAnimationFrame(f)};requestAnimationFrame(f);await __t.walk(u,best);go=0;
 D.shift();const s=[...D].sort((a,b)=>a-b);
 // 画面の中での機体の位置の、1コマごとの動き（カメラとの差）
 const J=[];for(let i=1;i<S.length;i++){const a=__t.scr(S[i][1],S[i][2],0),b=__t.scr(S[i-1][1],S[i-1][2],0);J.push((a[0]-S[i][3])-(b[0]-S[i-1][3]));}
 return{コマ数:D.length,平均ms:+(D.reduce((a,b)=>a+b,0)/D.length).toFixed(1),遅い5pct:+s[s.length*.95|0].toFixed(1),最大:+s.at(-1).toFixed(1),機体のゆれ最大px:+Math.max(...J.map(Math.abs)).toFixed(1),長いコマ:D.filter(d=>d>34).length};},[k,N])));};
await run('bru',4);await run('cal',4);await run('cal',5);await run('cal',5);await run('bru',4);
// 描画の内訳
console.log(await p.evaluate(()=>{const g=document.getElementById('cv').getContext('2d'),o=g.drawImage.bind(g);let n=0;g.drawImage=(...a)=>{n++;o(...a)};return new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>{r('1コマに描く絵の数 '+n)})))}));await b.close()})()
