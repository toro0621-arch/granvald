import json,os
from PIL import Image
S='/home/claude/granvald/assets/sprites/'
A,B,C_='帝国軍 ファルケン中隊','盗賊団','男爵家・暁の同盟'
R=[('cal','caladrius','カラドリウス','エルンスト','第1話〜',A,'ショートブレード、マシンガン、ライフル、二段斬り','第1話の試作で動いて戦える機体。体は戦闘用の作り込み版。'),
('zekt','zekt','ゼクト','ブルーノ、オットーほか','第1話〜',A,'バトルアックス、ライフル','第1話の試作で戦える機体。盗賊・騎士・刺客などの機体は、これの色ちがい。'),
('cannon','cannon','ゼクト・キャノン','クラーラ','第2話〜',A,'マシンガン、キャノン','第5話の「城壁の砲台」は、これの色ちがい。'),
('lance','lance','ゼクト・ランス','レオ','第3話〜',A,'突撃槍、ライフル、ランスチャージ',''),
('schutze','schutze','ゼクト・シュッツェ','ニーナ','第4話〜',A,'拳銃、狙撃銃、一点狙撃',''),
('truck','truck','整備車両','マティアス','第1話〜',A,'機銃','第6話の「護送車」は、これの色ちがい。'),
('hound','hound','ハウンド','盗賊兵','第1話・第2話',B,'ドリルアーム、溶接機銃','第1話の試作で戦える機体。'),
('golmkai','golmkai','ゴルム改','ボルツ（ボス）','第1話・第2話',B,'ヘビーハンマー、拡散砲','背中の拡散砲は設定画に絵がないので、仮のデザイン。'),
('graywolf','graywolf','グラウヴォルフ','ゲルト（ボス）','第2話',B,'大鉈、ガトリング砲、狼牙断ち',''),
('acker','acker','アッカー','農民兵','第3話',C_,'くくり付けの猟銃','農作業用の機体。撃ってはいけない相手。'),
('eisenwacht','eisenwacht','アイゼンヴァハト','ディートリヒ（ボス）','第3話・第5話',C_,'斧槍、マスケット砲、鉄壁の構え',''),
('ehre','ehre','ゼクト・エーレ','ヨハン（ボス）','第4話',C_,'長剣、ライフル、名誉の突撃',''),
('esta','esta','エスタ（前衛）','同盟兵','第8話',C_,'盾打ち、カービン銃',''),
('esta_mortar','esta_mortar','エスタ（砲）','同盟の砲手','第8話',C_,'小銃、迫撃砲',''),
('esta_cap','esta_cap','エスタ（隊長機）','同盟の隊長（ボス）','第8話',C_,'軍刀、カービン銃、一斉射撃の号令','')]
out=[]
for k,f,n,p,e,g,w,t in R:
    SD='cat9' if os.path.exists(f'cat9/{k}_7.png') else 'cat8'      # cat9＝立ち姿と手を直した絵
    out.append(dict(k=k,n=n,p=p,e=e,g=g,w=w,t=t)); s=Image.new('RGBA',(2560,1600)); 
    for i in range(8): s.paste(Image.open(f'{SD}/{k}_{i}.png').convert('RGBA'),(i%4*640,i//4*800))
    s.save(f'zukan/{k}.webp',quality=84,alpha_quality=88,method=4); im=Image.open(f'{SD}/{k}_0.png').convert('RGBA'); im.resize((240,300),1).save(f'zukan/t_{k}.webp',quality=82)
    r=Image.open(S+f+'.webp').convert('RGBA'); r.thumbnail((900,900)); r.save(f'zukan/ref_{k}.webp',quality=86)
h=open('zukan.tpl.html').read().replace('__DATA__','[\n'+',\n'.join(json.dumps(o,ensure_ascii=False) for o in out)+']'); open('zukan/index.html','w').write(h); print(len(out))
