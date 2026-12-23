"""ゲームの会話データ（docs/voice の元になる d.json）から、ElevenLabs 用のボイスシナリオ（txt）を作る。
使い方：python3 tools/voice_script.py <d.json> <出力フォルダ>
json は `node tools/dump_dialog.js d.json`（リポジトリの一番上で実行）で書き出す。"""
import json,os,re,shutil,sys
d=json.load(open(sys.argv[1]));out=sys.argv[2]
KAN=['','一','二','三','四','五','六','七','八']
# 本編に入れる戦闘中の会話の順。残りは「戦い方で変わる会話」へ
ORDER={'e1':['zekt','boss'],'e2':['zekt','radio','reinforce','boltz','meet','boltzDown','bossLeo','boss'],
'e3':['peasant','eye','reinforce','bossLeo','boss'],'e4':['first','arrive','meet','arrive2','panic','bossNina','bossLeo','boss'],
'e5':['nina','return','bossLeo','bossNina','boss'],'e6':['nina','convoyHit','ambush','convoyHalf','boss'],
'e7':['more','nina','leo','fuse','clara','boss','last'],'e8':['nina','otto','leo','carts','konoe','boss']}
GOAL={'e1':'勝利条件は、敵の全滅、またはゴルム改の撃破。敗北条件は、カラドリウスの撃墜。',
'e2':'勝利条件は、頭目の機体、グラウヴォルフの撃破。敗北条件は、カラドリウス、またはレオ機の撃墜。',
'e3':'勝利条件は、騎士団長ディートリヒの機体の撃破。敗北条件は、カラドリウスの撃墜、または、農民兵の機体を一機でも撃墜すること。',
'e4':'勝利条件は、ヨハンの機体、ゼクト・エーレの撃破。敗北条件は、ニーナの機体の撃墜、またはカラドリウスの撃墜。',
'e5':'勝利条件は、騎士団長ディートリヒの機体の撃破。敗北条件は、カラドリウスの撃墜。',
'e6':'勝利条件は、敵の全滅、または刺客のかしらの機体の撃破。敗北条件は、護送車の撃墜、またはカラドリウスの撃墜。',
'e7':'勝利条件は、六ターン目の敵フェイズが終わるまでに、ベルトルトの機体を撃破すること。敗北条件は、倉庫の爆破、またはカラドリウスの撃墜。',
'e8':'勝利条件は、同盟の隊長の機体をしりぞかせること、または、同盟の機兵をすべて動けなくすること。敗北条件は、カラドリウスの撃墜。'}
R=[(r'第2話','第二話'),(r'第3話','第三話'),(r'第4話','第四話'),(r'第5話','第五話'),(r'第6話','第六話'),(r'第7話','第七話'),(r'第8話','第八話'),(r'頭（かしら）','かしら'),(r'殿（しんがり）','しんがり'),(r'刺客の頭','刺客のかしら'),
(r'598年','五百九十八年'),(r'27年','二十七年'),(r'3世','三世'),
(r'封蝋の主','ふうろうのぬし'),(r'封蝋','ふうろう'),(r'蝋','ろう'),(r'兵站','へいたん'),(r'翠玉妃','すいぎょくひ'),(r'黎明','れいめい'),
(r'囮','おとり'),(r'騙って','かたって'),(r'刺客','しかく'),(r'妃(?!殿下)','きさき'),(r'半刻','はんとき'),(r'民草','たみくさ'),
(r'(?<![農平国人])民(?![家間])','たみ'),(r'この一月','このひとつき'),(r'一月かけ','ひとつきかけ'),(r'三艘','さんそう'),(r'小舟','こぶね'),
(r'兵を退かせて','兵をひかせて'),(r'退かせる','しりぞかせる'),(r'退かれた','ひかれた'),(r'退き','ひき'),(r'退い','しりぞい'),(r'退け','しりぞけ'),
(r'金目','かねめ'),(r'(?<![お力借])金(?!の線|貨|庫)','かね'),(r'お上','おかみ'),(r'奴','やつ'),
(r'(?<![領当城い])主(?=のため|に(?!し)|の見栄)','あるじ'),(r'家名','かめい'),(r'紅い','あかい'),(r'陽に','ひに'),(r'懐(?!か)','ふところ'),
(r'刃','やいば'),(r'脆い','もろい'),(r'撒かれ','まかれ'),(r'軋み','きしみ'),(r'発った','たった'),(r'逝った','いった'),(r'鍬','くわ'),
(r'灯って','ともって'),(r'東は空で','東はからで'),(r'空になって','からになって'),(r'外れ','はずれ'),(r'機兵が七。','機兵が、なな。'),
(r'懐かしい方','懐かしいかた'),(r'何と(?=。|？)','なんと'),(r'理由は――','理由は、'),(r'――','……'),(r'　完$','、完。'),(r'[―─]','')]
used={}
REG={};VMAP={};BATCH={}  # ゲーム用：同じ人の同じセリフは1つの番号を使い回す
def yomi(who,t):
    if who=='ボルツ':t=re.sub(r'(?<!船)頭(?!（|目)','かしら',t)
    for a,b in R:
        for m in re.finditer(a,t):used.setdefault(m.group()+'→'+b,[]).append(t[max(0,m.start()-6):m.end()+6])
        t=re.sub(a,b,t)
    return t
