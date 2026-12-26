# zz.sh 機体:名前|名前 …（大きめに切り抜いて並べる）
cd /home/claude/z/ub; rm -f /tmp/zl; for a in "$@"; do w=${a%%:*}; l=${a#*:}; python3 ub.py $w $w.json </dev/null >/tmp/ub_$w.log 2>&1 || tail -3 /tmp/ub_$w.log; rm -rf z_$w; PADX=400 BT=$w.json GD=$w ONLY="$l" python3 ubshot.py z_$w .6 test real </dev/null 2>&1 | grep -v 404; echo $w >> /tmp/zl; done
python3 - <<'P'
import glob;from PIL import Image,ImageDraw
o=[f for w in open('/tmp/zl').read().split() for f in sorted(glob.glob(f'z_{w}/*.png'))];S=Image.new('RGB',(2400,400*-(-len(o)//6)),(120,140,150));d=ImageDraw.Draw(S)
for i,f in enumerate(o):
    m=Image.open(f);b=m.getchannel('A').point(lambda v:255*(v>150)).getbbox();m=m.crop(b);m.thumbnail((400,400));S.paste(m,(i%6*400,i//6*400),m);d.text((i%6*400+3,i//6*400+3),f.split('/')[1],fill='yellow')
S.save('/tmp/z.png')
P
