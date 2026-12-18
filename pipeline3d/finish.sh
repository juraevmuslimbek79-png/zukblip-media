# bash finish.sh <name> <framesdir>
set -e; cd /home/claude/bl
[ -f low24.mp4 ] || ffmpeg -v error -y -framerate 12 -i $2/f%04d.png -vf "minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" -crf 14 low24.mp4
[ -n "$NODECUT" ] || python3 decut.py $1 $2
cd /home/claude/zukblip-media/pipeline; python3 /home/claude/bl/comp_anim.py $1 /home/claude/bl/low24.mp4
ffmpeg -v error -y -i v/$1/out/$1_raw.mp4 -filter_complex "[0:v]setpts=PTS/1.25[v];[0:a]atempo=1.25,loudnorm=I=-14:TP=-1.5[a]" -map "[v]" -map "[a]" -r 30 -c:v libx264 -preset medium -crf 23 -maxrate 12M -bufsize 24M -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart v/$1/out/$1.mp4
ffprobe -v error -show_entries format=duration,size -of csv v/$1/out/$1.mp4
