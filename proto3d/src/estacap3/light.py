"""スマホで軽く開けるページを weblight に作る（画像は WebP、形は meshopt で圧縮。スマホには小さい画像を渡す）"""
import re,os,shutil,subprocess
from PIL import Image
W,L='web','weblight';shutil.rmtree(L,ignore_errors=True);os.makedirs(L)
for n,q,qs in(('color',90,88),('orm',70,74)):
    i=Image.open(f'outf/{n}.png').convert('RGB');i.save(f'{L}/{n}.webp',quality=q,method=6);(i if n=='color' else i.resize((1536,1536),3)).save(f'{L}/{n}_s.webp',quality=qs,method=6)
for f in os.listdir(W):
    if f.startswith('ref'):Image.open(f'{W}/{f}').save(f'{L}/{f[:-4]}.webp',quality=80,method=6)
open('/home/claude/mk/hg/packes.mjs','w').write("""import {NodeIO} from '@gltf-transform/core';import {ALL_EXTENSIONS,EXTMeshoptCompression} from '@gltf-transform/extensions';import {quantize,reorder,weld,prune} from '@gltf-transform/functions';import {MeshoptEncoder,MeshoptDecoder} from 'meshoptimizer';
await MeshoptEncoder.ready;const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.encoder':MeshoptEncoder,'meshopt.decoder':MeshoptDecoder});
const D=await io.read(process.argv[2]);let v=0,t=0;for(const m of D.getRoot().listMeshes())for(const p of m.listPrimitives())for(const s of p.listSemantics())if(s.startsWith('COLOR'))p.setAttribute(s,null);
await D.transform(prune({keepAttributes:true}),weld(),reorder({encoder:MeshoptEncoder}),quantize({quantizePosition:14,quantizeNormal:10,quantizeTexcoord:14}));
for(const m of D.getRoot().listMeshes())for(const p of m.listPrimitives()){v+=p.getAttribute('POSITION').getCount();t+=p.getIndices().getCount()/3}
D.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({method:EXTMeshoptCompression.EncoderMethod.QUANTIZE});await io.write(process.argv[3],D);console.log('頂点',v,'三角',t);""")
H=os.getcwd();print(subprocess.run(['node','packes.mjs',H+'/outf/raw.glb',f'{H}/{L}/m.glb'],cwd='/home/claude/mk/hg',capture_output=True,text=True))
s=open(W+'/index.html').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
z=lambda f:os.path.getsize(f'{L}/{f}');s,k=re.subn(r'const TOTAL=\d+;',f"const BIG=matchMedia('(pointer:fine)').matches&&Math.min(screen.width,screen.height)>=700,Q=BIG?'':'_s',TOTAL=BIG?{z('m.glb')+z('color.webp')+z('orm.webp')}:{z('m.glb')+z('color_s.webp')+z('orm_s.webp')};",s);assert k==1
r("get('esta.glb')","get('m.glb')");r("tex('color.jpg'","tex('color'+Q+'.webp'");r("tex('orm.jpg'","tex('orm'+Q+'.webp'");r("new GLTFLoader()","new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)")
r("import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';","import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';\nimport {MeshoptDecoder} from 'three/addons/libs/meshopt_decoder.module.js';")
s=re.sub(r'(ref\w*)\.jpg',r'\1.webp',s);s=re.sub(r"\.jpg(?=['\"`])",'.webp',s);s=re.sub(r'(<div id="ref"[^>]*>\s*<img )',r'\1loading="lazy" ',s);assert '.jpg' not in s
open(L+'/index.html','w').write(s);[print(f,z(f)) for f in sorted(os.listdir(L))];print('スマホ合計',z('m.glb')+z('color_s.webp')+z('orm_s.webp'))
