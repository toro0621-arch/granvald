"""届いた声（<人>/bt_*.mp3 と 番号とセリフ一覧.txt）を、人ごとに1つの .dat にまとめる。
使い方: python3 packvoice.py <声のフォルダ> <台本.txt（漢字の本文）> <出力フォルダ>
前後の無音を切り、96kbps にする（音量は変えない）。.dat = 見出しの長さ4バイト + 見出し(JSON) + mp3 をつなげたもの。lines.json も作る"""
import sys,re,glob,os,subprocess,json,struct
A,S,O=sys.argv[1:4]; os.makedirs(O,exist_ok=True)
lst=open(glob.glob(A+'/*.txt')[0],encoding='utf-8-sig').read()
star={m[1] for m in re.finditer(r'^★ (bt_\w+)',lst,re.M)}; ids=re.findall(r'^(?:★ )?(bt_\w+)　',lst,re.M)
txt=dict((m[1],m[2]) for m in re.finditer(r'^(bt_\w+)　(?:[^：\n]*：)?☆?(.*)$',open(S).read(),re.M))
files={re.search(r'bt_\w+',os.path.basename(f))[0]:f for f in glob.glob(A+'/*/*.mp3')}
who={}; L={}; tot=0
for i in ids:
    c=i.split('_')[1]; b=re.sub(r'_b$','',i)
    assert b in txt,i; assert (i in files)!=(i in star),i
    L.setdefault(c,{})[i[3+len(c)+1:]]=[txt[b],1 if i in files else 0]
    if i in files: who[c]=os.path.basename(os.path.dirname(files[i]))
for c,q in L.items():
    H={};D=b''
    for k,(t,v) in q.items():
        if not v: continue
        f=files[f'bt_{c}_{k}']
        af='silenceremove=start_periods=1:start_threshold=-46dB:start_silence=0.02,areverse,silenceremove=start_periods=1:start_threshold=-46dB:start_silence=0.06,areverse'
        r=subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','1','-ar','44100','-b:a','96k','-map_metadata','-1','-id3v2_version','0','-f','mp3','pipe:1'],capture_output=True,check=True).stdout
        assert len(r)>3000,f; H[k]=[len(D),len(r)]; D+=r
    h=json.dumps(H).encode(); open(f'{O}/{c}.dat','wb').write(struct.pack('<I',len(h))+h+D); tot+=len(D)
json.dump({'who':{n:c for c,n in who.items()},'L':L},open(O+'/lines.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(L),'人',sum(len(q) for q in L.values()),'行 声あり',sum(v for q in L.values() for _,v in q.values()),round(tot/1e6,1),'MB'); print({c:os.path.getsize(f'{O}/{c}.dat')//1024 for c in L})
