from PIL import Image
a=Image.open('s4.png');b=Image.open('ref/full.jpg').convert('RGB');k=1100/(7.2*82);w=a.width//3;o=Image.new('RGB',(w*9,1100));cy=664-3.3*82
for i,cx in enumerate((230,547,850)):
    c=b.crop((int(cx-w/k/2),int(cy-295),int(cx+w/k/2),int(cy+295))).resize((w,1100),3);m=a.crop((w*i,0,w*i+w,1100));o.paste(c,(w*3*i,0));o.paste(m,(w*(3*i+1),0));o.paste(Image.blend(c,m,.5),(w*(3*i+2),0))
o.save('ov.png')
