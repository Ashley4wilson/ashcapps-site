from core import *
# ---------- icons: 24 grid, 1.75 line, round joins (same drawing style as the icons on start-a-nonprofit.html)
doc='M14 3H6v18h12V7z M14 3v4h4'
I={
'start-a-nonprofit':'M4 20h16 M6 20V10 M10 20V10 M14 20V10 M18 20V10 M3 10l9-6 9 6z',
'government-contracts':'M4 21V3 M4 4h14l-3 4 3 4H4 M9 21h11 M9 17h8',
'grants':'@c12,12,9 M12 7v10 M15 9.2c-.6-.8-1.700-1.200-3-1.200-1.700 0-3 .8-3 2s1.300 1.700 3 2 3 .8 3 2-1.300 2-3 2c-1.300 0-2.400-.4-3-1.200',
'communications':'M4 10v4h3l9 5V5l-9 5z M7 14l1.500 6h2.500 M19 9.500c.9.6 1.400 1.500 1.400 2.500s-.5 1.900-1.400 2.500',
'check-a-nonprofit':'M13 21H5V3h9l4 4v3 M14 3v4h4 @c15.500,15.500,3.500 M18 18l3 3 M8 9h3 M8 13h2',
'training':'M3 4h18 M5 4v11h14V4 M12 15v3 M8 21l4-3 4 3 M9 11V9.500 M12 11V7.500 M15 11V8.500',
'research':'M12 6c-2-1.700-5-2-9-2v14c4 0 7 .3 9 2 2-1.700 5-2 9-2V4c-4 0-7 .3-9 2z M12 6v14',
'guides-and-templates':'M7 3h12v14H7z M7 17H5V7 M5 17v4h10v-4 M10.500 7h5 M10.500 10.500h5',
'board':'@c9,8,3 @c17,9,2.500 M3 20c0-3.300 2.700-6 6-6s6 2.700 6 6 M15 14.500c3 0 6 1.800 6 5.500',
'support':'M21 12a8 8 0 0 1-11.600 7.100L4 20l1-4.600A8 8 0 1 1 21 12z',
'tax-return':doc+' M9 11h6 M9 14.500h6 M9 18h3',
'bylaws':'M7 4h12v13 M7 4c-1.500 0-2.500 1-2.500 2.500V8H7 M7 4v13.500C7 19.500 8 20.500 9.500 20.500H18c1.500 0 3-1 3-3.500h-9c0 2.500-1 3.500-2.500 3.500 M10.500 8.500h5 M10.500 12h5',
'certificate':'M3 4h18v12h-5 M8 16H3V4 @c12,14,3 M10 16.500V22l2-1.300L14 22v-5.500 M7 8h10',
'registration':'M3 5h18v14H3z @c8.500,11,2 M5.500 16c.3-1.600 1.500-2.500 3-2.500s2.700.9 3 2.500 M14 10h4 M14 13.500h4',
'donor':'M12 20S4 15 4 9.500C4 7 5.900 5 8.200 5c1.600 0 3 .9 3.800 2.300C12.800 5.900 14.200 5 15.800 5 18.100 5 20 7 20 9.500 20 15 12 20 12 20z',
'event':'M4 6h16v14H4z M4 10h16 M8 3v4 M16 3v4 M12 12.500l.9 1.800 2 .3-1.450 1.400.35 2-1.800-.95-1.800.95.35-2-1.450-1.400 2-.3z',
'press':'M4 5h13v14H6c-1.200 0-2-.8-2-2z M17 9h3v8c0 1.200-.8 2-2 2h-1 M7 8.500h7 M7 12h3v3.500H7z M12.500 12H14 M12.500 15.500H14',
'mural':'M4 4h16v11H4z M4 12l4-4 4 4 3-2.500 5 4 M12 15v6 M9 21h6',
'deadline':'@c12,13,8 M12 9v4l3 2 M9 2.500h6 M19 5l1.500 1.500',
'proposal':doc+' M8.500 17c1.200-2.500 2-3 2.300-2.200.3.9-.4 2.200.6 2.200.8 0 1-.9 1.600-.9.500 0 .5.900 1.200.900h1 M9 10.500h5',
'calendar':'M4 6h16v14H4z M4 10h16 M8 3v4 M16 3v4 M8 14h2 M14 14h2 M8 17h2',
'phone':'M5 4h4l1.500 4.500L8 10.500c1 2.300 3.200 4.500 5.500 5.500l2-2.500L20 15v4c0 .6-.4 1-1 1C11.300 20 4 12.700 4 5c0-.6.4-1 1-1z',
'mail':'M3 5h18v14H3z M3 6l9 7 9-7',
'location':'M12 21s-7-6-7-11.500a7 7 0 0 1 14 0C19 15 12 21 12 21z @c12,9.500,2.500',
'link':'M10 14a4 4 0 0 0 5.700 0l3.500-3.500a4 4 0 0 0-5.700-5.700L12 6.300 M14 10a4 4 0 0 0-5.700 0l-3.500 3.500a4 4 0 0 0 5.700 5.700l1.500-1.500',
'external-link':'M13 4h7v7 M20 4l-9 9 M18 14v6H4V6h6',
'download':'M12 3v12 M7 10.500l5 5 5-5 M4 20h16','upload':'M12 16V4 M7 8.500l5-5 5 5 M4 20h16',
'search':'@c10.500,10.500,6.500 M15.500 15.500L21 21','menu':'M4 7h16 M4 12h16 M4 17h16','close':'M5 5l14 14 M19 5L5 19',
'plus':'M12 5v14 M5 12h14','minus':'M5 12h14','check':'M4.500 12.500l5 5 10-11','check-circle':'@c12,12,9 M8 12.500l3 3 5.500-6',
'arrow-right':'M4 12h16 M14 6l6 6-6 6','arrow-left':'M20 12H4 M10 6l-6 6 6 6','chevron-down':'M6 9l6 6 6-6',
'info':'@c12,12,9 M12 11v5.500 M12 7.500v.1','alert':'M12 4L2.500 20h19z M12 10v4.500 M12 17.300v.1','lock':'M5 11h14v10H5z M8 11V8a4 4 0 0 1 8 0v3 M12 15v2',
'user':'@c12,8,4 M4 21c0-4 3.500-7 8-7s8 3 8 7','folder':'M3 6h6l2 2.500h10V19H3z','file':doc,'checklist':'M3 6l1.500 1.500L7 5 M3 12l1.500 1.500L7 11 M3 18l1.500 1.500L7 17 M11 6.500h10 M11 12.500h10 M11 18.500h10',
'edit':'M4 20l1-4L16.500 4.500l3 3L8 19z M14.500 6.500l3 3','share':'@c6,12,2.500 @c18,6,2.500 @c18,18,2.500 M8.200 10.900l7.600-3.800 M8.200 13.100l7.600 3.800','filter':'M4 5h16l-6 8v6l-4 2v-8z','play':'M7 4l13 8-13 8z','cart':'M3 4h3l2.500 11H18l2.500-8H7 @c10,19,1.500 @c17,19,1.500',
'chart-bar':'M4 20h16 M7 20v-6 M12 20V6 M17 20v-9','chart-line':'M4 4v16h16 M7 15l4-5 3 3 5-7','table':'M3 5h18v14H3z M3 10h18 M3 14.500h18 M9 5v14','database':'M4 6c0-1.700 3.600-3 8-3s8 1.300 8 3-3.600 3-8 3-8-1.300-8-3z M4 6v12c0 1.700 3.600 3 8 3s8-1.300 8-3V6 M4 12c0 1.700 3.600 3 8 3s8-1.300 8-3',
}
def body(s):
    out=''; 
    for x,y,r in re.findall(r'@c([\d.]+),([\d.]+),([\d.]+)',s): out+=f'<circle cx="{x}" cy="{y}" r="{r}"/>'
    p=re.sub(r'@c\S+','',s).strip(); return out+(f'<path d="{re.sub(" +"," ",p)}"/>' if p else '')
