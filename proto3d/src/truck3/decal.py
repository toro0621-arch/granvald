"""しま・印・文字を大きい絵に描く。横=横の図の px×K、後ろ=背面 [X,y]。R=黄色 G=白っぽい文字"""
import cairocffi as cr,numpy as np,cv2,math
K=2.4
def surf(w,h):s=cr.ImageSurface(cr.FORMAT_A8,w,h);return s,cr.Context(s)
def arr(s):s.flush();return np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_stride())[:,:s.get_width()].copy()
def poly(c,L):
    c.move_to(*L[0]);[c.line_to(*p) for p in L[1:]];c.close_path();c.fill()
def stripes(c,x0,x1,y0,y1,w,gap,sl,start=0,n=99):
    """clip の中に斜めの帯。sl=上が右へどれだけ流れるか"""
    c.save();c.rectangle(x0,y0,x1-x0,y1-y0);c.clip();x=x0+start-abs(sl);i=0
    while x<x1+abs(sl) and i<n:poly(c,[(x,y1),(x+w,y1),(x+w+sl,y0),(x+sl,y0)]);x+=w+gap;i+=1
    c.restore()
def text(c,x,y,h,s,w=None):
    c.select_font_face('DejaVu Sans',0,1);c.set_font_size(h);e=c.text_extents(s);c.save();c.translate(x,y)
    if w:c.scale(w/e[2],1)
    c.move_to(0,0);c.show_text(s);c.restore()
def side(flip=False):
    W_,H_=int(1920*K),int(945*K);sy,y=surf(W_,H_);sw,w=surf(W_,H_)
    for c in(y,w):c.scale(K,K);c.set_source_rgba(1,1,1,1)
    def T(c,x,yy,h,s,wd):      # 右側は裏返して貼るので、文字だけもう一度裏返す
        c.save()
        if flip:c.translate(x+wd,0);c.scale(-1,1);text(c,0,yy,h,s,wd)
        else:text(c,x,yy,h,s,wd)
        c.restore()
    # 運転席の下
    poly(y,[(40,585),(82,576),(104,570),(86,618),(80,668),(40,668)]);poly(y,[(168,567),(252,567),(196,664),(80,664),(58,630),(136,612)]);poly(y,[(332,561),(420,561),(400,587),(334,592),(262,664),(214,664)])
    # 屋根の箱
    stripes(y,378,486,236,271,22,15,24,4)
    # 部隊の印
    y.save();y.set_line_width(5);y.arc(229,517,31,math.radians(200),math.radians(340));y.stroke();y.arc(229,517,31,math.radians(20),math.radians(160));y.stroke();y.set_line_width(1.6);y.arc(229,517,25,0,7);y.stroke()
    poly(y,[(212,506),(222,500),(229,504),(236,500),(247,506),(243,514),(248,520),(240,530),(229,537),(218,530),(210,520),(215,514)]);y.restore()
    y.save();y.set_operator(cr.OPERATOR_CLEAR);poly(y,[(219,511),(226,514),(220,517)]);poly(y,[(239,511),(232,514),(238,517)]);y.rectangle(222,522,14,2);y.fill();y.restore()
    for i in range(3):poly(y,[(386+i*17,389),(396+i*17,389),(418+i*15,341),(408+i*15,341)])
    poly(y,[(440,341),(478,338),(482,344),(462,349),(440,350)]);poly(y,[(458,322),(464,320),(474,336),(468,337)])
    # 三角の注意
    y.save();y.set_fill_rule(cr.FILL_RULE_EVEN_ODD);y.move_to(567,327);y.line_to(629,327);y.line_to(598,376);y.close_path();y.move_to(583,341);y.line_to(613,341);y.line_to(598,364);y.close_path();y.fill();y.move_to(782,357);y.line_to(797,386);y.line_to(767,386);y.close_path();y.move_to(782,368);y.line_to(788,381);y.line_to(776,381);y.close_path();y.fill();y.restore()
    y.rectangle(596,346,4,9);y.fill();T(y,578,338,8,'DANGER',40);y.rectangle(748,326,69,15);y.set_line_width(1.5);y.stroke();T(y,752,339,11,'ACHTUNG',61);T(y,766,396,7,'GEFAHR',32)
    stripes(y,704,858,474,496,13,11,14,4)
    # 支えの柱
    stripes(y,918,946,562,602,60,60,20,8,1);stripes(y,1820,1853,512,614,99,99,0,0,0)
    for i in range(4):poly(y,[(1820,548+i*27),(1820,535+i*27),(1853,508+i*27),(1853,521+i*27)])
    # 荷台
    stripes(y,1008,1144,515,570,28,24,52,16);poly(y,[(1006,516),(1040,516),(1010,532)])
    y.save();y.translate(1764+1008,0);y.scale(-1,1);stripes(y,1008,1130,515,570,24,20,48,10);y.restore()
    y.rectangle(1226,530,29,27);y.set_line_width(2.4);y.stroke();y.arc(1240,541,7,0,7);y.fill();poly(y,[(1232,555),(1250,555),(1240,544)])
    rq=np.random.default_rng(2)      # 小さい注意書き（資料でも読めないので、文字にせず線にする）
    for x0,yy,wd,h in((1266,532,58,5),(1266,541,48,4),(1266,549,62,4),(1148,531,30,8),(1150,543,26,3),(1153,549,20,3),(1599,541,32,6),(1599,551,32,6)):
        x=x0
        while x<x0+wd:q=rq.uniform(3,8);w.rectangle(x,yy,q,h);x+=q+1.6
        w.fill()
    # クレーン
    poly(y,[(1200,142),(1222,142),(1208,156)]);stripes(y,1214,1352,139,174,22,17,24,6,3) if 0 else None
    for x in(1218,1260,1302):poly(y,[(x,174),(x+20,174),(x+48,141),(x+26,141)])
    for x,yt,yb in((1534,288,372),(1580,276,342),(1622,256,320)):poly(y,[(x,yb),(x+22,yb-10),(x+42 if x<1600 else x+24,yt-2),(x+20 if x<1600 else x+6,yt+8)])
    poly(y,[(1510,474),(1526,470),(1550,440),(1534,446)]);poly(y,[(1620,452),(1642,448),(1642,462),(1626,464)])
    y.save();y.set_line_width(2);y.move_to(1040,300);y.curve_to(1070,250,1050,320,1036,268);y.stroke()
    for a,b in((1050,360),(1046,385),(1066,392),(1080,366)):y.arc(a,b,7,0,7);y.stroke()
    y.move_to(1090,385);y.line_to(1098,358);y.line_to(1088,372);y.stroke();y.restore()
    # つり具の黒黄
    y.save();y.move_to(1838,338);y.line_to(1899,338);y.line_to(1899,392);y.line_to(1880,420);y.line_to(1856,420);y.line_to(1837,392);y.close_path();y.clip()
    for i in range(6):poly(y,[(1830,350+i*28),(1830,364+i*28),(1910,316+i*28),(1910,302+i*28)])
    y.restore();return arr(sy),arr(sw)
