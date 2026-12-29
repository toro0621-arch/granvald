# 使い方: pack.sh <焼き込みフォルダ> … 画像を軽くして web に置く
set -e
python3 - "$1" <<'P'
import sys
from PIL import Image
d=sys.argv[1];Image.open(d+'/color.png').convert('RGB').save('web/color.jpg',quality=88,subsampling=0);Image.open(d+'/orm.png').convert('RGB').save('web/orm.jpg',quality=88,subsampling=0)
Image.open('ref/full.jpg').convert('RGB').save('web/ref.jpg',quality=88)
for n in('body','leg','arm','hand','head','weapon'):Image.open('ref/'+n+'.jpg').convert('RGB').save('web/ref_'+n+'.jpg',quality=84)
P
npx -y @gltf-transform/cli@4.5.1 quantize $1/raw.glb web/esta.glb --quantize-position 14 --quantize-normal 10 --quantize-texcoord 14 | tail -2
cp page.html web/index.html
t=$(cat web/esta.glb web/color.jpg web/orm.jpg | wc -c); sed -i "s/__TOTAL__/$t/;s/__GLB__/esta.glb/" web/index.html; ls -la web
