import json
r=json.load(open('/home/claude/proto/talk/ext.json'))
X={'e1':{1:[7,10,70,76],2:[36,71],4:[15,16,62,73]},
'e2':{1:[14,61,141,148,153],2:[163,167],3:[73,84,155,169],4:[39,100,103,104,130,131,157]},
'e3':{1:[14,33,47,86,97],2:[11,44,102],3:[35,105,106],4:[60]},
'e4':{1:[50,121,127],2:[45,67],3:[73,147],4:[77,91,93,119,136]},
'e5':{1:[84,153],2:[62],3:[57,70,74,112,140,142],4:[17,20]},
'e6':{1:[49,55,167,169,172,176],2:[139],3:[178],4:[63,86,115,123,141,144]},
'e7':{1:[71,112,119,127,195,201],2:[58,106,141]},
'e8':{1:[114,130,195],4:[55,75,198]}}
def w(x,o):
    if isinstance(x,dict):
        if 'text' in x: o.append(x)
        else: [w(v,o) for v in x.values()]
    elif isinstance(x,list): [w(v,o) for v in x]
F=r['FACE']; out=[]
for e,v in r['o'].items():
    o=[]; w(v['sec'],o)
    for k,l in X[e].items():
        for i in l: assert o[i]['who']=='エルンスト',(e,i); o[i]['ex']=k
    def L(ls,**first):
        q=[]
        for x in ls:
            d={'t':x['text']}
            if x['who']: d['w']=x['who']
            for a,b in(('narr','n'),('bg','bg'),('music','m'),('mark','mk'),('onmap','om'),('solid','sl'),('ex','x')):
                if x.get(a): d[b]=x[a]
            q.append(d)
        return q
    S=v['sec']; mu=v['music']
    pre=L(S['pre']); pre[0]['m']=mu['pre']
    st=L(S['start'])
    if not v['startSolid']:
        for d in st:
            if not d.get('sl') and not d.get('bg'): d['om']=1
    st[0].setdefault('m',mu['start'])
    mid=[]; seen=set()
    def add(ls,m='player'):
        if not ls or isinstance(ls,str): return
        k=json.dumps(ls,ensure_ascii=False)
        if k in seen: return
        seen.add(k); q=L(ls); q[0]['cut']=1; q[0].setdefault('m',m)
        q[0]['reset']=1
        for d in q:
            if not d.get('bg'): d['om']=1
        mid.extend(q)
    for k in('events','talks','meetTalks','hpTalks','retreat'):
        for t in S.get(k,[]): add(t['lines'])
    add(S.get('bossDown')); add(S.get('allDown'))
    for t in(S.get('downTalks') if isinstance(S.get('downTalks'),list) else [{'lines':x} for x in (S.get('downTalks') or {}).values()]): add(t['lines'])
    for x in(S.get('loseBy') or {}).values(): add(x)
    add(S.get('lose'))
    ep=L(S['epilogue']); ep[0].setdefault('m',mu['end'])
    out.append(dict(id=e,ep=v['ep'],name=v['name'],pre=pre+st,mid=mid,end=ep))
fs=sorted({F[d['w']] for e in out for k in('pre','mid','end') for d in e[k] if d.get('w') in F})
miss={d['w'] for e in out for k in('pre','mid','end') for d in e[k] if d.get('w') and d['w'] not in F}
print(len(fs),fs,miss,[(e['id'],len(e['pre']),len(e['mid']),len(e['end']),sum(1 for d in e['mid'] if d.get('cut'))) for e in out],max(len(d['t']) for e in out for k in('pre','mid','end') for d in e[k]))
print('曲',{d['m'] for e in out for k in('pre','mid','end') for d in e[k] if d.get('m')},[d['bg'] for e in out for k in('pre','mid','end') for d in e[k] if d.get('bg') and d['bg'] not in r['BG']])
print([(e['id'],k,i) for e in out for k in('pre','mid','end') for i,d in enumerate(e[k]) if d.get('bg')=='map' and not d.get('mk')])
json.dump(dict(E=out,F={k:v for k,v in F.items() if v in fs},P=r['MAP_PLACES']),open('/home/claude/proto/e2page/talk/data.json','w'),ensure_ascii=False,separators=(',',':'))
