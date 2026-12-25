s=open('/home/claude/proto/tpl_bak6.html').read()
def r(a,b,n=1):
    global s; assert a in s,a[:80]; s=s.replace(a,b,n)
gl=r'''// ---- 動く水（WebGL）：地面の絵の水の所だけを、ゆがませながら描き直す。使えないスマホでは止まった絵のまま ----
const WA_={ok:false,on:false};{const VS='attribute vec2 a;varying vec2 v;void main(){v=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0.,1.);}',FS=`precision highp float;varying vec2 v;uniform sampler2D I,M,N;uniform vec4 V,R,C;uniform vec4 P;
float bank(float x){return 10.2+.9*sin(x*.33+.6)+.5*sin(x*.13)+((x<0.||x>=24.)?.6*sin(x*.21):0.);}
void main(){vec2 m=V.xy+v*V.zw,uv=(m-R.xy)/R.zw;gl_FragColor=vec4(0.);if(uv.x<0.||uv.y<0.||uv.x>1.||uv.y>1.)return;vec4 k=texture2D(M,uv);if(k.r<.03)return;
 float T=P.x,kd=P.y,nt=P.z,dep=clamp(k.g/k.r,0.,1.),fd=clamp(k.b/k.r,0.,1.);
 float X=(m.x-300.)/C.x/C.w-1.,Y=(403.-m.y-P.w*C.z*C.x)/(C.y*C.x)/C.w+16.;vec2 p=vec2((X+Y)*.5,27.-(Y-X)*.5);
 bool river=kd>.5&&kd<1.5,canal=kd>1.5;vec2 q=p,off;vec4 a,b;float w;
 if(river){q=vec2(p.x-T*.40,p.y-bank(p.x));a=texture2D(N,q*vec2(.105,.33));b=texture2D(N,(q-vec2(T*.17,0.))*vec2(.24,.72)+.37);off=(a.rg+b.rg-1.)*vec2(17.,8.);}
 else if(canal){q=vec2(p.x-T*.05,p.y);a=texture2D(N,q*vec2(.13,.36)+vec2(0.,T*.006));b=texture2D(N,q*vec2(.31,.80)-vec2(T*.010,T*.013));off=(a.rg+b.rg-1.)*vec2(12.,5.);off.x+=(sin(m.y*.55+T*2.3+a.r*8.)*2.1+sin(m.y*.23-T*1.4+b.g*6.)*2.6);}
 else{a=texture2D(N,q*.115+vec2(T*.0085,T*.0060));b=texture2D(N,q*.23+vec2(-T*.0105,T*.0085));off=(a.rg+b.rg-1.)*vec2(13.,8.)+vec2(sin(T*.95+p.y*1.3+a.r*5.),cos(T*.75+p.x*1.1+b.r*5.))*1.7;}
 off*=smoothstep(.02,.30,dep);if(texture2D(M,uv+off/R.zw).r<.92)off=vec2(0.);vec3 c=texture2D(I,uv+off/R.zw).rgb;
 w=a.r*.55+b.g*.45;
 if(canal){vec3 ad=vec3(0.);for(int i=-4;i<5;i++){float f=float(i),yy=m.y+f*8.;vec2 u2=uv+(vec2(sin(yy*.42+T*2.1+a.r*7.)*4.5+sin(yy*.17-T*1.3)*3.,f*8.))/R.zw;vec3 e=texture2D(I,u2).rgb;float l=dot(e,vec3(.3,.55,.15));if(texture2D(M,u2).r>.92)ad+=e*smoothstep(.42,.75,l)*(1.-abs(f)*.19);}
  float l0=dot(c,vec3(.3,.55,.15));c=mix(c,vec3(.13,.20,.42),smoothstep(.42,.75,l0)*.75);c=mix(vec3(dot(c,vec3(.3,.5,.2))),c,.74)*vec3(.90,1.02,.98);c+=ad*vec3(1.,.80,.52)*.34*(.55+.75*smoothstep(.35,.62,texture2D(N,vec2(p.x*.5,m.y*.022-T*.05)).g));}
 if(!canal){vec2 d=(a.gr-.5)*.16,cp=river?vec2(p.x-T*.22,q.y):p;float s1=texture2D(N,cp*.27+d+vec2(T*.010,-T*.008)).b,s2=texture2D(N,cp*.33-d+vec2(-T*.012,T*.011)+.5).b;float ca=min(s1,s2);ca=ca*ca*(3.-2.*ca)+.18*s1*s2;c*=1.+ca*mix(.46,.16,smoothstep(.05,.9,dep));c*=.96+.08*w;}
 float sh=smoothstep(.55,.72,w),dk=smoothstep(.46,.32,w);vec3 sky=mix(vec3(.72,.84,.93),vec3(.20,.30,.58),nt);c=mix(c,sky,sh*(canal?.30:.17));c*=1.-dk*(canal?.30:.15);
 float g1=texture2D(N,q*1.55+vec2(T*.021,0.)).a*texture2D(N,q*1.27-vec2(T*.026,T*.017)).a;c+=smoothstep(.42,.62,g1)*(nt>.5?vec3(.08,.11,.20):vec3(.34,.36,.35))*(.35+.65*sh);
 float fo=0.;if(!canal){float n=texture2D(N,p*.42+vec2(T*.01,0.)).r,lap=.030+.020*sin(T*1.15+p.x*1.1+p.y*.8);fo=smoothstep(lap+.035,lap-.005,dep+(n-.5)*.10)*smoothstep(.40,.62,texture2D(N,p*.13+T*.004).g)*.42;}
 if(river){float r1=texture2D(N,q*vec2(.42,1.25)).r*.5+texture2D(N,(q+vec2(T*.10,0.))*vec2(.75,2.1)+.5).g*.5;fo=max(fo,smoothstep(.55,.74,r1)*fd*.62);float st=texture2D(N,q*vec2(.055,.95)+.21).a*.6+a.r*.4;fo=max(fo,smoothstep(.56,.74,st)*.22*(1.-fd));}
 c=mix(c,mix(vec3(.93,.97,.98),vec3(.36,.46,.74),nt),clamp(fo,0.,.9));gl_FragColor=vec4(c*k.r,k.r);}`;
 let c,x,pr,U={},TX={};const img=(n,src,rep)=>{x.activeTexture(x.TEXTURE0+n);if(TX[n])x.deleteTexture(TX[n]);TX[n]=x.createTexture();x.bindTexture(x.TEXTURE_2D,TX[n]);x.pixelStorei(x.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);x.texImage2D(x.TEXTURE_2D,0,x.RGBA,x.RGBA,x.UNSIGNED_BYTE,src);const w=rep?x.REPEAT:x.CLAMP_TO_EDGE;x.texParameteri(x.TEXTURE_2D,x.TEXTURE_WRAP_S,w);x.texParameteri(x.TEXTURE_2D,x.TEXTURE_WRAP_T,w);x.texParameteri(x.TEXTURE_2D,x.TEXTURE_MAG_FILTER,x.LINEAR);if(rep){x.generateMipmap(x.TEXTURE_2D);x.texParameteri(x.TEXTURE_2D,x.TEXTURE_MIN_FILTER,x.LINEAR_MIPMAP_LINEAR);}else x.texParameteri(x.TEXTURE_2D,x.TEXTURE_MIN_FILTER,x.LINEAR);};
 // つなぎ目のない模様：R・G＝なだらかなむら、B＝光の網、A＝細かいむら
 const noiseTex=()=>{const Z=256,o=document.createElement('canvas');o.width=o.height=Z;const t=o.getContext('2d'),D=t.createImageData(Z,Z),h=(a,b,s)=>{const v=Math.sin(a*127.1+b*311.7+s*74.7)*43758.5453;return v-Math.floor(v);},vn=(X,Y,f,s)=>{const x_=X*f,y_=Y*f,i=Math.floor(x_),j=Math.floor(y_),u=x_-i,w=y_-j,su=u*u*(3-2*u),sw=w*w*(3-2*w),g_=(a,b)=>h((a+f)%f,(b+f)%f,s);return(g_(i,j)*(1-su)+g_(i+1,j)*su)*(1-sw)+(g_(i,j+1)*(1-su)+g_(i+1,j+1)*su)*sw;},fb=(X,Y,f,s,n)=>{let v=0,q=.5,t_=0;for(let k=0;k<n;k++){v+=q*vn(X,Y,f,s+k);t_+=q;q*=.5;f*=2;}return v/t_;};
  for(let y=0;y<Z;y++)for(let x_=0;x_<Z;x_++){const X=x_/Z,Y=y/Z,k=(y*Z+x_)*4,F=9,wx_=X*F+.55*Math.sin(Y*6.283*2+1),wy_=Y*F+.55*Math.sin(X*6.283*2+2),i=Math.floor(wx_),j=Math.floor(wy_);let d1=9,d2=9;for(let a=-1;a<2;a++)for(let b=-1;b<2;b++){const A=((i+a)%F+F)%F,B=((j+b)%F+F)%F,dx=i+a+h(A,B,5)-wx_,dy=j+b+h(A,B,9)-wy_,d=Math.sqrt(dx*dx+dy*dy);if(d<d1){d2=d1;d1=d;}else if(d<d2)d2=d;}
   D.data[k]=255*fb(X,Y,5,1,4);D.data[k+1]=255*fb(X,Y,6,20,4);D.data[k+2]=255*Math.pow(Math.max(0,1-(d2-d1)*1.7),1.6);D.data[k+3]=255;D.data[k+3]=Math.max(1,255*fb(X,Y,14,40,3));}
  return new Uint8Array(D.data.buffer);};
 const start=()=>{c=document.createElement('canvas');x=c.getContext('webgl',{alpha:true,premultipliedAlpha:true,antialias:false,powerPreference:'low-power'});if(!x)return;const sh=(t,s)=>{const o=x.createShader(t);x.shaderSource(o,s);x.compileShader(o);if(!x.getShaderParameter(o,x.COMPILE_STATUS))throw x.getShaderInfoLog(o);return o;};pr=x.createProgram();x.attachShader(pr,sh(x.VERTEX_SHADER,VS));x.attachShader(pr,sh(x.FRAGMENT_SHADER,FS));x.linkProgram(pr);if(!x.getProgramParameter(pr,x.LINK_STATUS))throw x.getProgramInfoLog(pr);x.useProgram(pr);
  const b=x.createBuffer();x.bindBuffer(x.ARRAY_BUFFER,b);x.bufferData(x.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),x.STATIC_DRAW);const l=x.getAttribLocation(pr,'a');x.enableVertexAttribArray(l);x.vertexAttribPointer(l,2,x.FLOAT,false,0,0);for(const u of'VRCPIMN')U[u]=x.getUniformLocation(pr,u);x.uniform1i(U.I,0);x.uniform1i(U.M,1);x.uniform1i(U.N,2);
  x.activeTexture(x.TEXTURE2);TX[2]=x.createTexture();x.bindTexture(x.TEXTURE_2D,TX[2]);x.pixelStorei(x.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);x.texImage2D(x.TEXTURE_2D,0,x.RGBA,256,256,0,x.RGBA,x.UNSIGNED_BYTE,noiseTex());x.generateMipmap(x.TEXTURE_2D);x.texParameteri(x.TEXTURE_2D,x.TEXTURE_MIN_FILTER,x.LINEAR_MIPMAP_LINEAR);c.addEventListener('webglcontextlost',e=>{e.preventDefault();WA_.ok=WA_.on=false;});WA_.ok=true;};
 // マップを読んだときに、水の所だけを絵から切り出してわたす
 WA_.set=(ground,mask)=>{WA_.on=false;if(!M.wt||!mask)return;try{if(!c)start();if(!WA_.ok)return;const[rx,ry,rw,rh]=M.wt.r,k=(ground.naturalWidth||ground.width)/M.img[2],lim=Math.min(4096,x.getParameter(x.MAX_TEXTURE_SIZE)),z=Math.min(1,lim/(rw*k)),o=document.createElement('canvas');o.width=Math.round(rw*k*z);o.height=Math.round(rh*k*z);const t=o.getContext('2d');t.imageSmoothingQuality='high';t.drawImage(ground,(rx-M.img[0])*k,(ry-M.img[1])*k,rw*k,rh*k,0,0,o.width,o.height);img(0,o);img(1,mask);WA_.on=true;}catch(e){console.warn(e);WA_.on=false;}};
 WA_.draw=()=>{if(!WA_.on)return;const z=cam.z,vw=W/z,vh=H/z,x0=cam.x-vw/2,y0=cam.y-vh/2,[rx,ry,rw,rh]=M.wt.r;if(x0>rx+rw||x0+vw<rx||y0>ry+rh||y0+vh<ry)return;const q=Math.min(1,900/cv.width),cw=Math.round(cv.width*q),ch=Math.round(cv.height*q);if(c.width!=cw||c.height!=ch){c.width=cw;c.height=ch;}
  x.viewport(0,0,cw,ch);x.clearColor(0,0,0,0);x.clear(x.COLOR_BUFFER_BIT);x.uniform4f(U.V,x0,y0,vw,vh);x.uniform4f(U.R,rx,ry,rw,rh);x.uniform4f(U.C,PX,SN,CS,S*R);x.uniform4f(U.P,CALM?0:T%900,M.wt.k,M.t=='night'?1:0,M.wt.k==2?-.95:-.62);x.drawArrays(x.TRIANGLES,0,3);g.drawImage(c,x0,y0,vw,vh);};}
'''
r("// ---- 描く ----\n",gl+"// ---- 描く ----\n")
r("continue;g.drawImage(t.c,t.x,t.y,t.w,t.h);}\n","continue;g.drawImage(t.c,t.x,t.y,t.w,t.h);}WA_.draw();\n")
r("async function bmap(dot){const[a,b]=await Promise.all([pic(dot?'occ_s':'occ'),pic(dot?'g_s':'g')])","async function bmap(dot){const[a,b,wm]=await Promise.all([pic(dot?'occ_s':'occ'),pic(dot?'g_s':'g'),M.wt?pic('wm').catch(()=>null):null])")
r("BM.occ=o;BM.g=t;}","BM.occ=o;BM.g=t;WA_.set(b,wm);}")
r("Object.assign(F,{occ:d+'occ.webp'","Object.assign(F,{wm:d+'water.webp',occ:d+'occ.webp'")
r("hm:m.hm||null,fl:m.fl||''}","hm:m.hm||null,fl:m.fl||'',wt:m.wt||null}"); r("hm:M.hm,fl:M.fl,oc:","hm:M.hm,fl:M.fl,wt:M.wt,oc:"); r("M1={hm:j.hm||null,","M1={wt:j.wt||null,hm:j.hm||null,")
open('/home/claude/proto/e2page_tpl.html','w').write(s)
