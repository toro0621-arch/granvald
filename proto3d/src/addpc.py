"""パソコンの大きい画面：最初から細かい絵を使い、画面の細かさに合わせて描く。addt.py のあとに実行。"""
p='/home/claude/proto/e2page_tpl.html'; s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)>=n,a[:80]; s=s.replace(a,b)
r("let MODE='smooth',LITE=true,","const PC=matchMedia('(hover:hover) and (pointer:fine)').matches&&Math.max(screen.width,innerWidth)>=1000;let MODE='smooth',LITE=!PC,")
r("const screenSet=()=>{if(LS&&MODE=='smooth')SC=Math.min(SC,1.6);","const screenSet=()=>{if(PC&&MODE!='dot')SC=Math.min(3,Math.max(1,(LS?Math.min(innerWidth,innerHeight)/H:Math.max(1.2,(cv.clientWidth||W)/W))*(devicePixelRatio||1)));else if(LS&&MODE=='smooth')SC=Math.min(SC,1.6);")
r("const lite=m!='full',","const lite=!PC&&m!='full',")
r("begin(n==1?{}:M);document","begin(n==1?{}:M);document")
r(".then(()=>build(true)).then",".then(()=>build(LITE)).then")
open(p,'w').write(s)
