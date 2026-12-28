import sys
from PIL import Image,ImageDraw
n,x0,y0,x1,y1,k,st,out=sys.argv[1],*map(float,sys.argv[2:8]),sys.argv[8]
im=Image.open('ref/'+n+'.jpg').convert('RGB').crop((int(x0),int(y0),int(x1),int(y1)));im=im.resize((int(im.width*k),int(im.height*k)),3);d=ImageDraw.Draw(im)
x=(int(x0)//int(st)+1)*int(st)
while x<x1:
    d.line([((x-x0)*k,0),((x-x0)*k,im.height)],fill=(255,0,255) if x%(st*5)==0 else (0,170,255),width=1);d.text(((x-x0)*k+2,1),str(x),fill=(255,0,0));x+=int(st)
y=(int(y0)//int(st)+1)*int(st)
while y<y1:
    d.line([(0,(y-y0)*k),(im.width,(y-y0)*k)],fill=(255,0,255) if y%(st*5)==0 else (0,170,255),width=1);d.text((1,(y-y0)*k+1),str(y),fill=(255,0,0));y+=int(st)
im.save(out)
