"""Editable templates. Slides (.pptx) and documents (.docx) that open in Google Slides and Google Docs."""
from shell import *
import copy, sys
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_THEME_COLOR as TH
from pptx.oxml import parse_xml
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
TPL=BRAND/'templates'; TPL.mkdir(exist_ok=True); BL=HERE/'.build/t'; BL.mkdir(parents=True,exist_ok=True)
NS='xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'
E_=lambda v:int(round(v*914400))
hx=lambda k:C.get(k,k).lstrip('#').upper()
# ---------- small PNGs the templates use
def png(n,w,h,body,scale=2): page('.t/'+n,w,h,body,'html,body{background:transparent!important}',png=BL/f'{n}.png',scale=scale,transparent=True); return BL/f'{n}.png'
def ringpng(n,col,w,h,size,x,y): return png(n,w,h,ring(C[col],1,f'style="height:{size}px;left:{x}px;top:{y}px"'))
LG={}
for k in('color','reversed','white'): LG[k]=png('logo-'+k,382,101,L(k,'382px'),4)
R={'cover':ringpng('cover','terracotta',470,696,820,0,-60),'soft':ringpng('soft','navy-light',560,696,900,0,-120),'tcs':ringpng('tcs','navy',430,696,760,0,40),'mst':ringpng('mst','sand',430,696,760,0,40),
 'ptc':ringpng('ptc','navy',560,700,660,20,20),'pnv':ringpng('pnv','terracotta',520,520,640,40,-140),'psoft':ringpng('psoft','navy-light',800,1200,1200,60,0),'ptop':ringpng('ptop','blush',460,460,600,20,-160),'story':ringpng('story','terracotta',560,860,820,20,20)}
IM={n:BRAND/f'illustration/{n}.png' for n in('board-packet','grant-tracker','step-by-step','press-release','read-the-record','training-session')}
def illoring(n):   # same drawing without its background, for placing on any color
    s=illo(n); s=re.sub(r'<rect width="620" height="500" fill="[^"]+"/>','',s,count=1); return png('illo-'+n,930,750,f'<div style="width:930px">{s}</div>')
from make_graphics import IL
def tall(n): # the drawing on a tall panel in its own background color
    al='flex-end' if n=='training-session' else 'center'; page('.t/tall-'+n,658,725,f'<div style="position:absolute;inset:0;background:{C.get(IL[n][0],IL[n][0])};display:flex;align-items:{al}"><div style="width:658px">{illo(n)}</div></div>',png=BL/f'tall-{n}.png',scale=2); return BL/f'tall-{n}.png'
IT={n:tall(n) for n in IM}
IR={n:illoring(n) for n in IM}
json.dump(JOBS,open(HERE/'.build/jt.json','w'))
run(); import shutil; shutil.rmtree(OUT/'.t',ignore_errors=True)
# ---------- deck
def deckbase(w,h):
    P=Presentation(); P.slide_width,P.slide_height=E_(w),E_(h)
    m=P.slide_master; th=[r.target_part for r in m.part.rels.values() if r.reltype.endswith('/theme')][0]; x=th.blob.decode()
    sch='<a:clrScheme name="AshCapps">'+''.join(f'<a:{t}><a:srgbClr val="{hx(c)}"/></a:{t}>' for t,c in(('dk1','ink'),('lt1','#FFFFFF'),('dk2','navy'),('lt2','sand'),('accent1','terracotta-dark'),('accent2','#2F78A8'),('accent3','#C99A2E'),('accent4','#2A9169'),('accent5','#8A5FA0'),('accent6','terracotta'),('hlink','terracotta-dark'),('folHlink','slate')))+'</a:clrScheme>'
    x=re.sub(r'<a:clrScheme.*?</a:clrScheme>',sch,x,flags=re.S); x=re.sub(r'(<a:majorFont>\s*<a:latin typeface=")[^"]*',r'\1Fraunces',x); x=re.sub(r'(<a:minorFont>\s*<a:latin typeface=")[^"]*',r'\1Inter Tight',x); x=x.replace('name="Office Theme"','name="AshCapps Media"')
    th._blob=x.encode(); return P
