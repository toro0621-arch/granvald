import sys;sys.path.insert(0,'/home/claude/mk')
from srv import *
g,u,er,b=page('/home/claude/z/ew/web',300,300);g.on('console',lambda m:print(m.type,m.text[:400]));g.on('pageerror',lambda e:print(e))
g.goto(u+'index.html#still');g.wait_for_timeout(15000);print(er[:3])
