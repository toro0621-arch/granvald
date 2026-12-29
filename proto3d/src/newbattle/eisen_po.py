import json,re
s=open('/home/claude/granvald/proto3d/pages/eisenwacht/index.html').read()
i=s.index('const PO=')+9;o,_=json.JSONDecoder().raw_decode(s[i:]);json.dump(o,open('/home/claude/z/ub/eisen_po.json','w'));print(o.keys());print({k:[round(x,2) for x in v] for k,v in o['aim'].items()})