def ph(i,typ,idx,x,y,w,h,sz,col,font='+mn-lt',prompt='',b=0,anchor='t',bul=0,ls=100,algn='l',sp=0):
    bu=(f'<a:buClr><a:srgbClr val="{hx("terracotta-dark")}"/></a:buClr><a:buFont typeface="Arial"/><a:buChar char="&#8226;"/>' if bul else '<a:buNone/>'); ind=f'marL="{E_(.3)}" indent="-{E_(.3)}"' if bul else 'marL="0" indent="0"'
    lv=''.join(f'<a:lvl{n}pPr {ind if n==1 else f"""marL="{E_(.3*n)}" indent="-{E_(.3)}" """} algn="{algn}"><a:lnSpc><a:spcPct val="{ls*1000}"/></a:lnSpc><a:spcBef><a:spcPts val="{sp*100}"/></a:spcBef>{bu if n==1 or bul else bu}<a:defRPr sz="{int((sz-(n-1)*2)*100)}" b="{b}"><a:solidFill><a:srgbClr val="{hx(col)}"/></a:solidFill><a:latin typeface="{font}"/></a:defRPr></a:lvl{n}pPr>' for n in(1,2,3))
    t=(f'type="{typ}"' if typ else '')+(f' idx="{idx}"' if idx else '')
    return f'<p:sp {NS}><p:nvSpPr><p:cNvPr id="{i}" name="{prompt or typ}"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr><p:ph {t}/></p:nvPr></p:nvSpPr><p:spPr><a:xfrm><a:off x="{E_(x)}" y="{E_(y)}"/><a:ext cx="{E_(w)}" cy="{E_(h)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr><p:txBody><a:bodyPr lIns="0" tIns="0" rIns="0" bIns="0" anchor="{anchor}"><a:normAutofit/></a:bodyPr><a:lstStyle>{lv}</a:lstStyle><a:p><a:r><a:rPr lang="en-US"/><a:t>{prompt}</a:t></a:r></a:p></p:txBody></p:sp>'
def rect(i,x,y,w,h,col): return f'<p:sp {NS}><p:nvSpPr><p:cNvPr id="{i}" name="Block {i}"/><p:cNvSpPr/><p:nvPr userDrawn="1"/></p:nvSpPr><p:spPr><a:xfrm><a:off x="{E_(x)}" y="{E_(y)}"/><a:ext cx="{E_(w)}" cy="{E_(h)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:solidFill><a:srgbClr val="{hx(col)}"/></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr></p:sp>'
def pic(lay,i,f,x,y,w,h):
    _,rid=lay.part.get_or_add_image_part(str(f)); return f'<p:pic {NS}><p:nvPicPr><p:cNvPr id="{i}" name="Picture {i}" descr="AshCapps Media"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr userDrawn="1"/></p:nvPicPr><p:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr><a:xfrm><a:off x="{E_(x)}" y="{E_(y)}"/><a:ext cx="{E_(w)}" cy="{E_(h)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>'
def setlay(lay,name,bg,parts):
    c=lay._element.cSld; c.set('name',name); lay._element.set('type',{'Cover':'title','Section':'secHead','Title and text':'obj','Two columns':'twoTxTwoObj','Text and picture':'picTx'}.get(name,'titleOnly' if name!='Blank with logo' else 'blank'))
    for b in c.findall('{*}bg'): c.remove(b)
    c.insert(0,parse_xml(f'<p:bg {NS}><p:bgPr><a:solidFill><a:srgbClr val="{hx(bg)}"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>'))
    t=c.spTree
    for s in list(t)[2:]: t.remove(s)
    for p in parts: t.append(parse_xml(p))
