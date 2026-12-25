import sys,glob
from PIL import Image
n,o=sys.argv[1:3]; k=int(sys.argv[3]) if len(sys.argv)>3 else 0; f=sorted(glob.glob(f'/home/claude/proto/tst/{n}/*.jpg')); print(n,len(f)); f=f[k:k+24]
S=Image.new('RGB',(8*230,3*340))
for i,p in enumerate(f): S.paste(Image.open(p).resize((228,338)),((i%8)*230,(i//8)*340))
S.save(o)
