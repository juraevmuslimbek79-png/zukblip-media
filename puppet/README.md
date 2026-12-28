# ZUK PUPPET: the approved look (owner, 2026-12-28). Use this Zuk in every video.
The owner rejected the simple code-drawn Zuk (pipeline2d/toon2d.js) and flat stick billboards: Zuk must look exactly like the picture in pipeline2d/ref. No paid AI image/video credits (vidIQ, Higgsfield, Kling, Figma): the owner forbade spending them. Voice via Speko stays as before.
- zuk3d/*.png + meta.json: cut-out poses calm, talk, oh, point, shock, laugh, angry, shrug (about 1370 px tall, transparent). Made from zuk3d/sheet.png with cut.py.
- puppet.js: puppet(c,{pose,x,y(feet),s,t,since,e(voice loudness 0..1 per frame),lean,flip,tint}) = lip-sync by swapping heads (calm/talk/oh/point/shrug), breathing, bending, squash on every pose change, colour tint from the scene lights. shadowP() = contact shadow.
- demo_trial.html: complete working example (shots, camera moves, blur, dust, vignette, captions, laptop screen change). It loads an assets.js: const SRC={name:dataURL,...}, META=<meta.json>, ENV=[loudness per 1/24 s from the vo wav, divided by its 92nd percentile, max 1].
- Render: node ../pipeline2d/render2d.js <page>.html <outdir> <seconds> 24 (stills: add 0,0.7,1.5). Takes about a minute.
Daily video recipe:
1. Backgrounds must match this quality, without credits: build each set in Blender with pipeline3d (PBR textures, real depth, warm film lighting, 5+ sets per video) and render ONE clean still per shot at 1080x1920+ (extra margin for camera moves) with 64+ samples and denoising. Moving things (balls, animals, vehicles, props) = Blender renders with transparent background, as short sequences or separate stills animated on the canvas. bg/office_night.jpg may be reused.
2. Zuk is the storyteller and acts inside the story: change pose or shot every 1-2.5 s, large in frame, lit with tint. Other characters need the same 3D quality (Blender models), not stick figures.
3. Hook, script, facts and length rules: VIEWS RULES in pipeline3d/README.md. Captions are drawn in the page: do not add them again with comp_anim.py. Speed-up 1.25x at the end as usual.

2D version: zuk2d/ (same poses, redrawn by toon.py from zuk3d), set_office2d.js (vector background), demo_trial_2d.html. 2D and 3D days alternate as before; save "style" "2d" or "3d" in posted.json.
