python3 pv.py $1 $2 2>&1 | grep "Err\|MISS\|RIV\|PIT\|line \|(.*, .*)$" | grep -v render
