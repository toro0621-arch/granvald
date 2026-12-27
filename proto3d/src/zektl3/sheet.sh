python3 shot.py /tmp/a.png $1 640 ${3:-8} 2>&1 | grep -E "Error|parts|MISS"; python3 - "$2" <<'P'
import sys
from PIL import Image
a=Image.open('/tmp/a.png');n=a.width//640;c=4 if n>6 else 3;o=Image.new('RGB',(640*c,640*((n+c-1)//c)))
for i in range(n):o.paste(a.crop((i*640,0,i*640+640,640)),(i%c*640,i//c*640))
o.save(sys.argv[1])
P
