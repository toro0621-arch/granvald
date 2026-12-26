from PIL import Image
a=Image.open('s1.png');b=Image.open('ref/full.jpg').convert('RGB');k=1100/(7.2*92);w=a.width//4;o=Image.new('RGB',(w*7,1100));cy=688-3.3*92
for i,cx in enumerate((226,565,850)):
    c=b.crop((int(cx-w/k/2),int(cy-331),int(cx+w/k/2),int(cy+331))).resize((w,1100),3);m=a.crop((w*i,0,w*i+w,1100));o.paste(m,(w*2*i,0));o.paste(Image.blend(c,m,.5),(w*(2*i+1),0))
o.paste(a.crop((w*3,0,w*4,1100)),(w*6,0));o.save('ov.png')
