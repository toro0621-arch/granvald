python3 pv.py $1 $2 2>&1 | grep -v "render\|Saved\|Fra:\|^Time\|^$" | tail -25
