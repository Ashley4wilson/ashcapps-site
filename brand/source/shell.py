"""Page shell and shared pieces for everything built from HTML."""
from core import *
from make_graphics import ring, icon, illo, patsvg, RD, RW, I
import segno, io
OUT=HERE/'html'; OUT.mkdir(exist_ok=True)
JOBS=[]
FACES=''.join(f"@font-face{{font-family:{f};src:url(../fonts/{n}.ttf);font-weight:{w};font-style:{s}}}" for f,n,w,s in[
 ('D','Fraunces-Display300',300,'normal'),('D','Fraunces-DisplayItalic300',300,'italic'),('D','Fraunces-Display400',400,'normal'),('D','Fraunces-DisplayItalic400',400,'italic'),
 ('T','Fraunces-Text400',400,'normal'),('T','Fraunces-TextItalic400',400,'italic'),('T','Fraunces-Text500',500,'normal'),*[('S',f'InterTight-{w}',w,'normal') for w in(400,500,600,700)]])
VARS=':root{'+''.join(f'--{k}:{v};' for k,v in C.items())+'}'
BASE=FACES+VARS+"""*{box-sizing:border-box;margin:0;padding:0}html,body{-webkit-print-color-adjust:exact}
body{font-family:S;color:var(--ink);line-height:1.45;-webkit-font-smoothing:antialiased}
.pg{position:relative;overflow:hidden;width:var(--w);height:var(--h);page-break-after:always}
.pg:last-child{page-break-after:auto}
h1,h2,h3,.big{font-family:D;font-weight:300;letter-spacing:-.012em;line-height:1.06}h3{font-family:T;font-weight:500;letter-spacing:-.005em;line-height:1.2}
em{font-style:italic;color:var(--terracotta)}.lt em{color:var(--terracotta-dark)}
.nv{background:var(--navy);color:var(--sand)}.tc{background:var(--terracotta-dark);color:#fff}.tc em{color:inherit}.sd{background:var(--sand)}.pp{background:var(--paper)}.ms{background:var(--mist)}
.ring{position:absolute;display:block}.logo svg{display:block;width:100%;height:auto}
.abs{position:absolute}.band{position:absolute;left:0;right:0;bottom:0;background:var(--terracotta)}
.btn{display:inline-block;background:var(--terracotta-dark);color:#fff;font-weight:600;border-radius:99em;padding:.72em 1.35em;line-height:1.1;white-space:nowrap}.tc .btn{background:var(--sand);color:var(--navy)}
ul{list-style:none}svg{flex:none}"""
def logo(kind='horizontal',way='color'): return (BRAND/f'logo/svg/ashcapps-{kind}-{way}.svg').read_text().strip()
def L(way,w,style='',kind='horizontal'): return f'<div class="logo" style="width:{w};{style}">{logo(kind,way)}</div>'
def qr(url,color,size): 
    q=segno.make(url,error='m'); b=io.BytesIO(); q.save(b,kind='svg',border=0,dark=color,xmldecl=False,svgclass=None,lineclass=None,omitsize=True); return f'<div style="width:{size};height:{size};flex:none">{b.getvalue().decode()}</div>'
def page(name,w,h,body,css='',png=None,jpg=None,pdf=None,scale=1,pages=False,transparent=False,bg=''):
    f=OUT/f'{name}.html'; f.parent.mkdir(parents=True,exist_ok=True); depth='../'*(name.count('/'))
    b=body if pages else f'<div class="pg {bg}">{body}</div>'
    f.write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>{name}</title><style>{BASE.replace("../fonts/",depth+"../fonts/")}@page{{size:{w}px {h}px;margin:0}}:root{{--w:{w}px;--h:{h}px}}{css}</style><body>{b}</body></html>')
    JOBS.append({k:v for k,v in dict(html=str(f),w=w,h=h,scale=scale,png=png and str(png),jpg=jpg and str(jpg),pdf=pdf and str(pdf),transparent=transparent).items() if v})
def run():
    json.dump(JOBS,open(HERE/'.build/j.json','w')); subprocess.run(['node','render.mjs','.build/j.json'],cwd=HERE,check=True); JOBS.clear()