ST='fill="none" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"'
def icon(n,color='currentColor',size=''): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" {size} {ST} stroke="{color}">{body(I[n])}</svg>'
# ---------- the ring device and patterns
RD=d(RING); RW,RH=bbox(RING)[2],bbox(RING)[3]
def ring(color,op=1,extra=''): return f'<svg {"data-soft" if color in (C["navy-light"],C["mist"]) else ""} class="ring" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {RW:.2f} 100" {extra}><path fill="{color}" fill-opacity="{op}" d="{RD}"/></svg>'
def pat(kind,bg,fg,fg2):
    if kind=='rings':
        g=''
        for i,(x,y,a) in enumerate([(0,0,0),(120,0,90),(0,120,270),(120,120,180)]): g+=f'<g transform="translate({x+60} {y+60}) rotate({a}) scale(.86) translate({-RW/2:.2f} -50)"><path d="{RD}" fill="{fg if i%3 else fg2}"/></g>'
        return 240,240,g
    if kind=='forms':   # ruled lines and check boxes, from the paperwork itself
        g=''
        for r in range(4):
            y=30+r*60; g+=f'<rect x="20" y="{y-9}" width="18" height="18" rx="3" fill="none" stroke="{fg}" stroke-width="2"/>'
            if r in(0,2): g+=f'<path d="M24.500 {y}l4 4 7-9" fill="none" stroke="{fg2}" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round"/>'
            g+=f'<path d="M54 {y+8}H{[220,180,200,150][r]}" stroke="{fg}" stroke-width="2" fill="none"/>'
        return 240,240,g
    if kind=='arcs':
        g=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{fg if r!=48 else fg2}" stroke-width="2"/>' for x,y in((0,0),(240,0),(0,240),(240,240),(120,120)) for r in(24,48,72)); return 240,240,g
    if kind=='mark-repeat':
        m=d(MARK); g=''.join(f'<path transform="translate({x} {y}) scale(.4)" d="{m}" fill="{fg}"/>' for x,y in((42,40),(162,160)))+f'<circle cx="180" cy="60" r="3" fill="{fg2}"/><circle cx="60" cy="180" r="3" fill="{fg2}"/>'; return 240,240,g
