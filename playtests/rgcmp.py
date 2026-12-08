from PIL import Image, ImageChops
import glob,os
def nd(a,b):
    d=ImageChops.difference(a,b).convert('L').point(lambda v:255 if v>24 else 0); h=d.histogram(); return h[255]/(a.width*a.height)*100,d.getbbox()
for f in sorted(glob.glob('rg/a_*.png')):
    n=os.path.basename(f)[2:]; o=[]
    A,X,C=[Image.open(f'rg/{k}_{n}').convert('RGB') for k in 'abc']
    if not n.endswith('_screen.png'): A,X,C=[i.crop((0,0,i.width,i.height-240)) for i in (A,X,C)]
    if A.size!=C.size: print(n,A.size,C.size); continue
    print(f'{n:26} 7.1 vs itself {nd(A,X)[0]:.3f}%   7.1 vs 8.0 {nd(A,C)[0]:.3f}% {nd(A,C)[1]}')
