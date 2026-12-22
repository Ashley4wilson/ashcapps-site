"""Shared drawing code. Every logo file comes from the shapes here, so nothing is redrawn by hand."""
import json, re, io, subprocess, pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.basePen import decomposeQuadraticSegment
import pikepdf
HERE = pathlib.Path(__file__).resolve().parent
BRAND = HERE.parent
PRIVATE = BRAND.parent / 'brand-private'
T = json.load(open(HERE/'tokens.json'))
C = {k: v['hex'] for k, v in T['color'].items()}
CMYK = {v['hex'].upper(): v['cmyk'] for v in T['color'].values()}
CMYK.update({'#FFFFFF': [0,0,0,0], '#000000': [0,0,0,100]})
C['white'], C['black'] = '#FFFFFF', '#000000'

# the CA mark, taken from the live website favicon.svg
_src = (BRAND.parent/'favicon.svg').read_text()
MARK_D = re.findall(r' d="([^"]+)"', _src)
def parse(d):
    out, tok = [], re.findall(r'[MLCZHV]|-?[\d.]+', d); i = 0; op = None; cur=(0,0)
    n = {'M':2,'L':2,'C':6}
    while i < len(tok):
        if tok[i] in 'MLCZ': op = tok[i]; i += 1
        if op == 'Z': out.append(('Z', [])); continue
        v = list(map(float, tok[i:i+n[op]])); i += n[op]
        out.append((op, [(v[j], v[j+1]) for j in range(0, len(v), 2)]))
        if op == 'M': op = 'L'
    return out
def xf(p, s=1, dx=0, dy=0): return [(o, [(x*s+dx, y*s+dy) for x, y in q]) for o, q in p]
def bbox(p):
    q = [a for o, s in p for a in s]; xs=[a[0] for a in q]; ys=[a[1] for a in q]
    return min(xs), min(ys), max(xs), max(ys)
def d(p, n=3):
    f=lambda v: ('%.*f' % (n, v)).rstrip('0').rstrip('.') or '0'
    return ' '.join(o + ' '.join(f(x)+' '+f(y) for x, y in q) for o, q in p)
_all = [parse(x) for x in MARK_D]
x0, y0, x1, y1 = bbox(sum(_all, []))
SC = 100/(y1-y0)
MARK_PARTS = [xf(p, SC, -x0*SC, -y0*SC) for p in _all]   # height is exactly 100
def rev(p):
    """Reverse a closed path so two overlapping shapes add together instead of cutting holes."""
    out=[]; sub=[]
    def flush():
        if not sub: return
        pts=[sub[0][1][0]]; seg=[]
        for o,q in sub[1:]: seg.append((o,pts[-1],q)); pts.append(q[-1])
        out.append(('M',[pts[-1]]))
        for o,st,q in reversed(seg): out.append((o,[st] if o=='L' else [q[1],q[0],st]))
        out.append(('Z',[])); sub.clear()
    for o,q in p:
        if o=='M': flush()
        if o!='Z': sub.append((o,q))
    flush(); return out
MARK = rev(MARK_PARTS[0]) + MARK_PARTS[1]
RING = max(MARK_PARTS, key=lambda p: bbox(p)[3]-bbox(p)[1])  # the open C on its own
MW = bbox(MARK)[2]

_fonts = {}
def text(s, font, size, x=0, y=0, track=0):
    """Outline text. y is the baseline. track is in em. Returns path, width."""
    f = _fonts.setdefault(font, TTFont(HERE/'fonts'/f'{font}.ttf')); gs, cm = f.getGlyphSet(), f.getBestCmap()
    k = size/f['head'].unitsPerEm; out = []
    for ch in s:
        g = cm[ord(ch)]; pen = DecomposingRecordingPen(gs); gs[g].draw(pen); cur = None
        P = lambda a: (x+a[0]*k, y-a[1]*k)
        for op, a in pen.value:
            if op == 'moveTo': cur=a[0]; out.append(('M',[P(cur)]))
            elif op == 'lineTo': cur=a[0]; out.append(('L',[P(cur)]))
            elif op == 'curveTo': out.append(('C',[P(q) for q in a])); cur=a[-1]
            elif op == 'qCurveTo':
                if a[-1] is None:
                    pts=list(a[:-1]); st=((pts[-1][0]+pts[0][0])/2,(pts[-1][1]+pts[0][1])/2); a=tuple(pts)+(st,); cur=st; out.append(('M',[P(st)]))
                for c1, e in decomposeQuadraticSegment(a):
                    out.append(('C',[P((cur[0]+2/3*(c1[0]-cur[0]),cur[1]+2/3*(c1[1]-cur[1]))),P((e[0]+2/3*(c1[0]-e[0]),e[1]+2/3*(c1[1]-e[1]))),P(e)])); cur=e
            else: out.append(('Z',[]))
        x += f['hmtx'][g][0]*k + track*size
    return out, x - track*size

def layers_svg(layers, w, h, bg=None, title='AshCapps Media'):
    b = f'<rect width="{w:g}" height="{h:g}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" role="img" aria-label="{title}"><title>{title}</title>{b}'
            + ''.join(f'<path fill="{c}" d="{d(p)}"/>' for p, c in layers) + '</svg>\n')
def layers_pdf(layers, w, h, path, cmyk=True, bg=None, pt=1.0):
    s = []
    def col(c):
        if cmyk: return ' '.join('%.3f' % (v/100) for v in CMYK[c.upper()])+' k'
        return ' '.join('%.4f' % (int(c[i:i+2],16)/255) for i in (1,3,5))+' rg'
    if bg: s.append(f'{col(bg)} 0 0 {w*pt:.3f} {h*pt:.3f} re f')
    for p, c in layers:
        s.append(col(c))
        for o, q in p:
            v = ' '.join('%.3f %.3f' % (x*pt, (h-y)*pt) for x, y in q)
            s.append(v+' '+{'M':'m','L':'l','C':'c','Z':'h'}[o])
        s.append('f')
    pdf = pikepdf.new(); pdf.add_blank_page(page_size=(w*pt, h*pt))
    pdf.pages[0].Contents = pdf.make_stream('\n'.join(s).encode())
    pdf.save(path)
