# 立体版の試作（Blender）

ゲーム本体（index.html）とは別の試作。2026-12-23。

- `pages/battle`：戦闘画面（カラドリウス対ゼクト）、`pages/walk`：移動の試作、`pages/e1map`：第1話の立体マップ（16×18マス）。`python3 -m http.server` で開く
- `src`：作るためのスクリプト。`/home/claude/proto` に置いて動かす前提。Python 3.13 に `pip install bpy==5.3.1` を入れて実行する
  - `mech.py`（ゼクトとカラドリウスのモデル・姿勢）、`anim.py`（攻撃などの動き）、`render.py <cal|zekt> 640 12 fr`、`walk.py <cal|zekt> 640 12 wf`（4方向の歩き）
  - `ground.py 1800 2200 26 g.png` / `... 1 ids.exr ids`（草地）、`trees.py`（木）
  - `e2.py 3816 1908 16 e2.png` / `... 1 e2_ids.exr ids` / `... 16 e2_top.png ext`（第1話のマップ）、`village2.py`（家など）
  - `pack.py fr`・`wpack.py`・`e2pack.py`（ページ用にまとめる）、`cutchar.py`・`cutstill.py`（カットイン）
- カメラは見下ろし22度の平行投影、1マス6.2。ids は木や家の後ろに機体を隠すためのデータ
- 機体は5種類（cal・zekt・hound・golm・truck）。`walk.py <名前> 560 12 wf3` → `newpack.py` で第1話のマップ用にまとめる（先に `e2pack.py`）
- まだないもの：ハウンド・ゴルム改・整備車両の攻撃の動き、マップの上での戦闘

## マップと戦闘アニメのつなぎ（2026-12-23、ユーザーの希望）

- 戦闘はマップの上でせず、戦闘アニメの画面に分ける
- マップ（`e1map/index.html`）が命中・ダメージを計算し、`e1map/battle/index.html`（iframe）に postMessage で渡して再生する。終わったらマップに戻って HP を減らす
- 今はカラドリウス対盗賊のゼクトだけ。戦闘の背景は草地だけ
- 戦闘のカット割り（ユーザーの希望。味方がずっと後ろ姿にならないように）：後ろ姿の引き → 正面カット（構え `gd`／ライフル `rf`）→ 後ろから攻撃 → 反撃 → 締めの正面カット（無事 `wn`、撃破は炎を背に、HP半分未満は片膝 `kn`）。正面カットは `front.py 640 800 12 ff` → `fpack.py`、背景は `plate.py`
- カットイン（パイロットの顔）の絵は変形させない（目がゆがむと指摘された）。普通の攻撃では出さず、必殺技だけに使う案

## 広いマップ（2026-12-24、ユーザーの希望「まだ狭い」）

- 第1話の立体マップを 16×18 → 24×28マスにし、マップの外にも畑・森・山が続くようにした。移動力は「ゲームの値＋3」
- `e3.py 5760 3180 1 e3_ids.exr ids` → `e3.py 5760 3180 14 e3_full.png`（6枚に分けて描く。約20分）→ `e3pack.py`。下描きは `e3.py 1920 1060 3 e3_pv.png`（約1分）。村は `village3.py`
- 確認は `big1.js`・`big2.js`・`mp9.js`
