"""Apparel art and flat mockups, email signature, photo crops, sample charts."""
from shell import *
from make_logos import horizontal, stacked
from PIL import Image, ImageDraw
K=json.load(open(HERE/('contact.json' if (HERE/'contact.json').exists() else 'contact.example.json'))); X=json.load(open(HERE/'contact.example.json'))
# ---------- apparel: art at real size, vector, no background
A=BRAND/'environment/apparel'; A.mkdir(parents=True,exist_ok=True)
def art(n,fn,ink,words,inch):
    m,w,W,H=fn(); ly=[(p,C[c]) for p,c in((m,ink),(w,words)) if p]
    (A/f'{n}.svg').write_text(layers_svg(ly,W,H).replace('<svg ',f'<svg width="{inch}in" height="{inch*H/W:.3f}in" ')); layers_pdf(ly,W,H,A/f'{n}.pdf',True,None,inch*72/W)
mk=lambda:(MARK,[],MW,100)
art('left-chest-logo-for-navy-3.5in',horizontal,'terracotta','sand',3.5); art('left-chest-logo-for-light-3.5in',horizontal,'terracotta','navy',3.5)
art('left-chest-one-color-sand-3.5in',horizontal,'sand','sand',3.5); art('embroidery-mark-terracotta-2in',mk,'terracotta','navy',2)
art('front-large-mark-terracotta-10in',mk,'terracotta','navy',10); art('back-stacked-for-navy-9in',stacked,'terracotta','sand',9); art('tote-stacked-one-color-navy-8in',stacked,'navy','navy',8)
TEE='M150 60 L230 30 C255 75 345 75 370 30 L450 60 L560 190 L480 245 L450 210 L450 600 Q300 618 150 600 L150 210 L120 245 L40 190 Z'
def put(kind,way,x,y,w):
    s=logo(kind,way); vb=[float(v) for v in re.search(r'viewBox="([^"]+)"',s)[1].split()]; return f'<svg x="{x}" y="{y}" width="{w}" height="{w*vb[3]/vb[2]:.1f}" viewBox="0 0 {vb[2]} {vb[3]}">{re.sub(r"^<svg[^>]*>|</svg>$","",s)}</svg>'
def tee(col,a,back=0,polo=0):
    nk='M230 30 C255 '+('48 345 48' if back else '75 345 75')+' 370 30'; p=TEE if not back else TEE.replace('C255 75 345 75','C255 48 345 48')
    ex=f'<path d="M230 30 L262 96 L300 70 L338 96 L370 30" fill="{col}" stroke="rgba(0,0,0,.25)" stroke-width="2.500"/><path d="M300 70V170" stroke="rgba(0,0,0,.25)" stroke-width="2.500"/>' if polo else f'<path d="{nk}" transform="translate(0 9)" fill="none" stroke="rgba(0,0,0,.18)" stroke-width="2.500"/>'
    return f'<svg viewBox="0 0 600 640" style="width:100%;display:block"><path d="{p}" fill="{col}"/><path d="M150 210V130M450 210V130" stroke="rgba(0,0,0,.14)" stroke-width="2.500"/>{ex}{a}</svg>'
