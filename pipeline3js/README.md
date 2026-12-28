# HIGH-QUALITY 3D LOOK (three.js, approved reference: owner's Instagram reel, 2026-12-28). Trial scene: train on a collapsing trestle
Real-time style 3D rendered on the CPU: about 2 s/frame at 540p, 4-5 s/frame at 1080x1920. No AI credits.
- main.js: PBR materials with wx() = snow/dirt on up-facing parts + haze lit by the low sun; displaced mountains gnd(); instanced trees; every bridge timber falls on its own (beams/fallT); detailed steam locomotive; lit smoke billows (smk); snowfall (flk); bloom + colour grade; camera shots in cam(t) with hard cuts (CUT). Zuk = approved puppet/zuk3d cut-outs on a card lit like the scene.
- Set up: mkdir work folder; copy these files, pipeline/Poppins-Bold.ttf and puppet/zuk3d as zuk/; npm i three esbuild; npx esbuild main.js --bundle --minify --outfile=out.js
- Stills: node shot.js p 540 0,1.5,3 ; full: nohup node shot.js f 1080 all 0 10.5 24 ; sound: aud_train.py (run with PYTHONPATH=../pipeline)
- Textures: Poly Haven CC0 (weathered_planks, rock_face).