D_='+mj-lt'; M=.75; W_,H_=13.333,7.5
def deck():
    P=deckbase(W_,H_); m=P.slide_master
    for s in list(m._element.cSld.spTree)[2:]:
        if s.find('.//{*}ph') is not None and s.find('.//{*}ph').get('type') in('dt','ftr','sldNum'): m._element.cSld.spTree.remove(s)
    # master title and body styles
    for s in m.placeholders:
        if s.placeholder_format.type==1 or 'title' in str(s.placeholder_format.type).lower(): s.left,s.top,s.width,s.height=E_(M),E_(.7),E_(W_-2*M),E_(1.15)
        else: s.left,s.top,s.width,s.height=E_(M),E_(2.15),E_(10.4),E_(4.2)
    ts=m._element.find('.//{*}titleStyle/{*}lvl1pPr'); ts.set('algn','l'); ts.find('{*}defRPr').set('sz','3600')
    LY=list(P.slide_layouts)
    band=lambda c='terracotta':rect(90,0,H_-.25,W_,.25,c)
    small=lambda l,k='color':pic(l,91,LG[k],W_-M-1.5,H_-.25-.62,1.5,1.5*101/382)
    num=lambda col='slate':f'<p:sp {NS}><p:nvSpPr><p:cNvPr id="95" name="Slide number"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr><p:ph type="sldNum" sz="quarter" idx="12"/></p:nvPr></p:nvSpPr><p:spPr><a:xfrm><a:off x="{E_(M)}" y="{E_(H_-.25-.55)}"/><a:ext cx="{E_(.8)}" cy="{E_(.3)}"/></a:xfrm></p:spPr><p:txBody><a:bodyPr lIns="0" tIns="0" rIns="0" bIns="0" anchor="ctr"/><a:lstStyle><a:lvl1pPr algn="l"><a:defRPr sz="1100"><a:solidFill><a:srgbClr val="{hx(col)}"/></a:solidFill><a:latin typeface="+mn-lt"/></a:defRPr></a:lvl1pPr></a:lstStyle><a:p><a:fld id="{{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}}" type="slidenum"><a:rPr lang="en-US"/><a:t>1</a:t></a:fld></a:p></p:txBody></p:sp>'
    title=lambda col='navy',w=W_-2*M,y=.7,h=1.15,sz=36:ph(2,'title',0,M,y,w,h,sz,col,D_,'Slide title',ls=95)
    specs=[
     ('Cover','navy',lambda l:[pic(l,80,R['cover'],W_-4.896,0,4.896,7.25),band(),pic(l,91,LG['reversed'],M,.7,2.9,2.9*101/382),ph(2,'ctrTitle',0,M,2.1,7.6,3.0,46,'sand',D_,'Presentation title',anchor='t',ls=95),ph(3,'subTitle',1,M,5.35,7.2,1.1,20,'sand',prompt='Who it is for, and the date',ls=110)]),
     ('Section','terracotta-dark',lambda l:[pic(l,80,R['tcs'],W_-4.479,0,4.479,7.25),band('navy'),pic(l,91,LG['white'],M,.7,2.2,2.2*101/382),ph(2,'title',0,M,2.6,7.4,2.2,50,'#FFFFFF',D_,'Section title',ls=95),ph(3,'body',1,M,5.0,7,1.2,20,'#FFFFFF',prompt='One line on what this part covers',ls=110)]),
     ('Title and text','#FFFFFF',lambda l:[band(),small(l),num(),title(),ph(3,'body',1,M,2.15,10.4,4.2,20,'ink',prompt='Text',bul=1,ls=108,sp=9)]),
     ('Two columns','#FFFFFF',lambda l:[band(),small(l),num(),title(),ph(3,'body',1,M,2.1,5.6,.5,20,'navy',D_,'First heading'),ph(4,'body',13,M,2.75,5.5,3.6,18,'ink',prompt='Text',bul=1,ls=108,sp=8),ph(5,'body',14,7.05,2.1,5.6,.5,20,'navy',D_,'Second heading'),ph(6,'body',15,7.05,2.75,5.5,3.6,18,'ink',prompt='Text',bul=1,ls=108,sp=8)]),
     ('Text and picture','sand',lambda l:[band(),num(),pic(l,91,LG['color'],M+.9,H_-.25-.62,1.5,1.5*101/382),ph(2,'title',0,M,.7,5.5,1.9,36,'navy',D_,'Slide title',ls=95),ph(3,'body',1,M,2.6,5.4,3.7,20,'ink',prompt='Text',ls=112,sp=8),ph(4,'pic',13,6.75,0,W_-6.75,7.25,16,'slate',prompt='Picture')]),
     ('Big number','navy',lambda l:[pic(l,80,R['soft'],W_-5.833,0,5.833,7.25),band(),small(l,'reversed'),num('mist'),ph(2,'title',0,M,1.5,11.5,2.4,138,'terracotta',D_,'$0',anchor='b',ls=90),ph(3,'body',1,M,4.2,7.6,1.8,26,'sand',prompt='What the number is, in one sentence',ls=110)]),
     ('Quote','mist',lambda l:[pic(l,80,R['mst'],W_-4.479,0,4.479,7.25),band(),pic(l,91,LG['color'],M,.7,2.2,2.2*101/382),ph(2,'title',0,M,1.9,7.7,3.3,34,'navy',D_,'Quote, in the person\'s own words',anchor='ctr',ls=105),ph(3,'body',1,M,5.45,7.5,.7,18,'ink',prompt='Who said it, by role')]),
     ('Chart or table','#FFFFFF',lambda l:[band(),small(l),num(),title(),ph(3,'',13,M,2.05,W_-2*M,3.95,16,'#000000',prompt='Chart or table'),ph(4,'body',14,M+.9,H_-.25-.55,8.4,.3,12,'slate',prompt='Source',anchor='ctr')]),
     ('Closing','navy',lambda l:[pic(l,80,R['cover'],W_-4.896,0,4.896,7.25),band(),pic(l,91,LG['reversed'],M,.7,2.9,2.9*101/382),ph(2,'title',0,M,2.6,7.4,1.7,54,'sand',D_,'Next step',ls=95),ph(3,'body',1,M,4.5,7.2,1.9,22,'sand',prompt='How to book',ls=120)]),
     ('Blank with logo','#FFFFFF',lambda l:[band(),small(l),num()])]
    for l,(n,bg,f) in zip(LY,specs): setlay(l,n,bg,f(l))
    for l in LY[len(specs):]: P.slide_layouts.remove(l)
    P._l={n:l for l,(n,_,_) in zip(LY,specs)}; return P