for n,(k,s) in enumerate(d.items(),1):
    o=[f'機甲戦線グランヴァルド　帝国編　第{KAN[n]}話「{s["name"]}」',''];main=o;cast=[];num=0
    def emit(ls):
        global num
        for l in ls:
            w=l['who'];t=l['text']
            if w=='作戦目標':w='ナレーション';t=GOAL[k]
            elif not w:
                w='ナレーション';m=re.fullmatch(r'― (.+) ―',t)
                if m:
                    t=re.sub(r'（(.+)）',r'、\1',m.group(1));main.extend([f'■ {t}','']);t+='。'
            elif re.fullmatch(r'[…。]+',t):main.extend([f'（{w}、黙る）','']);continue
            for p,q in(('（小声で）','小声で'),('（通信）','通信ごしに')):
                if t.startswith(p):t=t[len(p):];main.append(f'（{q}）')
            m=re.fullmatch(r'（(.+)）',t)
            raw=l['text'];mode=main[-1] if main[-1] in('（小声で）','（通信ごしに）') else ''
            if m:
                t=m.group(1);mode='（小声で）' if w=='エルザ' else '（心の声）';t+='' if t[-1] in '。！？…' else '。';main.append('（小声で）' if w=='エルザ' else '（心の声）')
            if w not in cast:cast.append(w)
            y=yomi(w,t);key=(w,y,mode)
            if key in REG:i=REG[key];note='（録音ずみの使い回し）'
            else:
                num+=1;i=REG[key]=f'{k}_{num:03d}';note='';BATCH.setdefault((k,w),[]).append((i,y))
            VMAP.setdefault(k,[]).append({'id':i,'who':w,'mode':mode.strip('（）'),'src':raw})
            main.extend([f'@@{i}{note}',f'{w}：{y}',''])
    T={t['id']:t for x in('talks','events','meet','down','hp') for t in s[x]}
    def head(x):main.extend([x,''])
    head('【戦いの前】');emit(s['pre']);head('【戦いの始まり】');emit(s['start']);head('【戦いの中】')
    for i in ORDER[k]:emit(T.pop(i)['lines']);head('（間）')
    if s.get('retreat'):emit(s['retreat']['lines'])
    head('【決着】');emit(s['bossDown']);head('【戦いのあと】');emit(s['epilogue'])
    head('【戦い方で変わる会話】')
    for i,t in T.items():head('■ ほかの仲間が先にボスと戦ったとき');assert i=='bossOther',i;emit(t['lines'])
    if s['allDown'] and s['allDown']!=s['bossDown']:head('■ 敵を全滅させて勝ったとき');emit(s['allDown'])
    head('■ カラドリウスが撃墜されたとき');emit(s['lose'])
    N={'leo':'レオ機が撃墜されたとき','acker':'農民兵を撃墜してしまったとき','schutze':'ニーナ機が撃墜されたとき','convoy':'護送車が撃墜されたとき','time':'時間切れになったとき'}
    for a,b in s['loseBy'].items():head('■ '+N[a]);emit(b)
    o[2:2]=['登場人物','、'.join(cast),'']
    save=lambda path,ls:open(path,'w',encoding='utf-8').write('\n'.join(ls).rstrip()+'\n')
    save(f'{out}/voice-empire-0{n}.txt',[x for x in o if not x.startswith('@@')])
    os.makedirs(f'{out}/game',exist_ok=True)
    save(f'{out}/game/number-empire-0{n}.txt',[f'［{x[2:]}］' if x.startswith('@@') else x for x in o])
# イレブンラボに貼る用：話×人ごと。長いものは LIM 字くらいで分ける。番号は batches.json
LIM=700;bat={};shutil.rmtree(f'{out}/game/paste',ignore_errors=True)
for (k,w),ls in BATCH.items():
    parts=[[]]
    for i,y in ls:
        if parts[-1] and sum(len(b) for _,b in parts[-1])+len(y)>LIM:parts.append([])
        parts[-1].append((i,y))
    if len(parts)>1 and sum(len(b) for _,b in parts[-1])<150:
        last=parts.pop();parts[-1]+=last
    os.makedirs(f'{out}/game/paste/{k}',exist_ok=True)
    for j,q in enumerate(parts,1):
        f=f'{k}_{w}'+(f'_{j}' if len(parts)>1 else '')
        save(f'{out}/game/paste/{k}/{f}.txt',[x for _,y in q for x in(y,'')]);bat[f]=[i for i,_ in q]
json.dump(bat,open(f'{out}/game/batches.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(VMAP,open(f'{out}/game/voice-map.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
if '-v' in sys.argv:
    for a,b in used.items():print(a,len(b),b[:9])
