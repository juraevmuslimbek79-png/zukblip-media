# THE 3D LOOK FOR EVERY 3D DAY (owner approved 2026-12-29: "zooor, endi shunaqa stilda qil"). Replaces the Blender look.
Watch demo_train.mp4 (contact sheet) first: that is the quality bar. The train is only an example: build the set, props and shots of TODAY'S story to the same standard. Do not reuse the train scene as a video.
Quality bar: PBR materials with wear (wx()), detailed hero object (dozens of parts, no plain boxes), real depth with haze, a clear light idea (low sun, lamps, night windows), weather or particles that fit the place (snow, dust, rain, steam, confetti), bloom + colour grade, and one big physical event (something falls, breaks, bursts, floods).
Daily recipe:
1. bash pipeline3js/setup.sh <name>; edit main.js. For stories in other places replace snow by dust/wetness in wx(), change airCol() colours, SUN, terrain and trees. More CC0 textures: https://dl.polyhaven.org/file/ph-assets/Textures/jpg/1k/<slug>/<slug>_<diff|nor_gl|rough>_1k.jpg (works with curl).
2. VO: Speko lines -> pipeline/vo_build2.py (gaps .15) -> pipeline3d/retime.py -> vo.json; shot starts = line starts. Cut or strong camera move every 2-3 s, 8-12 shots, several sets if the story needs them. Zuk (puppet/zuk3d cards) large in frame in most shots, pose change every 1-2.5 s, talking = swap calm/talk/oh by voice loudness. Other people and animals: real 3D models built in code, not sticks.
3. Frame 0 = money shot, large, moving. Signs, one-word captions (y~1375 of 1920) and the SUBSCRIBE button (y~1555, last 4 s): draw them on a 2D canvas over the WebGL frame, same style as puppet/blow.html.
4. Stills at 540 for every shot -> python3 sheet.py p a.jpg 4 480 -> fix -> full render 1080 at 24 fps in the background (4-6 s/frame; about 60-75 min for a 35 s voice track; use width 720 if it would take over 90 min). One render at a time, 2 cores only.
5. Sound: aud_train.py shows synthesized effects; mix with the voice. Play the 24 fps frames at 30 fps and atempo=1.25 (see puppet/finish2d.sh).

Real-time style 3D rendered on the CPU: about 2 s/frame at 540p, 4-5 s/frame at 1080x1920. No AI credits.
- main.js: PBR materials with wx() = snow/dirt on up-facing parts + haze lit by the low sun; displaced mountains gnd(); instanced trees; every bridge timber falls on its own (beams/fallT); detailed steam locomotive; lit smoke billows (smk); snowfall (flk); bloom + colour grade; camera shots in cam(t) with hard cuts (CUT). Zuk = approved puppet/zuk3d cut-outs on a card lit like the scene.
- Set up: mkdir work folder; copy these files, pipeline/Poppins-Bold.ttf and puppet/zuk3d as zuk/; npm i three esbuild; npx esbuild main.js --bundle --minify --outfile=out.js
- Stills: node shot.js p 540 0,1.5,3 ; full: nohup node shot.js f 1080 all 0 10.5 24 ; sound: aud_train.py (run with PYTHONPATH=../pipeline)
- Textures: Poly Haven CC0 (weathered_planks, rock_face).

# BALLPARK + CARTOON PEOPLE TEMPLATE (best starting point, 2026-12-29): pipeline3js/potato/
Whole 38 s story with 18 shots. Start from it: bash pipeline3js/setup.sh <name>, then copy potato/* (and potato/tex/*) over the work folder, edit shots.js, run `bash b.sh 0,1.5,3` (joins the parts into main.js, builds, stills + contact sheet a.jpg; fix the cd path at its top; W=1080 and N=columns).
- world.js: twilight ballpark (striped grass + dirt + chalk in one shader, moving grass blades, stands with ~2,000 bobbing fans, roof lamps, ads, scoreboard, light towers, trees). wx() = material with haze, rim light, bump.
- actors.js: person({shirt,pants,cap,skin,num,belly,stache,helmet,mask..}) = jointed 3D cartoon people; .set({p,y,lean,aL,aR,lL,lR,m(outh),mood,wide,hd,gz}). Props: potato (uP = how much is peeled, uR = roundness), baseball, mitts, banner, 50-potato sack. zk(pose,...) in shots.js = Zuk card, returns a function that gives the 3D position of his hand. Pose 'T' = lip-sync.
- sets.js: night kitchen (KIT, x=300), manager's office (OFF, x=600), dust, confetti, fireworks.
- shots.js: SH list [start, (local time, 0..1, t) => [camera, target, fov, shake]], SG = signs, captions from tl.json (lines + env = loudness per 1/24 s). Hide/show is automatic.
- Speed: ~1 s/frame at 540, ~3 s/frame at 1080. Canvas textures need the Poppins font first (index.html loads it before out.js). In shots looking at +z, screen right is -x.

# DAYLIGHT 1915 FIELD + BIPLANE TEMPLATE (2026-12-31): pipeline3js/grapefruit/
Sunny Florida ballpark: wooden grandstand with bunting and waving flags, 330 palms, beach + ocean (looks great from the air), old-time crowd in straw hats. Start: setup.sh <name>, copy potato/* and then grapefruit/* into the work folder (tex into tex/), then `python3 patch.py && python3 mk.py && bash b.sh 0,1.5,3` (fix the cd path in b.sh). patch.py turns the potato files into world/actors/sets.js, mk.py joins helpers + story.js (the shots) + signs into shots.js.
- plane.js: detailed open pusher biplane PL (plane(pos,[yaw,pitch,roll],t)), seated pilot RUTH with goggles and flying scarf, wicker basket, grapefruit GF, wedges() + drops() burst, peel hat HAT, half fruit HALF.
- zk(...,{wet:1}) = Zuk covered in juice splats (wetT paints them on his picture); {tilt:.35} for shots from above; lens(t) = juice on the camera glass.
- Falling hero object: dist 2 m from the camera, below the sign (sign covers y 230-400 of 1920).

# 1911 CITY BALLPARK + RUNNING ZUK TEMPLATE (2027-01-02): pipeline3js/stealfirst/ (BEST START for sports stories)
Start: setup.sh <name>, copy potato/* (with tex/) then stealfirst/* over the work folder (world/actors/sets.js are already final: no patch.py run needed), fix the cd path in b.sh, edit story.js (shots) + signs.js, `bash b.sh 0,1.5,3`.
- zrun(pose,pos,h,t,{ph,lean,flip,S,L}) = Zuk RUNS: his own picture from the hem up, drawn swinging legs, his own boots. ph = stride phase (t*3 = sprint), flip = run to screen left. Returns the same hand function as zk().
- Cast: P1-P4 (white/blue), CAT catcher, MGR big angry manager, UMP umpire, BUD + BAT (grey/red). trail(f,t,t0) = dust behind a runner, arrow(k,a,b,hi,u,t) = marching dashed arrows for an aerial plan shot, steam() = angry steam, BAG = '1ST' base, BN = rule banner.
- Look at +z so the full grandstand is behind the action (screen right = -x). Keep feet above y 1300 of 1920 in running shots (the caption covers y 1290-1400).
- Scoreboard at (-20,11,-66): trees near it are removed. ~3 s/frame at 1080.
