# NEW FORMAT FOR EVERY DAY (owner's decision, 2027-01-02) - OVERRIDES the 2D/3D rotation, SCRIPTS, Zuk and "Why They..." rules below
The owner rejected the explainer videos ("those don't work at all") and sent five reels as the model. What they share: NO voice-over, NO explaining, one simple crazy physical action that anyone understands on mute, usually first person (POV), one continuous run, natural sound only, 9-30 s, realistic 3D, and something that keeps escalating.
- Formula: one rule on screen ("Every board is 10x higher") + a big live counter + 4-5 levels, each far bigger than the last + the biggest level is the longest and the best looking + a "next level?" tease at the end that loops to the start.
- Working example and template: pipeline3js/dive/ (high dive 10 / 100 / 1,000 / 10,000 ft; finished video videos/dive10x.mp4). Setup: copy the folder to /home/claude/dive, `npm init -y; npm i three esbuild`, copy pipeline/Poppins-Bold.ttf, `bash b.sh 0.1,3.9,13` = stills + sheet a.jpg; full render: two `node shot.js f 1080 all a b 30` halves in parallel, ~1.6 s/frame; sound: aud.py (all synthesized).
- Reusable from it: 6 km town with streets, houses, river, woods, downtown, beach, sea, piers, boats; pool with refracting water; lattice tower; clouds to fall through; POV body with arms and legs; speed blur; underwater bubbles; counter text.
- New idea every day, never the same action twice in two weeks, never a shot-by-shot copy of somebody's video (the owner's references: trampoline bounces, motorbike over growing pits, drifting car under a plane, water slide to a stone giant). Ideas: slide length, swing height, ramp jump, zip line, sled run, stairs, elevator drop, paper plane, snowball that grows, domino size, balloon count, river depth, wave height, trampoline size, tunnel width, bridge width.
- Frame 0 is already the action. Camera: real height and lens, room around the subject, no crowding. No blood, no injuries; a comic soft ending.
- Not political, no military recruitment jokes, no known characters, no brands.
- Save "style": "pov" in posted.json.

