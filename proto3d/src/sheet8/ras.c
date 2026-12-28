#include <math.h>
void ras(const float*P,int n,int W,int H,float*z,int*id){for(int k=0;k<n;k++){const float*a=P+k*9,*b=a+3,*c=a+6;float d=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]);if(fabsf(d)<1e-9)continue;
int x0=floorf(fminf(a[0],fminf(b[0],c[0]))),x1=ceilf(fmaxf(a[0],fmaxf(b[0],c[0]))),y0=floorf(fminf(a[1],fminf(b[1],c[1]))),y1=ceilf(fmaxf(a[1],fmaxf(b[1],c[1])));if(x0<0)x0=0;if(y0<0)y0=0;if(x1>=W)x1=W-1;if(y1>=H)y1=H-1;
for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){float u=((x-a[0])*(c[1]-a[1])-(c[0]-a[0])*(y-a[1]))/d,v=((b[0]-a[0])*(y-a[1])-(x-a[0])*(b[1]-a[1]))/d;if(u<-1e-4||v<-1e-4||u+v>1.0001)continue;float q=a[2]+u*(b[2]-a[2])+v*(c[2]-a[2]);if(q>z[y*W+x]){z[y*W+x]=q;id[y*W+x]=k;}}}}
