# 使い方: pack.sh <焼き込みフォルダ> … 画像を軽くして web に置く
set -e
python3 - "$1" <<'P'
import sys
from PIL import Image
d=sys.argv[1];Image.open(d+'/color.png').convert('RGB').save('web/color.jpg',quality=88,subsampling=0);Image.open(d+'/orm.png').convert('RGB').save('web/orm.jpg',quality=88,subsampling=0)
im=Image.open('/home/claude/granvald/docs/ref/caladrius-v3-sheet.jpg').convert('RGB');im.save('web/ref.jpg',quality=88)
P
npx -y @gltf-transform/cli@4.5.1 quantize $1/raw.glb web/caladrius.glb --quantize-position 16 --quantize-normal 10 --quantize-texcoord 14 | tail -2
cp page.html web/index.html 2>/dev/null
t=$(cat web/caladrius.glb web/color.jpg web/orm.jpg web/run.json | wc -c); sed -i "s/__TOTAL__/$t/;s/__GLB__/caladrius.glb/" web/index.html; ls -la web
