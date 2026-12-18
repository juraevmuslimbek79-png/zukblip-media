import glob,sys
from PIL import Image,ImageDraw
F=sorted(glob.glob(sys.argv[1]+'/f*.png')); n=8; w,h=270,480
for s in range(0,len(F),16):
    G=F[s:s+16]; im=Image.new('RGB',(w*n,h*2))
    for i,f in enumerate(G): a=Image.open(f).convert('RGB').resize((w,h)); ImageDraw.Draw(a).text((5,5),f[-8:-4],fill='red'); im.paste(a,(i%n*w,i//n*h))
    im.save(f'{sys.argv[1]}/sheet{s//16}.jpg')
