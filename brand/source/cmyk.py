"""Turns a Chromium PDF into a print PDF: every brand color becomes its exact CMYK mix, photos are converted, trim and bleed boxes are set."""
from core import *
from PIL import Image, ImageCms
import zlib
_t=ImageCms.buildTransform(ImageCms.createProfile('sRGB'),'/usr/share/color/icc/ghostscript/default_cmyk.icc','RGB','CMYK',1)
NEAR={tuple(int(h[i:i+2],16) for i in(1,3,5)):v for h,v in CMYK.items()}
def conv(rgb):
    v=tuple(round(float(x)*255) for x in rgb)
    for k,c in NEAR.items():
        if max(abs(a-b) for a,b in zip(k,v))<=1: return [x/100 for x in c]
    return [round(x/255,3) for x in ImageCms.applyTransform(Image.new('RGB',(1,1),v),_t).getpixel((0,0))]
def stream(pdf,o,res):
    out=[]
    for ops,op in pikepdf.parse_content_stream(o):
        s=str(op)
        if s in('rg','RG'): out.append(([*map(lambda x:pikepdf.Object.parse(b'%.3f'%x),conv(ops))],pikepdf.Operator('k' if s=='rg' else 'K')))
        elif s in('g','G'): out.append(([*map(lambda x:pikepdf.Object.parse(b'%.3f'%x),conv([ops[0]]*3))],pikepdf.Operator('k' if s=='g' else 'K')))
        else: out.append((ops,op))
    return pikepdf.unparse_content_stream(out)
def convert(src,dst,bleed_px=12):
    pdf=pikepdf.open(src); seen=set()
    def walk(res):
        for n,x in (res.get('/XObject',{}) or {}).items():
            if x.objgen in seen: continue
            seen.add(x.objgen)
            if x.Subtype=='/Form':
                g=x.get('/Group')
                if g is not None and '/CS' in g: g.CS=pikepdf.Name.DeviceCMYK
                x.write(stream(pdf,x,None)); walk(x.get('/Resources',{}))
            elif x.Subtype=='/Image' and str(x.get('/ColorSpace'))!='/DeviceGray':
                im=pikepdf.PdfImage(x).as_pil_image().convert('RGB'); c=ImageCms.applyTransform(im,_t); w,h=c.size; sm=x.get('/SMask')
                x.write(zlib.compress(c.tobytes()),filter=pikepdf.Name.FlateDecode); x.ColorSpace=pikepdf.Name.DeviceCMYK; x.BitsPerComponent=8
                for k in('/DecodeParms','/Decode'):
                    if k in x: del x[k]
    for p in pdf.pages:
        p.Contents=pdf.make_stream(stream(pdf,p,None)); walk(p.get('/Resources',{}))
        if '/Group' in p and '/CS' in p.Group: p.Group.CS=pikepdf.Name.DeviceCMYK
        b=bleed_px*.75; a,c,e,f=map(float,p.MediaBox); p.BleedBox=p.MediaBox; p.TrimBox=[a+b,c+b,e-b,f-b]
    pathlib.Path(dst).parent.mkdir(parents=True,exist_ok=True); pdf.save(dst)
