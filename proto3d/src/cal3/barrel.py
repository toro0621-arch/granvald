import json,math
B=json.load(open('/home/claude/cal3d/bt.json'))['f']
for n in('v12','v13','v14','v18','v24','t0','t1','t2','t3','t4','t5'):
    p=B[n]['pt'];a,b=p['base'],p['tip'];x=(b[0]-a[0])*800;y=(b[1]-a[1])*1000;print(n,'銃口',round(b[0]*800),round(b[1]*1000),'上向き',round(math.degrees(math.atan2(-y,-x)),1),end=' | ')
print()
