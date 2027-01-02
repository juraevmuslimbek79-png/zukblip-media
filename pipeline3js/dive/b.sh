cd /home/claude/dive; npx esbuild main.js --bundle --minify --outfile=out.js 2>&1 | grep -A6 -i error
rm -rf p; node shot.js p ${W:-540} $1 && python3 sheet.py p a.jpg ${N:-5} ${Z:-360}
