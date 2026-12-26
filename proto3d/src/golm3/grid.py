import sys,cv2
f,x0,y0,x1,y1,k,out=sys.argv[1],*map(int,sys.argv[2:7]),sys.argv[7]
im=cv2.imread('ref/'+f+'.jpg')[y0:y1,x0:x1];im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC);o=im.copy()
for x in range((x0+9)//10*10,x1,10):
    M=x%50==0;cv2.line(o,((x-x0)*k,0),((x-x0)*k,o.shape[0]),(255,120,0) if M else (200,200,90),2 if M else 1)
    if x%20==0:cv2.putText(o,str(x),((x-x0)*k+2,12),0,.42,(255,0,255),1,cv2.LINE_AA)
for y in range((y0+9)//10*10,y1,10):
    M=y%50==0;cv2.line(o,(0,(y-y0)*k),(o.shape[1],(y-y0)*k),(255,120,0) if M else (200,200,90),2 if M else 1)
    if y%20==0:cv2.putText(o,str(y),(1,(y-y0)*k-2),0,.42,(255,0,255),1,cv2.LINE_AA)
cv2.imwrite(out,cv2.addWeighted(o,.42,im,.58,0))
