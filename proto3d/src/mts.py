import sys
from PIL import Image
n=sys.argv[1:]; s=Image.new('RGB',(5*400,500*len(n)))
for r,k in enumerate(n):
    for i in range(5): s.paste(Image.open(f'mt_{k}_{i}.png').convert('RGB').resize((400,500)),(i*400,r*500))
s.save('z1.png')
