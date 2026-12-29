# bash pipeline3js/setup.sh <name>  -> ready work folder /home/claude/w3/<name> (copy of the train scene to rebuild into today's story)
set -e; D=$(dirname "$(readlink -f "$0")"); O=/home/claude/w3/$1; mkdir -p $O; cp -rn $D/{main.js,index.html,shot.js,sheet.py,tex} $O/; cp $D/../pipeline/Poppins-Bold.ttf $O/; ln -sfn $D/../puppet/zuk3d $O/zuk
cd $O; [ -f package.json ] || npm init -y >/dev/null; npm i three@0.188 esbuild >/dev/null 2>&1; npx esbuild main.js --bundle --minify --outfile=out.js 2>&1 | grep -A3 ERROR || echo "ready: $O"