PW={'navy':('navy','navy-light','terracotta'),'sand':('sand','mist','terracotta'),'terracotta':('terracotta-dark','terracotta','blush')}
def patsvg(k,way):
    b,f,g=PW[way]; w,h,x=pat(k,C[b],C[f],C[g]); return w,h,C[b],x
# ---------- illustrations: flat paper objects over the ring
def paper(x,y,w,h,rot=0,lines=(),fill='white',extra=''):
    g=f'<g transform="translate({x} {y}) rotate({rot} {w/2} {h/2})"><rect x="6" y="8" width="{w}" height="{h}" rx="6" fill="{C["ink"]}" fill-opacity=".18"/><rect width="{w}" height="{h}" rx="6" fill="{C[fill]}"/>'
    for (lx,ly,lw,c,t) in lines: g+=f'<rect x="{lx}" y="{ly}" width="{lw}" height="{t}" rx="{t/2}" fill="{C[c]}"/>'
    return g+extra+'</g>'
def tick(x,y,s=1,c='terracotta-dark'): return f'<g transform="translate({x} {y}) scale({s})"><circle r="14" fill="{C[c]}"/><path d="M-6 0l4 5 8-9" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>'
def box(x,y,on=False): return f'<rect x="{x}" y="{y}" width="16" height="16" rx="3" fill="none" stroke="{C["navy"]}" stroke-width="2.500"/>'+(f'<path d="M{x+3.500} {y+8}l3.500 4 6-8" fill="none" stroke="{C["terracotta-dark"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' if on else '')
def seal(x,y,s=.4,c='terracotta-dark'): return f'<g transform="translate({x} {y})"><circle r="26" fill="{C[c]}"/><path transform="translate({-MW*.16} -16) scale(.32)" d="{d(MARK)}" fill="{C["sand"]}"/></g>'
def lines(w,ys,c='mist',x=24,t=6,wid=None): return [(x,y,(w-2*x)*(f if wid is None else 1),c,t) for y,f in ys]
IL={}
IL['board-packet']=('sand','terracotta',paper(150,120,230,300,-9,lines(230,[(120,1),(140,.9),(160,1),(180,.6)]))+paper(230,95,230,300,5,[(24,34,120,'navy',12),(24,58,80,'terracotta-dark',6)]+lines(230,[(100,1),(120,.85),(140,1),(160,.7),(200,1),(220,.9)]),)+paper(330,190,200,250,-3,[(24,150,110,'sand',12),(24,174,70,'terracotta',6)],'navy',f'<path transform="translate(24 34) scale(.5)" d="{d(MARK)}" fill="{C["terracotta"]}"/><rect y="238" width="200" height="12" rx="4" fill="{C["terracotta"]}"/>'))
g=''.join(f'<rect x="20" y="{70+i*34}" width="340" height="1.500" fill="{C["mist"]}"/><rect x="24" y="{82+i*34}" width="{[110,90,120,80,100][i]}" height="8" rx="4" fill="{C["navy"]}"/><rect x="170" y="{82+i*34}" width="60" height="8" rx="4" fill="{C["mist"]}"/><rect x="262" y="{77+i*34}" width="{[84,60,72,44,84][i]}" height="17" rx="8.500" fill="{C[["terracotta-dark","slate","blush","slate","terracotta-dark"][i]]}"/>' for i in range(5))
IL['grant-tracker']=('navy','terracotta',paper(110,130,380,260,0,[(24,28,150,'navy',14)],'white',g)+paper(360,330,190,110,6,[(20,24,70,'slate',6)],'paper',f'<rect x="20" y="44" width="150" height="16" rx="8" fill="{C["mist"]}"/><rect x="20" y="44" width="100" height="16" rx="8" fill="{C["terracotta-dark"]}"/><rect x="20" y="76" width="90" height="7" rx="3.500" fill="{C["mist"]}"/>'))
st=''.join(tick(40,84+i*46,.8) if i<4 else f'<circle cx="40" cy="{84+i*46}" r="10" fill="none" stroke="{C["mist"]}" stroke-width="3"/>' for i in range(5))+''.join(f'<rect x="66" y="{80+i*46}" width="{[170,130,150,120,160][i]}" height="8" rx="4" fill="{C["navy" if i<4 else "mist"]}"/>' for i in range(5))
IL['step-by-step']=('terracotta-dark','navy',paper(180,90,290,330,4,[(24,28,130,'navy',14),(24,52,240,'mist',5),(24,52,190,'terracotta-dark',5)],'white',st))
IL['press-release']=('mist','sand',paper(150,110,250,320,-6,[(24,36,190,'navy',14),(24,60,150,'navy',14),(24,88,90,'terracotta-dark',6)]+lines(250,[(116,1),(134,.95),(152,1),(170,.6),(200,1),(218,.9),(236,1),(254,.5)]))+f'<g transform="translate(355 215) rotate(-8)"><path d="M0 50v50h36l110 62V-12L36 50z" fill="{C["navy"]}"/><path d="M36 50v50l110 62V-12z" fill="{C["terracotta-dark"]}"/><path d="M14 100l14 66h34l-14-60z" fill="{C["navy"]}"/><path d="M168 40c22 16 22 54 0 70 M186 16c40 28 40 90 0 118" fill="none" stroke="{C["navy"]}" stroke-width="9" stroke-linecap="round"/></g>')
IL['read-the-record']=('sand','navy',paper(160,90,270,340,-3,[(24,34,140,'navy',14)]+lines(270,[(76,1),(96,.9),(116,1),(136,.8),(176,1),(196,.9),(216,1),(236,.6),(276,1)]),)+f'<g transform="translate(400 300)"><circle r="82" fill="{C["paper"]}"/><rect x="-54" y="-26" width="108" height="13" rx="6" fill="{C["navy"]}"/><rect x="-54" y="0" width="76" height="13" rx="6" fill="{C["terracotta-dark"]}"/><rect x="-54" y="26" width="94" height="13" rx="6" fill="{C["mist"]}"/><circle r="82" fill="none" stroke="{C["terracotta-dark"]}" stroke-width="16"/><path d="M62 62l64 64" stroke="{C["terracotta-dark"]}" stroke-width="22" stroke-linecap="round"/></g>')
IL['training-session']=('navy','slate',f'<rect x="126" y="98" width="360" height="226" rx="8" fill="{C["paper"]}"/><rect x="110" y="86" width="392" height="16" rx="8" fill="{C["terracotta"]}"/>'+f'<rect x="160" y="134" width="150" height="14" rx="7" fill="{C["navy"]}"/>'+''.join(f'<rect x="{160+i*46}" y="{290-h}" width="28" height="{h}" rx="4" fill="{C[c]}"/>' for i,(h,c) in enumerate([(50,"mist"),(78,"mist"),(64,"mist"),(110,"terracotta-dark")]))+''.join(box(372,170+i*36,i<2)+f'<rect x="398" y="{174+i*36}" width="{[56,44,60][i]}" height="8" rx="4" fill="{C["mist"]}"/>' for i in range(3))+''.join(f'<circle cx="{x}" cy="410" r="30" fill="{C[c]}"/><path d="M{x-58} 520c0-44 26-70 58-70s58 26 58 70z" fill="{C[c]}"/>' for x,c in((170,"terracotta"),(306,"blush"),(442,"terracotta"))))
def illo(n):
    bg,rc,g=IL[n]; return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 500"><clipPath id="c-{n}"><rect width="620" height="500"/></clipPath><g clip-path="url(#c-{n})"><rect width="620" height="500" fill="{C[bg]}"/><path transform="translate(92 26) scale(4.480)" d="{RD}" fill="{C[rc]}"/>{g}</g></svg>'
if __name__=='__main__':
    for sub in('icons/svg','icons/png-navy','patterns','illustration'): (BRAND/sub).mkdir(parents=True,exist_ok=True)
    J=[]
    for n in I:
        (BRAND/f'icons/svg/{n}.svg').write_text(icon(n)); (HERE/'.build'/f'i-{n}.svg').write_text(icon(n,C['navy'])); J.append(dict(svg=str(HERE/'.build'/f'i-{n}.svg'),w=256,h=256,png=f'{BRAND}/icons/png-navy/{n}.png',transparent=True))
    (BRAND/'icons/ashcapps-icons-sprite.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" style="display:none">'+''.join(f'<symbol id="ac-{n}" viewBox="0 0 24 24"><g {ST} stroke="currentColor">{body(I[n])}</g></symbol>' for n in I)+'</svg>\n')
    for k in('rings','forms','arcs','mark-repeat'):
        for way in PW:
            w,h,b,x=patsvg(k,way); f=BRAND/f'patterns/{k}-{way}-tile.svg'; f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="{b}"/>{x}</svg>\n')
            t=HERE/'.build'/f'p-{k}-{way}.svg'; t.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080"><defs><pattern id="p" width="{w}" height="{h}" patternUnits="userSpaceOnUse">{x}</pattern></defs><rect width="1920" height="1080" fill="{b}"/><rect width="1920" height="1080" fill="url(#p)"/></svg>'); J.append(dict(svg=str(t),w=1920,h=1080,png=f'{BRAND}/patterns/{k}-{way}-1920x1080.png'))
    for n,c in(('terracotta','terracotta'),('navy-light','navy-light'),('sand','sand'),('navy','navy'),('mist','mist')): (BRAND/f'patterns/ring-{n}.svg').write_text(ring(C[c])+'\n')
    for n in IL: f=BRAND/f'illustration/{n}.svg'; f.write_text(illo(n)+'\n'); J.append(dict(svg=str(f),w=1240,h=1000,png=f'{BRAND}/illustration/{n}.png'))
    json.dump(J,open(HERE/'.build/j.json','w')); subprocess.run(['node','render.mjs','.build/j.json'],cwd=HERE,check=True); print(len(I),'icons')
