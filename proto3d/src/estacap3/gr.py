"""資料の拡大図に目盛りをつける: gr.py 資料 x0 y0 x1 y1 倍率 目盛り 出力"""
import sys
from PIL import Image,ImageDraw
n,x0,y0,x1,y1,k,g,o=sys.argv[1],*map(int,sys.argv[2:8]),sys.argv[8]
i=Image.open(f'ref/{n}.jpg').convert('RGB').crop((x0,y0,x1,y1)).resize(((x1-x0)*k,(y1-y0)*k),3);d=ImageDraw.Draw(i,'RGBA')
for x in range(x0-x0%g+g,x1,g):d.line([((x-x0)*k,0),((x-x0)*k,i.size[1])],fill=(255,0,0,110 if x%(g*5)==0 else 45));d.text(((x-x0)*k+2,1),str(x),fill=(200,0,0,255))
for y in range(y0-y0%g+g,y1,g):d.line([(0,(y-y0)*k),(i.size[0],(y-y0)*k)],fill=(0,0,255,110 if y%(g*5)==0 else 45));d.text((1,(y-y0)*k+1),str(y),fill=(0,0,200,255))
i.save(o)
