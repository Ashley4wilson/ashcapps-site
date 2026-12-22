from core import *
from PIL import Image
J=[]
for n in json.load(open(HERE/'.build/logos.json')):
    s=(BRAND/'logo/svg'/f'{n}.svg'); w,h=map(float,re.search(r'viewBox="0 0 (\S+) (\S+)"',s.read_text()).groups())
    W=2400 if 'horizontal' in n or 'wordmark' in n else 1600; J.append(dict(svg=str(s),w=W,h=round(W*h/w),png=f'{BRAND}/logo/png/{n}.png',transparent=True))
A=BRAND/'app-icons'
for z in (1024,512,192,180): J.append(dict(svg=f'{A}/app-icon.svg',w=z,h=z,png=f'{A}/app-icon-{z}.png'))
J.append(dict(svg=f'{A}/app-icon-maskable.svg',w=512,h=512,png=f'{A}/app-icon-maskable-512.png'))
for z in (16,32,48,64,96): J.append(dict(svg=f'{A}/favicon-small.svg',w=z,h=z,png=f'{A}/favicon-{z}.png',transparent=True))
json.dump(J,open(HERE/'.build/j.json','w')); subprocess.run(['node','render.mjs','.build/j.json'],cwd=HERE,check=True)
Image.open(A/'favicon-48.png').save(A/'favicon.ico',append_images=[Image.open(A/f'favicon-{z}.png') for z in(16,32)],sizes=[(16,16),(32,32),(48,48)])
