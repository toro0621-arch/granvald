# ps.sh 機体 名前(,区切り) 列 [倍率]
cd /home/claude/z/ub; python3 ub.py $1 $1.json </dev/null 2>&1 | grep -v "^Blender\|^$"|tail -${T:-6}
rm -rf t_$1; PADX=${PADX:-400} BT=$1.json GD=$1 ONLY="$(echo $2|sed 's/,/|/g')" timeout 580 python3 ubshot.py t_$1 ${4:-.36} test real </dev/null 2>&1 | grep -v 404
python3 - $1 $2 $3 <<'P'
import sys,json;from PIL import Image,ImageDraw
w,ns,c=sys.argv[1],sys.argv[2].split(','),int(sys.argv[3]);import re,glob,os
pf=dict(hound='h',golm='g',cannon='k',wolf='w',ehre='e',acker='a',lance='l',eisen='i',schutze='n')[w];F=json.load(open(w+'.json'))['f'];L=[n for n in F if any(re.fullmatch(p,n) for p in ns) and os.path.exists(f't_{w}/{pf}_{n}.png')]
im=[Image.open(f't_{w}/{pf}_{n}.png') for n in L];W,H=im[0].size;S=Image.new('RGB',(W*c,H*-(-len(L)//c)),(120,140,150));d=ImageDraw.Draw(S)
for i,(n,m) in enumerate(zip(L,im)):
    x,y=i%c*W,i//c*H;S.paste(m,(x,y),m);d.text((x+4,y+4),n,fill='yellow');d.line((x,y+H*.93,x+W,y+H*.93),fill=(60,90,90))
    for k,col in(('tip','red'),('head','cyan'),('chest','lime'),('base','orange')):
        if k in F[n]['pt']:q=F[n]['pt'][k];P=(W-H*.8)/2;a,b=x+P+q[0]*H*.8,y+q[1]*H;d.ellipse((a-3,b-3,a+3,b+3),fill=col)
S.save(f'/tmp/s_{w}.png');print(S.size)
P
