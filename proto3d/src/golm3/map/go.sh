cd /home/claude/z/gm; [ -f rig.pkl ] || python3 rigg.py | tail -1
python3 grun.py walk walk.json | grep -v RIV; python3 ghit.py walk | cut -c1-260
mkdir -p sp/w; ln -sf $PWD/page.html sp/w/index.html; for f in golm.glb color.jpg orm.jpg ref.jpg; do ln -sf /home/claude/z/gz/web/$f sp/w/$f; done; cp walk.json sp/w/run.json