tote=f'<svg viewBox="0 0 600 640" style="width:100%;display:block"><path d="M205 210C205 20 395 20 395 210" fill="none" stroke="#E6DCC9" stroke-width="22"/><path d="M130 200H470L490 610H110Z" fill="#F2EADB"/><path d="M130 200H470L471.500 226H128.500Z" fill="rgba(0,0,0,.06)"/>{put("stacked","navy",190,320,220)}</svg>'
MOCK={'tee-navy-front':tee(C['navy'],put('mark','terracotta',212,190,180)),'tee-navy-back':tee(C['navy'],put('stacked','reversed',180,170,240),1),'polo-sand':tee('#EFE7DA',put('horizontal','color',330,180,96),0,1),'tote':tote}
CARD='.m{position:absolute;border-radius:10px}'
for n,s in MOCK.items(): page('mock/'+n,1200,1200,f'<div class="abs" style="left:130px;top:100px;width:940px">{s}</div>',CARD,png=A/f'mockup-{n}.png',bg='ms' if 'navy' in n else 'sd' if n=='x' else 'ms')
# ---------- sample charts, in the brand chart colors: plain white, black text, numbers on the bars
V=BRAND/'data-viz'; V.mkdir(exist_ok=True); CH=T['chart']
def bar_h(title,rows,note,fmt,w=1200):
    mx=max(v for _,v in rows); L0=330; sc=(w-L0-180)/mx; y=130; s=''
    for i,(l,v) in enumerate(rows): s+=f'<text x="{L0-18}" y="{y+29}" text-anchor="end">{l}</text><path d="M{L0} {y}h{v*sc-4:.1f}a4 4 0 0 1 4 4v36a4 4 0 0 1-4 4H{L0}z" fill="{CH[0]}"/><text x="{L0+v*sc+14:.0f}" y="{y+30}" font-weight="600">{fmt(v)}</text>'; y+=66
    return svgc(w,y+70,title,s+f'<path d="M{L0} 118V{y-10}" stroke="#444" stroke-width="1.500"/>',note)
def svgc(w,h,title,s,note): return h,f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Inter Tight,S,sans-serif" font-size="22" fill="#000"><rect width="{w}" height="{h}" fill="#fff"/><text x="40" y="62" font-family="Fraunces,T,serif" font-weight="500" font-size="32">{title}</text>{s}<text x="40" y="{h-26}" font-size="18" fill="#333">{note}</text></svg>'
def lines(title,xs,ser,note,fmt,mx,w=1200,h=640):
    x0,x1,y0,y1=110,w-230,h-110,110; X_=lambda i:x0+(x1-x0)*i/(len(xs)-1); Y=lambda v:y0-(y0-y1)*v/mx; s=''
    for k in range(5): v=mx*k/4; s+=f'<path d="M{x0} {Y(v)}H{x1}" stroke="{"#444" if k==0 else "#DDD"}" stroke-width="1.500"/><text x="{x0-14}" y="{Y(v)+7}" text-anchor="end" font-size="20">{fmt(v)}</text>'
    s+=''.join(f'<text x="{X_(i)}" y="{y0+34}" text-anchor="middle" font-size="20">{x}</text>' for i,x in enumerate(xs))
    for i,(n,vs) in enumerate(ser): s+=f'<path d="M'+'L'.join(f'{X_(j):.1f} {Y(v):.1f}' for j,v in enumerate(vs))+f'" fill="none" stroke="{CH[i]}" stroke-width="3.500" stroke-linejoin="round"/>'+f'<circle cx="{x1}" cy="{Y(vs[-1])}" r="7" fill="{CH[i]}" stroke="#fff" stroke-width="2"/><text x="{x1+18}" y="{Y(vs[-1])+7}" font-weight="600">{n}</text>'
    return svgc(w,h,title,s,note)
SAMPLE='Sample numbers, to show the style.'
CHARTS={'bar-chart':bar_h('Largest expenses, 2025',[('Program staff',412000),('Food purchases',287000),('Rent and utilities',96000),('Fundraising',54000)],SAMPLE,lambda v:f'${v/1000:.0f}K'),
 'line-chart':lines('Money in and money out',['2021','2022','2023','2024','2025'],[('Money in',[610,680,720,860,940]),('Money out',[590,640,700,770,850])],SAMPLE+' In thousands of dollars.',lambda v:f'${v:.0f}K',1000)}
def stack():
    rows=[('2023',[52,28,20]),('2024',[48,33,19]),('2025',[44,38,18])]; nm=['Donations','Grants','Events']; s=''; w=1200; x0=130; sc=(w-x0-60)/100
    for i,n in enumerate(nm): s+=f'<rect x="{x0+i*190}" y="98" width="20" height="20" rx="4" fill="{CH[i]}"/><text x="{x0+30+i*190}" y="116">{n}</text>'
    y=146
    for l,vs in rows:
        x=x0; s+=f'<text x="{x0-18}" y="{y+38}" text-anchor="end">{l}</text>'
        for i,v in enumerate(vs): s+=f'<rect x="{x:.1f}" y="{y}" width="{v*sc-3:.1f}" height="58" rx="4" fill="{CH[i]}"/><text x="{x+16:.1f}" y="{y+37}" font-weight="600" fill="{"#000" if i==2 else "#fff"}">{v}%</text>'; x+=v*sc
        y+=76
    return svgc(w,y+64,'Where the money comes from',s,SAMPLE)
