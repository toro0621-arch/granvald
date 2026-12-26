"""奥へ走る・歩く向き（3・5）だけの、盾を前腕に寄せた構え。GAIT=map|walk python3 runfront.py '{"A":{sn,su,g,el}}' → sp/f_A/run.json"""
import sys,json,os;V_=json.loads(sys.argv[1]);sys.argv=['x']
from run import *
import run
N=48;B_='w' if os.environ.get('GAIT')=='walk' else 'r'
for name,v in V_.items():
    D='sp/f_'+name;os.makedirs(D,exist_ok=True)
    for f in os.listdir('sp/'+B_):
        if f!='run.json' and not os.path.lexists(D+'/'+f):os.symlink(os.path.abspath('sp/'+B_+'/'+f),D+'/'+f)
    run.RUNS.update({k:v[k] for k in('sn','su','g','el')});O=json.load(open('sp/'+B_+'/run.json'));run.WR.clear()
    for n in O['q']:O['q'][n]=[]
    for i in range(N):
        W,pos=pose(2*i/N)
        for n in O['q']:
            a=PIV[n][1];q=((W[a].inverted() if a else M.Identity(3))@W[n]).to_quaternion();q=[round(q.x,4),round(q.z,4),round(-q.y,4),round(q.w,4)];L=O['q'][n]
            if L and sum(a*b for a,b in zip(q,L[-4:]))<0:q=[-c for c in q]
            L+=q
    json.dump(O,open(D+'/run.json','w'),separators=(',',':'));print(name,'手首',round(max(run.WR)))
