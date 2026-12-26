# 使い方: pack.sh <焼き込みフォルダ> … 画像を軽くして web に置く
set -e
python3 - "$1" <<'P'
import sys
from PIL import Image
d=sys.argv[1];Image.open(d+'/color.png').convert('RGB').save('web/color.jpg',quality=88,subsampling=0);Image.open(d+'/orm.png').convert('RGB').save('web/orm.jpg',quality=88,subsampling=0)
[Image.open(f'ref/{a}.jpg').convert('RGB').save(f'web/{b}.jpg',quality=88) for a,b in(('full','ref'),('gun','gun'))]
P
npx -y @gltf-transform/cli@4.5.1 quantize $1/raw.glb web/truck.glb --quantize-position 14 --quantize-normal 10 --quantize-texcoord 14 | tail -2
W=$(grep -h '^WHEELS' $1.log | tail -1 | cut -c8-); sed "s/__WHEELS__/$W/" page.html > web/index.html
t=$(cat web/truck.glb web/color.jpg web/orm.jpg | wc -c); sed -i "s/__TOTAL__/$t/;s/__GLB__/truck.glb/" web/index.html; ls -la web
