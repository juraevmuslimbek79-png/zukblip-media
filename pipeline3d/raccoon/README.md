# RACCOON "4 types" format (2D puppet animation from Blender fur sprites over CC0 photo panoramas)
Restore: cp -r pipeline3d/raccoon /home/claude/jobs (sprites in sp/ are ready, no need to re-render). Paths are absolute: /home/claude/jobs.
Backgrounds: download needed panoramas to pano/<slug>.jpg from https://dl.polyhaven.org/file/ph-assets/HDRIs/extra/Tonemapped%20JPG/<slug>.jpg (CC0; slugs in PD in comp.py).
Voice: Speko Puck lines -> vo_build2.py + retime.py into pipeline/v/jobs. Sound: pipeline/aud_jobs.py (music + SFX by scene time).
New video: new script + new shots.py scenes (times = word times), then comp.py sheet <t,...> to check, comp.py render 0 2 and render 1 2, concat + mix.
New outfits: body.py B_<name>, hats/props: props.py. Expression sprites h_an*/h_sad* are swapped by name; EXS in comp.py already maps them correctly.
