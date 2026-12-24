import subprocess as sp
from PIL import Image,ImageDraw,ImageFont
F=sp.run("fc-list :lang=ja file | grep -i bold | head -1 | cut -d: -f1",shell=True,capture_output=True,text=True).stdout.strip(); f=ImageFont.truetype(F,34)
W=1440; bg=Image.open('e2page/battle/plate.jpg').convert('RGB')
s=Image.new('RGB',(W,60+880+880+520+20),(20,28,52)); d=ImageDraw.Draw(s)
for i,t in enumerate(('今まで','作り直し')): d.text((W//4+i*W//2,30),t,font=f,fill='white',anchor='mm')
def put(p,box,x,y,w,h,plate=True):
    q=Image.open(p).convert('RGBA').crop(box); k=max(w/q.width,h/q.height); q=q.resize((round(q.width*k),round(q.height*k)),1)
    b=bg.resize((round(bg.width*h/bg.height*1.6),round(h*1.6)),1).crop((60,120,60+w,120+h)) if plate else Image.new('RGB',(w,h),(150,176,204)); b.paste(q,((w-q.width)//2,(h-q.height)//2),q); s.paste(b,(x,y))
for i,o in enumerate(('_o','')):
    x=i*720; put(f'up_gd{o}.png',(0,150,531,800),x,60,715,875); put(f'up_full{o}.png',(25,115,560,770),x,940,715,875)
    put(f'hn_{"o" if o else ""}0.png',(100,110,560,540),x,1820,357,540,False); put(f'hn_{"o" if o else ""}2.png',(60,110,520,540),x+358,1820,357,540,False)
s.save('カラドリウス 作り込みくらべ.png')
