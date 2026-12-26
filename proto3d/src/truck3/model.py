from kit import *
import truck as TR,crane as CR,gun as GU,wheel as WH
WC=[(405,1),(752,1),(1303,1),(1612,1)]
def wpos():return [P(x,785,g*258) for x,_ in WC for g in(1,-1)]
def build(wheels=True):
    TR.chassis();TR.fenders();TR.cab();TR.roof();TR.box3();TR.bed();CR.crane();GU.gun()
    BONE[0]='wheel';w=WH.wheel();src=[(o,o.data.copy()) for o in w]
    # 予備タイヤ
    BONE[0]='body'
    for o,me in src:
        q=D.objects.new('sp',me.copy());C.scene.collection.objects.link(q);md=q.modifiers.new('w','WEIGHTED_NORMAL');md.keep_sharp=True;q['bone']='body';PARTS.append(q)
        q.data.transform(M.Translation(P(929,480,160))@M.Rotation(math.pi/2,4,'Z')@M.Scale(.90,4))
    # 1つ目の場所に本物、ほかは影とチェック用の写し
    ex_=[]
    WH.move(w,P(405,785,258))
    if wheels:
        for i,(x,_) in enumerate(WC):
            for g in(1,-1):
                if i==0 and g==1:continue
                for o,me in src:
                    q=D.objects.new('wc',me);C.scene.collection.objects.link(q);md=q.modifiers.new('w','WEIGHTED_NORMAL');md.keep_sharp=True;q.matrix_world=M.Translation(P(x,785,g*258))@(M.Identity(4) if g>0 else M.Rotation(math.pi,4,'Z'))@M.Rotation(i*.7,4,'X');ex_.append(q)
    return ex_
