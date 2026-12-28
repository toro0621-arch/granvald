import sys,os;OUT=sys.argv[1];sys.argv=['x','none','/dev/null']
exec(open('pv.py').read().split("if name=='head'")[0])
import legs as LL;LL.build();studio();o=Image.new('RGB',(2100,800))
for i,d in enumerate(((.6,-1,.1),(-.7,1,.15),(-1,0,.05))):o.paste(cam(d,(0,0,1.9),4.4,700,800),(i*700,0))
o.save(OUT)