def fill(ph_,t,em='terracotta'):
    """*text* turns italic in terracotta. Lists make one paragraph each."""
    tf=ph_.text_frame; ps=t if isinstance(t,list) else [t]
    for i,s in enumerate(ps):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        for j,b in enumerate(s.split('*')):
            if b: r=p.add_run(); r.text=b
            if b and j%2: r.font.italic=True; r.font.color.rgb=RGBColor.from_string(hx(em)) if em else None or r.font.color.rgb if em else None
def add(P,lay,texts,em='terracotta',note=''):
    s=P.slides.add_slide(P._l[lay])
    for k,v in texts.items():
        for q in s.placeholders:
            if q.placeholder_format.idx==k: 
                if isinstance(v,pathlib.Path): q.insert_picture(str(v))
                else: fill(q,v,em if k==0 else None)
    # slide number
    for q in P._l[lay].placeholders:
        if q.placeholder_format.idx==12: e=copy.deepcopy(q._element); s.shapes._spTree.append(e)
    if note: s.notes_slide.notes_text_frame.text=note
    return s
def style_chart(ch,legend=False):
    ch.font.size=Pt(14); ch.font.name='Inter Tight'; ch.font.color.rgb=RGBColor(0,0,0); ch.has_title=False; ch.has_legend=legend
    if legend: ch.legend.position=XL_LEGEND_POSITION.TOP; ch.legend.include_in_layout=False
    for i,s in enumerate(ch.plots[0].series): s.format.fill.solid(); s.format.fill.fore_color.theme_color=[TH.ACCENT_1,TH.ACCENT_2,TH.ACCENT_3,TH.ACCENT_4,TH.ACCENT_5][i]
