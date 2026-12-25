import os
N={1:'リンデ村',2:'狼の巣',3:'川の渡し',4:'補給基地',5:'城館の夜',6:'峠道',7:'兵站倉庫',8:'運河の夜'}
s=open('/home/claude/proto/e2page_tpl.html').read(); b=''
for n,t in N.items(): ok=n==1 or os.path.exists(f'/home/claude/proto/e2page/maps/{n}/map.json'); b+=f'<button data-m="{n}" aria-pressed="{"true" if n==1 else "false"}"{"" if ok else " disabled"}>第{n}話<small>{t if ok else "作成中"}</small></button>'
open('/home/claude/proto/e2page/index.html','w').write(s.replace('<!--MAPS-->',b)); print('page ok')
