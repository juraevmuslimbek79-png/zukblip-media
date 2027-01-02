# X-RAY MAN (Blender Cycles) - look test, 2027-01-02, waiting for the owner's approval
Transparent man with real anatomy falls into a pool; bones break in slow motion. look.png = the three test frames.
Set up in /home/claude/real (absolute paths): get.py downloads Poly Haven models; sky = Poly Haven HDRI kloofendal_48d_partly_cloudy_puresky 4k.
Anatomy: git clone --depth 1 https://github.com/Z-Anatomy/Models-of-human-anatomy, unzip to an/z, run ex.py -> an/an.pkl (bones, muscles, organs, skin).
Credit in every description: "Anatomy: Z-Anatomy / BodyParts3D (DBCLS), CC BY-SA". Its current licence page could not be opened from here: the owner should check it before the first upload.
body.py = joints, weights, posing (fk). lib.py = materials, man(), hurt() red glow, shatter() real broken pieces. uw.py = underwater shot (CAM=wide|close|spine, RX, SPP, OUT). air.py = falling shot.
Speed on 2 CPU cores: 540 px/32 spp 40 s (air), 100-135 s (underwater); 1080 px 160-335 s.
film.py = whole 16.5 s film as one .blend (495 frames, 30 fps); gpu.py + .bat = render on the owner's Windows PC.