def barchart(s,cats,sers,fmt,legend=False):
    d=CategoryChartData(); d.categories=cats
    for n,v in sers: d.add_series(n,v)
    q=[q for q in s.placeholders if q.placeholder_format.idx==13][0]; x,y,w,h=q.left,q.top,q.width,q.height; q._element.getparent().remove(q._element)
    ch=s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED,x,y,w,h,d).chart; style_chart(ch,legend); p=ch.plots[0]; p.gap_width=45; p.has_data_labels=True; p.data_labels.number_format=fmt; p.data_labels.number_format_is_linked=False; p.data_labels.position=XL_LABEL_POSITION.OUTSIDE_END; p.data_labels.font.size=Pt(14); p.data_labels.font.bold=True
    ch.value_axis.visible=False; ch.value_axis.has_major_gridlines=False; ch.category_axis.reverse_order=True; ch.category_axis.format.line.color.rgb=RGBColor(0x44,0x44,0x44); ch.category_axis.has_major_gridlines=False
def table(s,rows,widths,num=()):
    q=[q for q in s.placeholders if q.placeholder_format.idx==13][0]; x,y,w,h=q.left,q.top,q.width,q.height; q._element.getparent().remove(q._element)
    t=s.shapes.add_table(len(rows),len(rows[0]),x,y,w,E_(.55*len(rows))).table; tp=t._tbl.tblPr; tp.set('bandRow','0'); tp.set('firstRow','1')
    for i,v in enumerate(widths): t.columns[i].width=int(w*v)
    for i,r in enumerate(rows):
        t.rows[i].height=E_(.55)
        for j,v in enumerate(r):
            c=t.cell(i,j); c.text=v; c.vertical_anchor=MSO_ANCHOR.MIDDLE; c.margin_left=c.margin_right=E_(.12); c.fill.solid(); c.fill.fore_color.rgb=RGBColor.from_string(hx('navy') if i==0 else 'FFFFFF' if i%2 else hx('paper'))
            p=c.text_frame.paragraphs[0]; p.font.size=Pt(15); p.font.name='Inter Tight'; p.font.bold=i==0; p.font.color.rgb=RGBColor.from_string(hx('sand') if i==0 else '000000'); 
            if j in num: p.alignment=PP_ALIGN.RIGHT
def template():
    P=deck(); TD='terracotta-dark'
    add(P,'Cover',{0:'Presentation title, *second part in italics*',1:['Prepared for [name of organization]','[Month day, year]']},note='Select a few words of the title, turn on italics and set the color to terracotta. One phrase per slide.')
    add(P,'Section',{0:'Section title',1:'One line on what this part covers'})
    add(P,'Title and text',{0:'Say the main point *in the title*',1:['Start with what the reader needs to know','Keep it to five lines or fewer','Use names, dates and dollar amounts','Put the source on the slide when you show a number']},TD)
    add(P,'Two columns',{0:'Two things *side by side*',1:'What is in place now',13:['Short line','Short line','Short line'],14:'What comes next',15:['Short line','Short line','Short line']},TD)
    add(P,'Text and picture',{0:'Text with *a picture*',1:['Two or three short sentences go here. Leave room around them.','Right-click the picture and choose Replace image to use your own.'],13:IT['training-session']},TD)
    add(P,'Big number',{0:'$20,000',1:'What the number is, in one sentence, with the year'},None)
    add(P,'Quote',{0:'“The quote goes here, in the person\'s own words.”',1:'Role and type of organization, no name unless they agreed'},None)
    s=add(P,'Chart or table',{0:'What the chart shows, *as a sentence*',14:'Source: name of the source and year. Sample numbers.'},TD,'In Google Slides, make charts in Google Sheets and choose Insert, Chart, From Sheets, so the numbers stay linked. Use the brand chart colors in this order: B55A3A, 2F78A8, C99A2E, 2A9169, 8A5FA0. White background, black text.')
    barchart(s,['Program staff','Food purchases','Rent and utilities','Fundraising'],[('2025',(412000,287000,96000,54000))],'$#,##0')
    s=add(P,'Chart or table',{0:'A table *with few columns*',14:'Source: name of the source and year. Sample rows.'},TD)
    table(s,[['Funder','Program','Amount','Due'],['Foundation name','Food access','$20,000','Jan 15'],['Foundation name','Youth programs','$10,000','Feb 1'],['Foundation name','General support','$25,000','Mar 31'],['Agency name','Community health','$50,000','Apr 12']],[.36,.32,.16,.16],(2,))
    add(P,'Closing',{0:'Book a *free call*',1:['calendly.com/ashcapps/new-meeting','ashcapps.co']})
    P.core_properties.title='AshCapps Media presentation template'; P.core_properties.author='AshCapps Media'; P.save(TPL/'ashcapps-presentation-template.pptx')
