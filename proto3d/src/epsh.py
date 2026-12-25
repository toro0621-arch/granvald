from PIL import Image
import glob,sys
n=int(sys.argv[1]); w=min(4,n); o=Image.new('RGB',(w*500,-(-n//w)*625))
for i in range(n): o.paste(Image.open(f'ep_{i}.png').convert('RGB').resize((500,625)),(i%w*500,i//w*625))
o.save('z1.png')
