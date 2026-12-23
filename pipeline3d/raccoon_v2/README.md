# RACCOON v2: clean blue/teal cartoon-3D look (faceted raccoon, 3D sets, white/yellow captions)
Restore: cp -r pipeline3d/raccoon_v2 /home/claude/jobs2 . Sprites (sp/) and background plates (pl_*.png) are ready to use.
Voice/sound come from pipeline/v/jobs (vo_build2.py + retime.py, aud_jobs.py), see ../raccoon/README.md.
Preview: python3 comp.py sheet <t,...>  Render: comp.py render 0 2 and render 1 2, then concat + mix (~4 min each).
New backgrounds: add S_<name> to sets.py, run SET=<name> Q=1 SPP=40 python3 sets.py (~4 min each). New outfits: body.py, hats/props: props.py.
Expressions: n sh an sad sm ha sl, mouth levels 0-4. Captions are automatic from vo.json.