def services():
    P=deck(); TD='terracotta-dark'
    add(P,'Cover',{0:'Nonprofits, government contracts and *communications.*',1:['Services from AshCapps Media','Jupiter, Florida. Clients nationwide.']})
    add(P,'Text and picture',{0:'Who you\'ll *work with*',1:['Ashley Capps, Founder and Principal','Over 25 years inside nonprofits as a fundraiser, interim executive director, database consultant and planner.','Ashley works on every project personally.'],13:BRAND/'photography/ashley-capps-square-900.jpg'},TD)
    s=add(P,'Chart or table',{0:'Six *services*',14:'Full details at ashcapps.co'},TD)
    table(s,[['Service','What you get'],['Start a nonprofit','State filing, IRS application, bylaws and a board packet'],['Get funded','Funder research, grant applications and a tracker'],['Government contracts','SAM.gov, UEI and CAGE code, and SBA certifications'],['Communications and PR','Press releases, reporter pitches, social media and crisis plans'],['Check out a nonprofit','A plain-language report from its public tax filings'],['Training','Workshops and talks for boards, staff and community groups']],[.32,.68])
    add(P,'Section',{0:'Results',1:'Three projects. Client names stay private.'})
    add(P,'Big number',{0:'$2M',1:'a year from a foundation\'s signature benefit, up from $500,000 over five years'},None)
    add(P,'Big number',{0:'$280K+',1:'raised at one sold-out Palm Beach benefit'},None)
    add(P,'Big number',{0:'$20,000',1:'first foundation grant for an all-volunteer food pantry, to buy fresh food'},None)
    add(P,'Text and picture',{0:'Start a *nonprofit*',1:['State filing, a tax ID number and the IRS application, plus bylaws and a board packet.','One set price: half when you sign, half when the IRS receives the application. Government fees are separate. Only the IRS decides on approval.'],13:IT['board-packet']},TD)
    add(P,'Text and picture',{0:'Get *funded*',1:['In about three weeks: a funding review, the first grant application, a ranked list of foundations and online giving set up.','After that, one piece of work a month. Only the funder decides, so no one can promise a yes.'],13:IT['grant-tracker']},TD)
    add(P,'Text and picture',{0:'Government *contracts*',1:['14 steps in four phases, from the first federal ID number to the first contract search.','Each person on your team gets their own role in SAM.gov and enters their own information.'],13:IT['step-by-step']},TD)
    add(P,'Text and picture',{0:'Communications *and PR*',1:['Press releases with the result in the first sentence, short pitches to the right reporters, and a monthly social media plan.','A crisis plan with who speaks, what they say and how fast.'],13:IT['press-release']},TD)
    add(P,'Two columns',{0:'Checking a nonprofit, *and training*',1:'Check out a nonprofit',13:['Up to five years of Form 990 filings compared','Who runs it and what the top people are paid','Every source listed'],14:'Training',15:['Reading a nonprofit\'s tax return','Finding grants and public data','What every board member should know']},TD)
    add(P,'Title and text',{0:'How it *works*',1:['Free call: a short talk about what you need','Written proposal: what will be done and what it will cost, before any work starts','Work begins: updates at every step']},TD)
    add(P,'Quote',{0:'“Your support and guidance have made a huge difference.”',1:'Founder of a new health nonprofit'},None)
    add(P,'Closing',{0:'Book a *free call*',1:['calendly.com/ashcapps/new-meeting','ashcapps.co']})
    P.core_properties.title='AshCapps Media services deck'; P.core_properties.author='AshCapps Media'; P.save(BRAND/'sales/ashcapps-services-deck.pptx')
