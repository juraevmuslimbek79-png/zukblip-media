# NEWEST 2D TEMPLATE (2027-01-01, "balldrop"): copy puppet/balldrop.html
- puppet/set_city2d.js = night city cityBg(t,{old,yr,ex}) (today or 1900s), crowdN(), crystal() and oldball(), timeball(), harborBg(), roofTop(), seaShip(), clockF(), room() (1900s office/workshop), firework(), rocket(), embers(), flame(), confetti(), mamm(). duo.js got new people: elec, city, sailor, waiter (top hat that lights up with lit). Audio: pipeline/aud_balldrop.py. Topic lesson: "hidden reason behind a familiar thing" beats one-off anecdotes (mud 2.3k, marathon, pirates, curveball vs. 1-1.2k).

# NEWEST 2D TEMPLATE (2026-12-30, "snowplow"): copy puppet/snowplow.html
- puppet/common2d.js = shared cam(), sign(), steam(), captions, SUBSCRIBE, renderAt (page only defines SC, HOT, SUBT). puppet/set_snow2d.js = snowy football stadium snowBg(), goalpost(), player() (helmeted, col/num/run/rot/arms), tractor() with spinning brush, football(), patch(), flakes(). duo.js got new people: inm (striped shirt), coach, ref. Audio: pipeline/aud_snowplow.py. If retime.py gets HTTP 429 from Hugging Face, skip it: the vo_build2.py word times are good enough.

# CURRENT 2D RECIPE (first used 2026-12-28, "blow"): vector Zuk + Blip, copy puppet/blow.html
- puppet/duo.js: actor(c,{who:'zuk'|'blip'|'ump'|'mgr',pose,mood,...}) (sharp vector rig, add people by adding a PAL entry with plain/hat/stache/brow), crawl() = Zuk on hands and knees blowing (mood 'blow'), glove. puppet/set_dome2d.js: indoor ballpark with moving crowd, mammoth fan, scoreboard board(), ball(), wind(), dust().
- Steps: Speko lines -> pipeline/vo_build2.py (gaps .15) -> pipeline3d/retime.py -> cd puppet; python3 pack_tl.py <name> <END> -> write <name>.html (scene list SC, signs, captions and SUBSCRIBE drawn in the page) -> pipeline/aud_<name>.py -> S=<scratch> bash puppet/finish2d.sh <name> <END> (24 fps frames played at 30 = 1.25x). A full render takes about 30 s, so spend time on acting and new sets.

# 2D DAYS (updated 2026-12-28): use the Zuk poses in puppet/zuk2d/ with puppet/puppet.js, same recipe as puppet/README.md. Working example: puppet/demo_trial_2d.html
- LOOK (owner, 2026-12-28, latest decision): flat adult sci-fi sitcom look. Working example: puppet/demo_trial_scifi.html = poses puppet/zuk2d_flat/ (made by toon.py <in> <out> flat) + set_planet2d.js. Rules: thin even dark outlines (4 px on sets), flat fills, almost no shading, no rim light, no glow, no blur, slightly muted teal/green/purple/peach palettes, plain flat ellipse shadow, busy backgrounds with weird funny details, small creatures or people always moving, deadpan acting. Draw each set for the day's story in this look (a ballpark, kitchen, street...), it does not have to be space.
- Only our own original characters, creatures, places and props. Never copy characters, vehicles, gadgets, logos or signature effects from any existing show.
- Older, softer look (not the default any more; tools are the same): draw every set by hand as vector art in the style of puppet/set_office2d.js: clean flat shapes, coloured (not black) outlines, many props, warm painted light from lamps, purple shadows, small moving details. toonbg.py on Blender stills is only a fallback for hard objects.
- Zuk: poses blink by themselves (<pose>_b.png); pass rim (light colour from the scene, e.g. laptop blue, sunset) and rimW:13 so he stands out from the background.
- pack.py makes the assets.js for a page (poses, meta, voice loudness). Props and other characters: render, then puppet/toon.py style, or draw them on the canvas with thick dark outlines and flat colours in the same look.
- The owner rejected the simple code-drawn Zuk of toon2d.js: do NOT use toon() for characters. sign(), cam(), shape(), talk() and render2d.js are still fine.
- No paid AI image/video credits.
Everything below is older; the rules above win.

# ZukBlip 2D days (owner's decision, 2026-12-28: one day 2D, next day 3D)
Which day is it? Look at "style" of the last entry in pipeline3d/posted.json: last was "3d" -> make 2D today, last was "2d" -> make 3D (pipeline3d/README.md). Always save "style" with the new entry.

Look: flat 2D adult-cartoon sitcom style, thick dark outlines, original characters only. Reference picture: ref/zuk_3d_left_2d_right.jpg (approved by the owner; right half = 2D). Never copy characters from existing shows.
Star: ZUK, a modern-day caveman (orange mohawk, one thick eyebrow, orange tiger-stripe hoodie, bone necklace, chunky white sneakers), grumpy and funny. BLIP (blond spikes, cheetah-spot hoodie) is his cheerful friend. They live through / react to the true story. Real people get their own plain look (LOOKS.man or a custom look object), never mocked.

Files (drawn in code, no AI credits, about 25 frames/s to render):
- toon2d.js: toon(c,{look,x,y,s,t,mood,mouth,gaze,blink,armL,armR,legL,legR,handL,handR,tilt,lean,sit,flip,rz}); sign(), cam(), shadow(), shape(), poly(), talk(t,words), ease/pop/lerp. Angles: 0 = down, +PI/2 = screen right, PI = up.
- demo.html: example scene (window.renderAt(t)) and window.sheet() (poses). Copy it to <name>.html for a new video.
- render2d.js: node render2d.js <name>.html <outdir> <seconds> 24 [t1,t2,...|sheet]

Per video:
1. Same topic, hook, script, facts and length rules as pipeline3d/README.md (VIEWS RULES). VO: Speko lines -> vo_build2.py (gaps 0.2) -> /home/claude/bl/retime.py -> aud_<name>.py with SFX on every action -> v/<name>/out/mix.wav.
2. <name>.html: load vo.json data inline, scene starts = VO line starts. Every scene its own detailed background (layers, light, texture lines, props), a moving camera via cam(), several moving objects, characters acting with arms, moods and talk() mouth, never standing still. Cut or strong move at least every 2-3 s. Frame 0 = the money shot, large, with a 2-4 word sign in the top third. Captions sit at y~1330, SUBSCRIBE at y~1550: keep signs above y=500 and faces above y=1200.
3. Check stills from every scene, fix, then render all frames at 24 fps to jpg.
4. ffmpeg -framerate 24 -i <outdir>/f%04d.jpg -crf 14 -pix_fmt yuv420p /home/claude/bl/low24.mp4 ; echo "# look56.py" > /home/claude/bl/anim_<name>.py (this marker selects the light colour grade) ; NODECUT=1 bash /home/claude/bl/finish.sh <name> x
5. Check frames of the final video (including frame 0), then push and post as usual.
Rendering is fast, so spend the time on richer backgrounds and acting. Add new props, sets and looks to toon2d.js so they can be reused.
