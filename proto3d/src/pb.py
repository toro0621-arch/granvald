import sys,os
from PIL import Image
w0,names=sys.argv[1],sys.argv[2].split(','); w=min(int(sys.argv[3]) if len(sys.argv)>3 else 6,len(names)); D=os.environ.get('D','mzt'); s=Image.new('RGB',(w*400,-(-len(names)//w)*500),(150,185,215))
for i,k in enumerate(names): q=Image.open(f'{D}/{dict(graywolf='w',cannon='k').get(w0,w0[0])}_{k}.png').convert('RGBA').resize((400,500)); s.paste(q,(i%w*400,i//w*500),q)
s.save('z1.png')
