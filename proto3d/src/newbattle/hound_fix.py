for n,f in FIG.items():
    p=f['p']
    if n[0]=='y':
        a=max(0,p['hR'][2]);p['hR']=T(3.05+.1*a,.15,-.05+.32*a);p['eR']=T(1,-.8,.2)
    if n[:4]=='dash':f['yaw']=50;p['hR']=T(2.55,2.6,1.75);p['eR']=T(1,-.8,.1)
VC=dict(d=15,z=7.4,t=6.55,h=10.6,x=-.1);I_=NS['I'];add_=NS['add']
for i in range(5):
    t=i/4;t=1-(1-t)**2;B_=dict(I_,hr=T(2,0,0),tr=T(4,0,-4-4*t),hd=T(4-10*t,0,4))
    add_(f'ha{i}',dict(B_,hR=T(2.9-.25*t,.3+1.0*t,-.1+3.1*t),eR=T(1,-.8+.7*t,-.2-1.2*t),spin=.9*i),18,VC)
    add_(f'hr{i}',dict(B_,tr=T(4,0,6*t),hL=T(2.75-.95*t,1.05+1.6*t,.05+2.0*t),eL=T(1,-.8,-.2)),18,VC)
FIG['front']['cam']=dict(muz=(1.75,.62,-.42),lens=17.5,look=(.20,.36,.02))
