set -e
S=${S:?set S to a scratch folder}; N=$1; END=$2; cd /home/claude/zukblip-media/puppet; rm -rf $S/f; time node ../pipeline2d/render2d.js $N.html $S/f $END 24; ls $S/f | wc -l; cd ../pipeline/v/$N/out
ffmpeg -v error -y -framerate 30 -i $S/f/f%04d.jpg -i mix.wav -filter_complex "[1:a]atempo=1.25,loudnorm=I=-14:TP=-1.5[a]" -map 0:v -map "[a]" -c:v libx264 -preset medium -crf 19 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest $N.mp4
ffprobe -v error -show_entries format=duration,size:stream=width,height,r_frame_rate -of csv $N.mp4
ffmpeg -v error -y -i $N.mp4 -vf "select='eq(n,0)+eq(n,30)+eq(n,95)+eq(n,150)+eq(n,205)+eq(n,216)+eq(n,250)+eq(n,275)+eq(n,330)+eq(n,350)+eq(n,365)+eq(n,430)+eq(n,520)+eq(n,545)+eq(n,640)+eq(n,712)',scale=360:-1,tile=8x2" -frames:v 1 $S/final.jpg