def rear():
    """X -320..320、y 440..860。画像の左は X=+320（後ろから見た向き）"""
    k=3.2;W_,H_=int(640*k),int(420*k);sy,y=surf(W_,H_);sw,w=surf(W_,H_)
    for c in(y,w):c.scale(k,k);c.translate(320,-440);c.set_source_rgba(1,1,1,1)
    for g in(1,-1):
        for x0,x1 in((152,208),(258,314)):
            a,b=sorted((-g*x0,-g*x1));y.save();y.rectangle(a,500,b-a,104 if x0>200 else 80);y.clip()
            for i in range(-3,8):q=490+i*30;poly(y,[(a,q),(a,q+15),(b,q+15-g*44),(b,q-g*44)])
            y.restore()
    [w.rectangle(-26+i*9,yy,7,h) for yy,h in((560,8),(572,4)) for i in range(6)];w.fill();return arr(sy),arr(sw)
def front():
    k=3.2;W_,H_=int(640*k),int(420*k);sy,y=surf(W_,H_);y.scale(k,k);y.translate(320,-440);y.set_source_rgba(1,1,1,1)
    for g in(1,-1):poly(y,[(g*300,585),(g*262,585),(g*262,626),(g*180,626),(g*170,645),(g*300,645)])
    return arr(sy),np.zeros((H_,W_),np.uint8)
def main():
    rn=np.random.default_rng(4)
    def nz(h,w,s):n=cv2.resize(rn.random((max(2,int(h/s)),max(2,int(w/s))),np.float32),(w,h),interpolation=cv2.INTER_CUBIC);return n
    for n,(a,b) in(('L',side()),('R',side(True)),('B',rear()),('F',front())):
        h,w=a.shape;f=nz(h,w,3.2)*.5+nz(h,w,9)*.32+nz(h,w,30)*.35;wear=np.clip((f-.31)/.10,0,1)      # はげ
        y=(a/255*np.clip(wear*1.0,0,1)*(.80+.20*nz(h,w,14)));t=b/255*np.clip((f-.42)/.16,0,1)*.8
        o=np.zeros((h,w,3),np.uint8);o[...,2]=np.clip(y*255,0,255);o[...,1]=np.clip(t*255,0,255);cv2.imwrite(f'dec_{n}.png',o)
main() if __name__=='__main__' else None
