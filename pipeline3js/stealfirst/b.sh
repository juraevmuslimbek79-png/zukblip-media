cd /home/claude/w3/stealfirst; python3 mk2.py && grep -v "^import TL" shots.js > s2.js; (echo "import TL from './tl.json';"; cat head.js world.js actors.js sets.js s2.js) > main.js; npx esbuild main.js --bundle --minify --outfile=out.js 2>&1 | grep -A6 ERROR
rm -rf p; node shot.js p ${W:-540} $1 2>&1 | grep -v "GL Driver" | cut -c1-700 | head -${2:-20}; python3 sheet.py p a.jpg ${N:-4} 480