# STYLE ROTATION (owner's decision, 2026-12-28): one day 2D, next day 3D
Last "style" in posted.json is "3d" -> today is 2D: follow pipeline2d/README.md. Last is "2d" -> today is 3D: follow pipeline3js/README.md (owner's decision, 2026-12-29: new high-quality three.js look; it replaces LOOK 5.6 and the Blender recipe below). Save "style" with every new entry.
Zuk's approved look and the current recipe are in puppet/README.md: READ IT FIRST, it overrides the character and look notes below.

# SCRIPTS (owner's request, 2026-12-29: learn from scripts real people wrote)
Before writing, read the transcripts of 2-3 Shorts by other channels that far beat their own channel average on a similar kind of story (vidiq_outliers, then vidiq_video_transcript). Note only the structure: hook type, when each twist lands, sentence length, how the ending loops. Then tell our own verified story in completely new sentences. Never copy, translate or lightly reword someone's lines, and never retell the same video shot by shot: that is their copyrighted text, and YouTube can limit or demonetize reused content.
Write like a person talking: short everyday words, one idea per line, BUT/SO turns, a small joke in Zuk's grumpy voice, no textbook phrases.

# VIEWS RULES (owner's decision, 2026-12-24): break the 1k-views wall
Data (vidIQ, Nov-Dec 2026): 36 of the last 40 Shorts stopped at 900-1,900 views (4 more stayed below 700); only "The Best Hitter Never Watched the Ball" broke out (14.5k). ~40% of viewers swipe away in the FIRST SECOND
(engaged views ~55-65% of views), while the viewers who stay watch 60-100%. Sports/everyday topics beat engineering/military topics.
- Topic: broad US appeal (sports, food, everyday objects, animals, odd habits of famous people, inventions, bizarre-but-true history) with ONE absurd, easy-to-draw money shot.
- Frame 0 = the money shot already in motion, subject large in frame + a 2-4 word question sign (e.g. "NO HANDS?!"). Never open on a landscape or establishing shot.
- VO: 6-8 lines, line 1 <= 2 s, a shock or question. NO "Subscribe..." line (comp_anim.py shows the SUBSCRIBE button). The last line leads back into line 1 (loop).
- Length: as short as the story allows, usually 25-45 s after 1.25x (the 14.5k hit was 48 s with 94% average viewed). Never pad; no pauses between lines (gap <= 0.25 s).
- Learned from Shorts-growth channels (Jenny Hoyos / YouTube blog, vidIQ algorithm guide, dmscales, Kallaway hooks), Dec 2026:
  * "You have one second": the hook must work ON MUTE. The picture + sign alone must say what is weird. Shock -> intrigue -> satisfy.
  * Chain the story with BUT / SO turns (every 1-2 lines a new twist). Pacing: fast hook, medium middle, fast peak, then a short punchy ending (peak-end rule).
  * The key metric is "viewed vs swiped away" (Studio > Analytics > Content > Shorts). Under ~60% rarely spreads; strong Shorts reach 70-90%. ZukBlip is ~55-65%, so fixing the first second matters most.
  * Retention beats everything: keep the retention graph flat, with no dead air, no slow reveals and no long establishing shots.
  * Broad-appeal ideas (anyone enjoys them, no niche interest needed) are what break out on small channels. Keep one repeatable series format ("Why They..." bucket) so YouTube learns the audience.
  * Post every day without gaps. No spammy "like and subscribe" CTAs (YouTube can lose trust in the channel).
- One Short per day (the scheduled task runs at 12:07 Tashkent). After posting, add a fun either/or question comment if a YouTube API tool is available.
- Start each run with vidiq_daily_credits_claim + vidiq_channel_videos(@ZukBlip, short) and copy what the best performers do.

# REQUIRED LOOK (owner's decision, 2026-12-22): every new video uses "LOOK 5.6"
The owner compared the old flat look with LOOK 5.6 and asked for all new videos in the new one. It overrides older render/look notes below.
- Working example: example_look56.py (2 s moving scene). Library: look56.py. In anim_<name>.py, after props and people exist:
  exec(open('/home/claude/bl/look56.py').read())   -> building()/shops(), JP5 jackscrew, mudstreet(), light(), quality(), runloop()
- End the script with runloop() INSTEAD of exec(SP[SP.index('S.cycles.samples=5;'):]). Same OUT/PREV/FR/START/STEP switches.
- In state(): call light('gold') after clr() instead of mode('day'); light('sunset'|'night') also work.
- The brick shops are only for town stories. For any other setting build it to the same standard:
  * PBR textures (tex()/pbr) on every large surface: walls, ground, roofs. flat() only for small parts and painted trim. Add CC0 Poly Haven textures when needed.
  * Real depth: recessed windows and doors, sills, cornices, beams, mechanical detail on the hero object. No plain boxes, no blue rectangles as windows.
  * Ground is a displaced grid() with ruts, puddles, grass or snow as the place needs. Never a flat slab with a visible edge, never empty foreground.
  * Setting must match the real place and era: do NOT use the orange 'sav' savanna terrain outside dry places. Fill the background with neighbours, trees or hills.
  * Subject and characters large in frame, no character hiding the action or cut by the frame edge, signs readable and not overlapping each other.
  * Avoid coplanar overlapping boxes: they render as black specks.
- Characters keep the channel's stick-figure style.
- Speed: 540x960, 8 spp, 3 bounces = ~13-16 s/frame, 620 frames = ~2.5 h (RX=720 is sharper but ~4.2 h, too slow for the twice-daily schedule). Start the full render as early as possible.
- comp_anim.py switches to a light colour grade by itself when anim_<name>.py mentions look56.py.

HOCKEY ARENA TEMPLATE: anim_octopus.py — reuses anim_hotel.py prefix; indoor rink (lines, faceoff rings, rounded boards, goals), 12-row stands with ~3,000 instanced crowd figures on bobbing row empties, roof + area lights (SUN off indoors), Eastern Market shop row + fish stall at x=300, posable NURBS-arm octopus mkocto()/pose()/put(), Stanley Cup, idea bulb, numbered arm signs facecam(). Characters: chars14.py (hock, hockw, pete, jerry, crew). Audio: aud_octopus.py. SPP=4 ~7.5 s/frame, 401 frames = 50 min (+3.5 min scene build).

LIGHTHOUSE TEMPLATE: anim_lighthouse.py — reuses anim_hotel.py beach; spiral-striped lighthouse (spiral() object-space material), steel frame, roller dollies, push jacks pushj(), keepers' house, night beam. sgn(o,lt,s) puts a sign in the camera's upper third facing it (no edge-on/off-frame signs). ~6-9 s/frame, 518 frames = 60 min. Audio: aud_lighthouse.py.
UPLOAD QUOTA (2026-12-28): Zapier gave 429 and Metricool gave 'Quota exceeded: Video Uploads per day' until the YouTube quota reset at midnight Pacific = 13:00 Tashkent (12:00 in US summer time). If both fail, wait until 13:02 and retry Zapier once; it worked at once.
UPLOAD FALLBACK: if Zapier upload_video says 'throttled', schedule through Metricool createScheduledPost (blogId 7681146, network youtube, youtubeData type 'short', madeForKids false, timezone Asia/Tashkent).

# ZukBlip 3D animated Shorts (Blender, CPU) — daily workflow

Setup (fresh session):
  git clone https://github.com/juraevmuslimbek79-png/zukblip-media /home/claude/zukblip-media
  cp -r /home/claude/zukblip-media/pipeline3d /home/claude/bl      # scripts use absolute /home/claude/bl paths
  pip install bpy --break-system-packages   (Blender 5.x python module; Cycles CPU)
  pip install opencv-python-headless pillow numpy scipy --break-system-packages ; ffmpeg must exist
  Fonts/VO/audio tools live in /home/claude/zukblip-media/pipeline (vo_build2.py, sfxlib.py, Poppins-Bold.ttf).

Assets (license-clean): assets/sky.hdr (Poly Haven CC0), assets/tex/* (Poly Haven CC0: cobblestone, red brick,
plaster, aerial grass, forest ground), assets/mdl/* (Poly Haven CC0 crates/barrels/lantern),
assets/kv2 = "KV-2 heavy tank 1940" by Comrade1280, CC-BY 4.0 -> ALWAYS credit in the description when used.
More CC0 assets: https://dl.polyhaven.org/file/ph-assets/Textures/jpg/1k/<slug>/<slug>_<diff|nor_gl|rough>_1k.jpg
and Models/gltf/1k/<slug>/<slug>_1k.gltf (+ textures at Models/jpg/1k/<slug>/<file>). Do NOT use assets without a clear license.

Per video (one per day):
 1. Topic: true, checkable history/engineering story, US audience, title formula "Why He/They <weird thing> <number>".
    No politics/sensitive topics, no gore, no real-person mockery. Web-search and verify every fact. Check posted.json (no repeats).
 2. Script 8-9 short English lines, 2nd person ("Imagine you're..."), hook first line, last line ends "Subscribe for more crazy history."
 3. VO: Speko audio_synthesize, voice "Puck", constraints.allowedProviders.tts ["google"], instructions "Energetic, gripping YouTube Shorts storyteller", one call per line;
    then in /home/claude/zukblip-media/pipeline: VO_DIR=<blob dir> python3 vo_build2.py v/<name> "<comma-separated wav names>" '<json list of lines>'
    then python3 aud_simple.py <name>  (copy from pipeline3d if missing) -> v/<name>/out/mix.wav
 4. Scene: write anim_<name>.py modelled on anim.py (exec animbase.py; scene builders in plates.py style: pbr(), flat(), box(), prism(),
    kv2(), trees_row(), tufts(), billboard characters from ch/*.png with *_talk variants for talking). T[] = scene start times = VO line starts (vo.json).
    REAL ANIMATION is required (never a slideshow): moving camera every scene, moving objects, talking/bobbing characters, light changes.
    CAMERA DISTANCE RULE (user feedback 2026-12-29, MUST follow): shots were too close. Keep AIR in every shot:
      - Default to wide/establishing shots: subject (building, ship, machine, crowd) takes at most ~50-60% of frame height, with sky and ground visible around it.
      - Pull camera back ~1.5-2x from what feels natural; prefer 24-28mm lens at distance over moving the camera close. Close-ups only for a face/talking beat, max ~2 s, then cut back wide.
      - Space objects apart in the set: buildings, props, vehicles and characters must not crowd each other or the lens; leave clear gaps and depth (foreground / mid / background).
      - On the STEP=50 preview contact sheet, reject any frame where the subject touches the frame edges or fills the frame.
    Make new character PNGs by extending chars2.py. Keep characters inside the camera frame (vertical 9:16, hFOV ~42deg at 26mm).
    First render a preview with STEP=50 (12fps frames) and look at a contact sheet; fix framing (trees/poles blocking camera, characters off-frame) before the full render.
 5. Full render: 540x960, 8 spp, 12 fps (~9-13 s/frame, ~2 h for 50 s). Run with nohup and poll; keep the turn alive until it finishes.
 6. ffmpeg -framerate 12 -i anim_x/f%04d.png -vf "minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" low24.mp4
    python3 comp_anim.py <name> low24.mp4   (upscale, colour grade, one-word stroked captions, SUBSCRIBE button)
    speed up 1.25x: setpts=PTS/1.25, atempo=1.25, -r 30  -> final ~40 s
 7. Check 10 sampled frames, then push (pipeline/push.sh <name>) and post via Zapier YouTube upload_video (public, made_for_kids "false",
    notify_subscribers "true", default_language "en", title + question in description + #shorts). Append to posted.json.

BEST TEMPLATE (since 2026-12-17): anim_faketown.py — object-space textures (tex()), instanced houses/trees/cars/planes, per-scene sets via use(), hood() suburbs.
  Word timing: pip install faster-whisper; python3 /home/claude/bl/retime.py <name> (from pipeline/) after vo_build2.py, before aud_simple.py.
  Speko wavs land in the session tool-results dir as mcp-Speko-blob-*.wav (in call order). Characters: chars4.py.
  Preview chosen frames: OUT=/home/claude/bl/pv PREV=1 FR=10,60,110 python3 anim_<name>.py  (~2 min). Full render: nohup python3 anim_<name>.py (~10 s/frame).
  Finish (interpolate + composite + 1.25x): bash finish.sh <name> <framesdir>; delete low24.mp4 first if frames changed.

CITY TEMPLATE: anim_spin.py — downtown city, 8-storey building + cutaway, office interior, switchboard, crane; people auto-face the camera (P()). Characters: chars5.py. Audio with per-scene SFX: aud_spin.py (run from pipeline/; mkdir -p v/<name>/out first).
  5 samples / 2 bounces look fine (~13 s/frame, 640 frames = ~2.3 h). Two parallel renders give no speed-up on 2 cores.

SKYSCRAPER TEMPLATE: anim_stilts.py — reuses anim_spin.py city via sec(); tall tower on stilts, storm (rain/bolt/clouds), welding close-up with sparks, hurricane map, red ring, calendar/newspaper. Characters: chars6.py (welder). Audio: aud_stilts.py. ~7 s/frame, 711 frames = 80 min. sheet.py <dir> makes contact sheets.
  Speko wavs: the mcp-Speko-blob-*.wav files in tool-results sort in call order.

COAST TEMPLATE: anim_pigwar.py — island farm + garden + cabin, animated pig (angel wings), 5 sailing warships (fleet()), cannons, tents, waving US/UK flags, soldier crowds (crowd()), sea, map island. Characters: chars7.py (farmer, yank, redcoat, admiral, gov, kaiser). Audio: aud_pigwar.py (run with PYTHONPATH=. from pipeline/).
  ~4.6 s/frame, 731 frames = 60 min. finish.sh now runs decut.py, which removes blended ghost frames at scene cuts (T list must be one line "T=[...]"; EXTRA=<sec> for flashes; NODECUT=1 on a re-run).
  Use `git checkout -B main origin/main` first if the clone is on a detached HEAD.

TANK FIELD TEMPLATE: anim_tsar.py — reuses anim_hotel.py prefix; giant spoked-wheel tank tank(M,DK) (solid ring() rims, rust Mix shader rust(f)), muddy field + fir forest fz()/grid ('fld','tank'), Moscow shop street + blueprint board ('str'), palace room with carpet/books/chandelier + wooden toy model ('pal','toy'). Signs cast no shadows. Characters: chars13.py (tsar, inv, rsol). Audio: aud_tsar.py. ~6.5 s/frame, 578 frames = 65 min.

TROPICAL SEA TEMPLATE: anim_island.py — grey warship (GS proto, SHIP empty, ship()), jungle camo pop-in camo(g), wither(w), rock hull rock(x), palms, islands, single-engine planes fly(), rowboat, map with route, museum dock. Characters: chars8.py (sailor, navy, cap). Audio: aud_island.py.
  ~5 s/frame, 652 frames = 50 min. Speko results may arrive as oversized .txt files: take the audio from the mcp-Speko-blob-*.wav files (or base64 in the .txt). Moon/night-only objects need their own endset() set.

MOUNTAIN VALLEY TEMPLATE: anim_beaver.py — snowy mountains + fir forest + stream ('mtn'), lake house + ditch ('lake'), posable beavers beav(), parachute boxes rig()/land()/swarm(), twin-tail plane fly(), horse(), stick dam()/lodge, hearts, name plate, big 3D text. Characters: chars9.py (warden, pilot). Audio: aud_beaver.py.
  ~5.5 s/frame, 768 frames = 70 min.

SOLDIER BEAR TEMPLATE: anim_wojtek.py — desert tent camp ('camp'), troop ship dock ('dock'), Italian battle mountain + abbey ('italy', war() bursts), zoo ('zoo','fence'); posable bear bear() (salute/carry/wave/hug/walk, talking jaw, beret), truck(s) TR, crates CR, shells SHL, paybook, badge, speech bubble. Characters: chars10.py (pol, pol2, off, old1, old2). Audio: aud_wojtek.py (PYTHONPATH=. from pipeline/).
  ~4.5 s/frame, 687 frames = 55 min. Quick preview: bash pv.sh 10,60,110 (edit the script name inside). Keep 3D signs above the subject: captions cover the area just below mid-frame.

RAILWAY / SAVANNA TEMPLATE: anim_baboon.py — steam train(x,t,v,puff,whistle), track + station, lever frame lever()/pull()/reach(), semaphore ARM, market + ox cart, cottage 'room', coach window 'win', posable baboon (same bear() API), sign helper big(text,size,mat,width). Characters: chars11.py (james). Audio: aud_baboon.py (PYTHONPATH=. from pipeline/).
  +x is screen-LEFT (camera looks from +y), so order numbers/signs from +x to -x. ~4.6 s/frame, 802 frames = 62 min. Run finish.sh detached (setsid nohup), it takes ~8 min.
  Topic check: also look at the file names in videos/ (older posted topics such as emu_war, alcatraz, mike, pigeon are missing from posted.json).

WESTERN TOWN TEMPLATE: anim_bricks.py — reuses anim_baboon.py (train/station/ox cart) + false-front main street shop(), post office outside ('po') and inside ('pin','ctr'), self-building brick bank bank(x,y,q), 1916 mail truck truck() + hill road ('hill', flips), Washington columns ('wash'), mail crates pile(), coins(), scale, stamp. Characters: chars12.py (postman, driver). Audio: aud_bricks.py.
  ~8.5 s/frame, 802 frames = 115 min. finish.sh takes >10 min: run it detached (setsid nohup) and poll.

MOVING TOWN TEMPLATE: anim_hibbing.py — reuses anim_bricks.py town (HEAD/MID split); movable houses on rolling logs house(k,x,y,roll=True), hotel() that tips and bursts into planks PLK, steam crawler crawler()+smoke(), tractor(), steel cable(k,a,b), terraced iron-ore pit ('pit'), dinner cutaway dinner(), fire FIR, 1914 bus(). TW must include 'sav' (terrain) or the ground shows a blue void. Audio: aud_hibbing.py. ~12 s/frame, 658 frames = 2.2 h.

JACK-LIFT TEMPLATE: anim_raise.py — reuses anim_hibbing.py props; mud street MUD, lake WAT + swamp ISL + reeds(), brick 3-shop block BLKE raised on 38 jackscrews block(x,y,L,turn,glow), jpop() pop-in, stairs(), day/sunset/night cycle. Ox cart needs use(...,'cart'). Audio: aud_raise.py. ~10 s/frame, 617 frames = 100 min.

GYM TEMPLATE: anim_basket.py — reuses anim_hotel.py prefix; 1891 brick gym with wood floor, balcony + railing all around (BZ=3.2), spectators on bobbing row empties, chalkboard text (CH1..), open-top peach baskets basketp()/baskets(q,bottom,drop) with a droppable bottom, leather ball, ladder ladder()/onlad(d) (puts a billboard in front of the ladder), hammer HAM. sgn() default d=5 (signs at d=16 hide behind indoor walls). Characters: chars15.py (nai, ply, ply2, jan). Audio: aud_basket.py. SPP=5 ~16 s/frame, 432 frames = 1 h 55 min.

LONDON STREET + HALL TEMPLATE: anim_pickles.py — reuses anim_hotel.py prefix; 1960s London suburb (asphalt road, pavement, hedges HG, brick semis hsp(), trees, beveled 1960s cars carp()), exhibition hall at x=200 (alpha-glass cabinet, stamp boards, police desk, banquet table + chairs + St George flags + bunting), posable collie mkdog()/dog(p,rz,t,walk,sniff,wag,look,sit), Jules Rimet trophy mktrophy(), opening newspaper bundle(), leash link(LSH,hand(key),...), ransom NOTE, sparkle stars(), confetti(). Transmission glass renders black at 3 bounces: use Alpha glass. Characters: chars16.py (dave, bob, grd, fan, fan2). Audio: aud_pickles.py (bark/sniff). ~13-22 s/frame, 402 frames = 1 h 55 min.

BALLPARK + CLUBHOUSE + CREEK TEMPLATE: anim_mud.py — reuses anim_hotel.py prefix; ballpark at origin (striped grass, dirt diamond, mound, bases, chalk lines, outfield wall + instanced crowd stand sections section(), backstop net, light towers, scoreboard), clubhouse at x=200 (lockers, bench, table with 48 instanced balls that turn tan), creek at x=400 (water is hidden under the ground: raise it if you reuse it). Hero baseball mkball() with seam stitches + noise-masked mud shells (mudmat(): set cov per frame), rubbing mud palms. Ball objects whose size is in object scale must sit under an empty when they are in ROAM (clr() resets scale to 1). Characters: chars17.py (ump, lena, pit). Audio: aud_mud.py. Scene build ~8.5 min, ~14 s/frame outdoors, ~25 s indoors; 415 frames = 1 h 50 min.
