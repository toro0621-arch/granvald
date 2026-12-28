import sys;sys.path.insert(0,'/home/claude/mk')
from srv import *
g,u,er,b=page('/home/claude/z/ew/web',390,780)
g.goto(u+'index.html#still');g.wait_for_function('window.__ok',timeout=240000);print(g.evaluate("[...document.querySelectorAll('.row')].map(r=>[r.scrollWidth,r.clientWidth])"),er)