# ---------- social posts and stories, one design per slide, every word editable
def social(name,h,items):
    k=96; P=deckbase(1080/k,h/k); P._k=k; bl=P.slide_layouts[6]
    for l in list(P.slide_layouts):
        if l is not bl: P.slide_layouts.remove(l)
    for s in list(bl._element.cSld.spTree)[2:]: bl._element.cSld.spTree.remove(s)
    bl._element.cSld.set('name','Blank')
    up=320 if h>1500 else 130   # stories keep the bottom 250 px clear
    for bg,parts in items:
        s=P.slides.add_slide(bl); s.background.fill.solid(); s.background.fill.fore_color.rgb=RGBColor.from_string(hx(bg)); dark=bg in('navy','terracotta-dark')
        for p in parts:
            if p[0]=='img': _,f,x,y,w,hh=p; s.shapes.add_picture(str(f),E_(x/k),E_(y/k),E_(w/k),E_(hh/k))
            elif p[0]=='box': _,c,x,y,w,hh=p; b=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,E_(x/k),E_(y/k),E_(w/k),E_(hh/k)); b.fill.solid(); b.fill.fore_color.rgb=RGBColor.from_string(hx(c)); b.line.fill.background(); b.shadow.inherit=False
            else:
                _,t,x,y,w,hh,px,col,font,bold,em=(list(p)+[None]*3)[:11]; tb=s.shapes.add_textbox(E_(x/k),E_(y/k),E_(w/k),E_(hh/k)); tf=tb.text_frame; tf.word_wrap=True; tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
                for i,ln in enumerate(t.split('\n')):
                    q=tf.paragraphs[0] if i==0 else tf.add_paragraph(); q.line_spacing=1.0 if font=='D' else 1.15
                    for j,b in enumerate(ln.split('*')):
                        if not b: continue
                        r=q.add_run(); r.text=b; f=r.font; f.size=Pt(px*.75); f.name='Fraunces' if font=='D' else 'Inter Tight'; f.bold=bool(bold); f.color.rgb=RGBColor.from_string(hx(em if j%2 and em else col)); f.italic=bool(j%2)
        s.shapes.add_picture(str(LG['white' if bg=='terracotta-dark' else 'reversed' if dark else 'color']),E_(80/k),E_((h-up)/k),E_(260/k),E_(68.7/k))
        tb=s.shapes.add_textbox(E_(700/k),E_((h-up+10)/k),E_(300/k),E_(44/k)); q=tb.text_frame.paragraphs[0]; q.alignment=PP_ALIGN.RIGHT; r=q.add_run(); r.text='ashcapps.co'; r.font.size=Pt(21); r.font.name='Inter Tight'; r.font.color.rgb=RGBColor.from_string(hx('sand' if dark else 'navy'))
        b=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,0,E_((h-16)/k),E_(1080/k),E_(16/k)); b.fill.solid(); b.fill.fore_color.rgb=RGBColor.from_string(hx('navy' if bg=='terracotta-dark' else 'terracotta')); b.line.fill.background(); b.shadow.inherit=False
    P.core_properties.author='AshCapps Media'; P.core_properties.title=name; P.save(TPL/f'{name}.pptx')