CHARTS['stacked-bar']=stack()
if __name__=='__main__':
    for n,(h,s) in CHARTS.items(): (V/f'{n}.svg').write_text(s); page('viz/'+n,1200,h,s,png=V/f'{n}.png',scale=2)
    # ---------- photo crops: cropping only, nothing else is changed
    P=BRAND/'photography'; P.mkdir(exist_ok=True); im=Image.open(BRAND.parent/'img/ashley-capps.jpg').convert('RGB')
    im.save(P/'ashley-capps-square-900.jpg',quality=93); im.crop((100,0,820,900)).save(P/'ashley-capps-4x5-720x900.jpg',quality=93)
    m=Image.new('L',(3600,3600),0); ImageDraw.Draw(m).ellipse((0,0,3599,3599),fill=255); r=im.convert('RGBA'); r.putalpha(m.resize((900,900),Image.LANCZOS)); r.save(P/'ashley-capps-circle-900.png')
    u='file://'+str(P/'ashley-capps-4x5-720x900.jpg')
    page('photo/speaker-card',1080,1080,f'<img src="../../../photography/ashley-capps-4x5-720x900.jpg" style="position:absolute;right:0;top:0;height:1064px;width:560px;object-fit:cover;object-position:46% 0">{L("reversed","300px","position:absolute;left:64px;top:64px")}<h1 class="abs" style="left:64px;top:470px;font-size:88px;width:440px">Ashley <em>Capps</em></h1><p class="abs" style="left:64px;top:690px;width:400px;font-size:28px">Founder and Principal,<br>AshCapps Media</p><p class="abs" style="left:64px;bottom:70px;font-size:26px">ashcapps.co</p><div class="band" style="height:16px"></div>',png=P/'speaker-card-1080.png',bg='nv')
    # ---------- email signature: plain table so Gmail keeps it. Uses an image that is already live on ashcapps.co
    def sig(k): return f'''<table cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;font-family:Arial,Helvetica,sans-serif;color:#15232F"><tr>
<td style="padding:0 16px 0 0;vertical-align:top"><a href="https://ashcapps.co"><img src="https://ashcapps.co/favicon-96.png" width="56" height="56" alt="AshCapps Media" style="display:block;border:0"></a></td>
<td style="padding:0 0 0 16px;border-left:2px solid #C97C5B;font-size:14px;line-height:20px;vertical-align:top"><span style="font-family:Georgia,serif;font-size:18px;line-height:24px;color:#1A2E40"><b>{k["name"]}</b></span><br>{k["title"]}, AshCapps Media<br>{k["phone"]}<br><a href="mailto:{k["email"]}" style="color:#B55A3A;text-decoration:none">{k["email"]}</a><br><a href="https://ashcapps.co" style="color:#B55A3A;text-decoration:none">ashcapps.co</a> &nbsp;|&nbsp; <a href="https://calendly.com/ashcapps/new-meeting" style="color:#B55A3A;text-decoration:none">Book a free call</a></td></tr></table>'''
    how='<p style="font:15px/22px Arial;max-width:560px;margin:0 0 28px">Select the signature below, copy it, then in Gmail open Settings, See all settings, Signature, and paste.</p>'
    for f,k in((PRIVATE/'email-signature.html',K),(BRAND/'templates/email-signature-template.html',X)): f.parent.mkdir(parents=True,exist_ok=True); f.write_text('<!doctype html><meta charset="utf-8"><title>Email signature</title><body style="margin:40px">'+how+sig(k)+'</body>')
    run()
