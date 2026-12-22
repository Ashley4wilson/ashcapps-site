from core import *
from concurrent.futures import ThreadPoolExecutor
L = BRAND/'logo'
for k in ('svg','pdf-print-cmyk','eps-print-cmyk','png'): (L/k).mkdir(parents=True, exist_ok=True)
# mark height = 100 units. Word proportions follow the header of ashcapps.co
def words(cx=None, x=0, base=0, size=43.9):
    a, aw = text('ASHCAPPS','InterTight-700',size,0,0,.10)
    m, mw = text('MEDIA','InterTight-500',size*10.5/18,0,0,.60)
    a=xf(a,1,-bbox(a)[0],0); m=xf(m,1,-bbox(m)[0],0); aw,mw=bbox(a)[2],bbox(m)[2]
    drop=size*.93
    if cx is None: return xf(a,1,x,base), xf(m,1,x,base+drop), aw
    return xf(a,1,cx-aw/2,base), xf(m,1,cx-mw/2,base+drop), aw
def horizontal():
    a,m,aw=words(x=MW+27,base=0); top=bbox(a)[1]; bot=bbox(m)[3]; dy=50-(top+bot)/2
    return MARK, xf(a+m,1,0,dy), MW+27+aw, 100
def stacked():
    _,_,aw=words(cx=0); W=aw; a,m,_=words(cx=W/2,base=100+26+31.5)
    return xf(MARK,1,W/2-MW/2+1.5,0), a+m, W, bbox(m)[3]
def wordmark():
    a,m,aw=words(x=0,base=0); t=bbox(a)[1]; return [], xf(a+m,1,0,-t), aw, bbox(m)[3]-t
def monogram():
    p,w=text('AC','InterTight-700',100,0,0,.02); b=bbox(p); p=xf(p,1,-b[0],-b[1]); return [], p, b[2]-b[0], b[3]-b[1]
def mono_seal():
    _,p,w,h=monogram(); s=.56; R=60; k=.5523
    def circ(r): 
        c=[('M',[(R+r,R)])]
        for (a,b,e) in [((r,k*r),(k*r,r),(0,r)),((-k*r,r),(-r,k*r),(-r,0)),((-r,-k*r),(-k*r,-r),(0,-r)),((k*r,-r),(r,-k*r),(r,0))]: c.append(('C',[(R+q[0],R+q[1]) for q in (a,b,e)]))
        return c+[('Z',[])]
    def rev(c):  # inner circle drawn the other way so it cuts a hole
        pts=[c[0][1][0]]; seg=[]
        for o,q in c[1:-1]: seg.append((pts[-1],q)); pts.append(q[2])
        out=[('M',[pts[-1]])]
        for st,q in reversed(seg): out.append(('C',[q[1],q[0],st]))
        return out+[('Z',[])]
    return circ(60)+rev(circ(55)), xf(p,s,R-w*s/2,R-h*s/2), 120, 120
LOCK={'horizontal':horizontal,'stacked':stacked,'wordmark':wordmark,'monogram-ac':monogram,'monogram-ac-seal':mono_seal,'mark':lambda:(MARK,[],MW,100)}
WAYS={'color':('terracotta','navy',None),'reversed':('terracotta','sand','navy'),'navy':('navy','navy',None),'terracotta':('terracotta','terracotta',None),'sand':('sand','sand','navy'),'black':('black','black',None),'white':('white','white','navy')}
ONE={'wordmark':['navy','sand','black','white'],'monogram-ac':['navy','terracotta','sand','black','white'],'monogram-ac-seal':['navy','terracotta','sand','black','white'],'mark':['terracotta','navy','sand','black','white']}
names=[]
for k,fn in LOCK.items():
    m,w,W,H=fn()
    for way in ONE.get(k, ['color','reversed','navy','sand','black','white']):
        a,b,bg=WAYS[way]; ly=[(p,C[c]) for p,c in((m,a),(w,b)) if p]; n=f'ashcapps-{k}-{way}'; names.append(n)
        (L/'svg'/f'{n}.svg').write_text(layers_svg(ly,W,H)); layers_pdf(ly,W,H,L/'pdf-print-cmyk'/f'{n}.pdf',True,None,2)
def eps(n): subprocess.run(['gs','-q','-dNOPAUSE','-dBATCH','-sDEVICE=eps2write','-dEPSCrop',f'-sOutputFile={L}/eps-print-cmyk/{n}.eps',f'{L}/pdf-print-cmyk/{n}.pdf'],check=True)
with ThreadPoolExecutor(6) as ex: list(ex.map(eps,names))
json.dump(names,open(HERE/'.build/logos.json','w'))
# app icons: mark on a navy tile, same crop as the live favicon set
A=BRAND/'app-icons'; A.mkdir(exist_ok=True)
def tile(bg,fg,scale,r=0):
    s=scale; w=MW*s; h=100*s; return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="{r}" fill="{C[bg]}"/><path fill="{C[fg]}" d="{d(xf(MARK,s,50-w/2+1,50-h/2))}"/></svg>\n'
(A/'app-icon.svg').write_text(tile('navy','terracotta',.60)); (A/'app-icon-rounded.svg').write_text(tile('navy','terracotta',.60,22))
(A/'app-icon-maskable.svg').write_text(tile('navy','terracotta',.50)); (A/'app-icon-terracotta.svg').write_text(tile('terracotta-dark','sand',.60)); (A/'app-icon-sand.svg').write_text(tile('sand','terracotta',.60))
(A/'favicon-small.svg').write_text(tile('navy','terracotta',.78,14)); (A/'favicon.svg').write_text(layers_svg([(MARK,C['terracotta'])],MW,100))
# swatches
K=BRAND/'color'; K.mkdir(exist_ok=True)
import struct
def ase(cm):
    bl=b''
    for v in T['color'].values():
        n=(v['label']+'\0').encode('utf-16-be'); body=struct.pack('>H',len(n)//2)+n
        if cm: body+=b'CMYK'+struct.pack('>4f',*[c/100 for c in v['cmyk']])
        else: body+=b'RGB '+struct.pack('>3f',*[int(v['hex'][i:i+2],16)/255 for i in(1,3,5)])
        body+=struct.pack('>H',0); bl+=struct.pack('>HI',1,len(body))+body
    return b'ASEF'+struct.pack('>HHI',1,0,len(T['color']))+bl
(K/'ashcapps-swatches-rgb.ase').write_bytes(ase(False)); (K/'ashcapps-swatches-cmyk.ase').write_bytes(ase(True))
rgb=lambda h:tuple(int(h[i:i+2],16) for i in(1,3,5))
(K/'ashcapps-colors.css').write_text(':root {\n'+''.join(f'  --ac-{k}: {v["hex"]};\n' for k,v in T['color'].items())+''.join(f'  --ac-chart-{i+1}: {h};\n' for i,h in enumerate(T['chart']))+"  --ac-display: 'Fraunces', Georgia, serif;\n  --ac-text: 'Inter Tight', Helvetica, Arial, sans-serif;\n}\n")
(K/'ashcapps-colors.csv').write_text('Name,HEX,R,G,B,C,M,Y,K,Use\n'+''.join(f'{v["label"]},{v["hex"]},{",".join(map(str,rgb(v["hex"])))},{",".join(map(str,v["cmyk"]))},"{v["use"]}"\n' for v in T['color'].values()))
