rm -rf pv; FR=${1} OUT=/home/claude/bl/pv PREV=1 python3 anim_wojtek.py > pv.log 2>&1; grep -v "^Saved\|^Time\|^$\|Fra:\|^0" pv.log | tail -30; python3 sheet.py pv