TT='terracotta'; TD='terracotta-dark'
POSTS=[('navy',[('img',R['psoft'],280,150,800,1184),('t','Topic',80,84,900,50,30,TT,'S',1),('t','Headline goes here, *last part in italics*',80,170,900,420,96,'sand','D',0,TT),('t','One or two sentences that finish the thought.',80,960,760,200,38,'sand','S')]),
 ('sand',[('t','Topic',80,84,900,50,30,TD,'S',1),('t','Three things to *have ready*',80,170,920,230,84,'navy','D',0,TD)]+[z for i in range(3) for z in(('box','mist',80,430+i*230,920,2),('t','First thing\nA short line that explains it.'.replace('First',['First','Second','Third'][i]),80,462+i*230,900,170,38,'ink','S'))]),
 ('terracotta-dark',[('img',R['ptc'],632,660,448,560),('t','“The quote goes here, in the person\'s own words.”',80,150,900,560,76,'#FFFFFF','D'),('t','Role and type of organization',80,760,430,120,34,'#FFFFFF','S')]),
 ('navy',[('t','Grant awarded',80,84,900,50,30,TT,'S',1),('t','$00,000',80,190,960,260,210,TT,'D'),('t','Who won it and what it pays for.',80,500,860,260,64,'sand','D'),('t','One more detail that makes it real.',80,960,800,200,38,'sand','S')]),
 ('mist',[('t','New guide',80,84,900,50,30,'rust','S',1),('t','Name of *the guide*',80,170,900,230,92,'navy','D',0,TD),('img',IR['board-packet'],170,370,740,597),('t','What it is, the format and the price.',80,1040,900,120,38,'ink','S')]),
 ('terracotta-dark',[('img',R['ptc'],632,640,448,560),('t','Save this one',80,84,900,50,30,'#FFFFFF','S',1),('t','How to do one useful thing',80,170,900,420,104,'#FFFFFF','D')]),
 ('sand',[('t','Step 1 of 5',80,84,900,50,30,TD,'S',1),('t','Start *here*',80,170,900,130,84,'navy','D',0,TD),('t','Two short sentences that explain the step. Name the form or the page to open.',80,320,860,200,38,'ink','S'),('img',IR['read-the-record'],150,520,780,629)]),
 ('navy',[('img',R['pnv'],560,0,520,520),('t','Workshop',80,560,900,50,30,TT,'S',1),('t','Name of *the workshop*',80,630,920,230,92,'sand','D',0,TT),('t','Day, month and date\nStart time to end time\nPlace or video link',80,930,900,220,38,'sand','S')])]
STORIES=[('navy',[('img',R['story'],660,900,420,645),('t','What do you want to know about *grants?*',80,300,900,520,112,'sand','D',0,TT)]),
 ('sand',[('t','New guide',80,300,900,50,34,TD,'S',1),('t','Name of *the guide*',80,370,900,260,108,'navy','D',0,TD),('t','One sentence on what it is and who it is for.',80,640,860,180,42,'ink','S'),('img',IR['read-the-record'],110,860,860,694)]),
 ('terracotta-dark',[('t','Have a nonprofit question?',80,300,900,400,112,'#FFFFFF','D'),('t','Book a free call. The link is in the bio.',80,720,860,150,42,'#FFFFFF','S'),('img',R['ptc'],632,980,448,560)])]
if __name__=='__main__':
    template(); services(); social('ashcapps-social-posts-1080x1350',1350,POSTS); social('ashcapps-stories-1080x1920',1920,STORIES)
    B=HERE/'.build/r'; B.mkdir(exist_ok=True)
    subprocess.run(['soffice','--headless','--convert-to','pdf','--outdir',str(B),*map(str,TPL.glob('*.pptx')),str(BRAND/'sales/ashcapps-services-deck.pptx')],check=True,stdout=subprocess.DEVNULL)
