"""Document templates that open in Google Docs: letterhead, proposal, report, press release, meeting notes."""
from shell import *
from docx import Document
from docx.shared import Pt, Inches, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import qn, nsdecls
K=json.load(open(HERE/('contact.json' if (HERE/'contact.json').exists() else 'contact.example.json'))); X=json.load(open(HERE/'contact.example.json'))
BL=HERE/'.build/t'; TPL=BRAND/'templates'; rgb=lambda k:RGBColor.from_string(C[k].lstrip('#').upper())
import docx.document, docx.opc.part
from PIL import Image, ImageOps
for n in('color','reversed'): ImageOps.expand(Image.open(BL/f'logo-{n}.png'),6,(255,255,255,0)).save(BL/f'doclogo-{n}.png')
from docx.document import Document as _Doc
_save=_Doc.save
def save(self,p):   # keep pictures flush with the text margin
    for part in [self.part]+[r.target_part for r in self.part.rels.values() if r.reltype.endswith(('/header','/footer'))]:
        for e in part._element.iter(qn('wp:inline')): e.set('distL','0'); e.set('distR','0')
    _save(self,p)
_Doc.save=save
def font(st,name,size,col,bold=False,it=False,b=0,a=6,ls=1.15,keep=False):
    f=st.font; f.name=name; f.size=Pt(size); f.bold=bold; f.italic=it; f.color.rgb=rgb(col); rp=st.element.get_or_add_rPr(); rf=rp.find(qn('w:rFonts'))
    for t in('w:spacing','w:kern'):
        for e in rp.findall(qn(t)): rp.remove(e)
    for k in list(rf.attrib): del rf.attrib[k]
    for k in('ascii','hAnsi','cs','eastAsia'): rf.set(qn('w:'+k),name)
    p=st.paragraph_format; p.space_before=Pt(b); p.space_after=Pt(a); p.line_spacing=ls; p.keep_with_next=keep
def base(foot,first_logo=True,title=''):
    D=Document(); s=D.sections[0]; s.page_width,s.page_height=Inches(8.5),Inches(11); s.left_margin=s.right_margin=Inches(1); s.top_margin=Inches(1.35); s.bottom_margin=Inches(1); s.header_distance=Inches(.5); s.footer_distance=Inches(.45)
    S=D.styles; font(S['Normal'],'Inter Tight',11,'ink',a=8,ls=1.25); font(S['Title'],'Fraunces',32,'navy',a=6,ls=1.0); font(S['Subtitle'],'Inter Tight',13,'slate',a=18)
    font(S['Heading 1'],'Fraunces',20,'navy',b=20,a=6,ls=1.1,keep=True); font(S['Heading 2'],'Inter Tight',13,'terracotta-dark',True,b=14,a=4,keep=True); font(S['Heading 3'],'Inter Tight',11,'navy',True,b=10,a=3,keep=True)
    for n in('List Bullet','List Number'): font(S[n],'Inter Tight',11,'ink',a=4,ls=1.25)
    font(S['Caption'],'Inter Tight',9,'slate',a=10); font(S['Quote'],'Fraunces',14,'navy',it=True,b=10,a=10,ls=1.3); S['Quote'].paragraph_format.left_indent=Inches(.3)
    for b in S['Title'].element.iter(qn('w:pBdr')): b.getparent().remove(b); break
    if first_logo: s.header.paragraphs[0].add_run().add_picture(str(BL/'doclogo-color.png'),width=Inches(1.75))
    f=s.footer.paragraphs[0]; f.paragraph_format.space_before=Pt(0); r=f.add_run(foot); r.font.size=Pt(8.5); r.font.color.rgb=rgb('slate')
    f._p.get_or_add_pPr().append(parse_xml(f'<w:pBdr {nsdecls("w")}><w:top w:val="single" w:sz="24" w:space="8" w:color="{C["terracotta"][1:]}"/></w:pBdr>'))
    D.core_properties.author='AshCapps Media'; D.core_properties.title=title; return D
def pagenum(D):
    f=D.sections[0].footer.paragraphs[0]; r=f.add_run('     Page '); r.font.size=Pt(8.5); r.font.color.rgb=rgb('slate')
    for t,x in(('begin',None),(None,'PAGE'),('end',None)):
        r=f.add_run(); r.font.size=Pt(8.5); r.font.color.rgb=rgb('slate'); e=OxmlElement('w:fldChar' if t else 'w:instrText'); 
        if t: e.set(qn('w:fldCharType'),t)
        else: e.text=x
        r._r.append(e)
def shade(c,hexv): c._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{hexv[1:]}"/>'))
def pad(c,t,l,b,r): c._tc.get_or_add_tcPr().append(parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{t}" w:type="dxa"/><w:left w:w="{l}" w:type="dxa"/><w:bottom w:w="{b}" w:type="dxa"/><w:right w:w="{r}" w:type="dxa"/></w:tcMar>'))
def rich(p,t,em='terracotta-dark'):
    for j,b in enumerate(t.split('*')):
        if b:
            r=p.add_run(b)
            if j%2: r.italic=True; r.font.color.rgb=rgb(em)
    return p
def cover(D,title,sub,h=3.1):
    import copy
    s=D.sections[0]; s.different_first_page_header_footer=True; s.first_page_header.is_linked_to_previous=False; s.first_page_footer.is_linked_to_previous=False
    ff=s.first_page_footer._element; [ff.remove(e) for e in list(ff)]; [ff.append(copy.deepcopy(e)) for e in s.footer._element]
    t=D.add_table(1,1); t.autofit=False; t.alignment=WD_TABLE_ALIGNMENT.CENTER; c=t.cell(0,0); c.width=Inches(6.5); t.rows[0].height=Inches(h); shade(c,C['navy']); pad(c,420,440,420,440)
    p=c.paragraphs[0]; p.add_run().add_picture(str(BL/'doclogo-reversed.png'),width=Inches(2)); p.paragraph_format.space_after=Pt(34)
    p=c.add_paragraph(style='Title'); rich(p,title,'terracotta'); [setattr(r.font.color,'rgb',rgb('sand')) for i,r in enumerate(p.runs) if not r.italic]
    for s in sub: q=c.add_paragraph(); r=q.add_run(s); r.font.color.rgb=rgb('sand'); q.paragraph_format.space_after=Pt(2)
    D.add_paragraph().paragraph_format.space_after=Pt(4)
def table(D,rows,w,num=()):
    t=D.add_table(len(rows),len(rows[0])); t.autofit=False; t.alignment=WD_TABLE_ALIGNMENT.CENTER
    t._tbl.tblPr.append(parse_xml(f'<w:tblBorders {nsdecls("w")}>'+''.join(f'<w:{k} w:val="single" w:sz="4" w:color="{C["mist"][1:]}"/>' for k in('top','bottom','insideH'))+'</w:tblBorders>'))
    for j,v in enumerate(w): t.columns[j].width=Inches(v)
    for i,r in enumerate(rows):
        for j,v in enumerate(r):
            c=t.cell(i,j); c.width=Inches(w[j]); pad(c,90,120,90,120); p=c.paragraphs[0]; p.paragraph_format.space_after=Pt(0); x=p.add_run(v); x.font.size=Pt(10)
            if i==0: shade(c,C['navy']); x.bold=True; x.font.color.rgb=rgb('sand')
            if j in num: p.alignment=AL.RIGHT
    t.rows[0]._tr.get_or_add_trPr().append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>')); D.add_paragraph().paragraph_format.space_after=Pt(2); return t
def bl(D,xs,st='List Bullet'): [D.add_paragraph(x,style=st) for x in xs]
WEB='AshCapps Media LLC, Jupiter, FL     ashcapps.co'
def letterhead(k,out):
    D=base(f'{k["street"]}, {k["city"]}     {k["phone"]}     {k["email"]}     {k["web"]}',title='Letterhead')
    for x in('[Month day, year]','','[Name]\n[Title]\n[Organization]\n[Address]','Dear [Name],','[Say why you are writing in the first sentence.]','[Give the details: names, dates and dollar amounts.]','[Say what happens next, and by when.]','Sincerely,','',f'{k["name"]}\n{k["title"]}\nAshCapps Media LLC'): D.add_paragraph(x)
    D.save(out)
letterhead(X,TPL/'ashcapps-letterhead-template.docx'); PRIVATE.mkdir(exist_ok=True); letterhead(K,PRIVATE/'ashcapps-letterhead.docx')
# ---------- proposal
D=base(WEB,title='Proposal'); pagenum(D); cover(D,'Proposal for *[name of project]*',['Prepared for [name], [organization]','[Month day, year]'])
D.add_paragraph('What you asked for',style='Heading 1'); D.add_paragraph('[Two or three sentences from the call: what the organization needs, why now, and the date that matters most.]')
D.add_paragraph('What is included',style='Heading 1'); table(D,[['What you get','Details','Ready by'],['[First item]','[What it is and what it covers]','[Date]'],['[Second item]','[What it is and what it covers]','[Date]'],['[Third item]','[What it is and what it covers]','[Date]']],[1.9,3.3,1.3])
D.add_paragraph('What is not included',style='Heading 1'); bl(D,['[Government filing fees, paid straight to the agency]','[Work outside the list above, which gets its own written price]'])
D.add_paragraph('Price',style='Heading 1'); table(D,[['Payment','When','Amount'],['First payment','When you sign','$[amount]'],['Second payment','[When the listed step is done]','$[amount]'],['Total','','$[amount]']],[2.2,2.9,1.4],(2,))
D.add_paragraph('What I need from you',style='Heading 1'); bl(D,['[Document or login]','[One person who can answer questions]','[Replies within 48 hours]'])
D.add_paragraph('What no one can promise',style='Heading 1'); D.add_paragraph('[Keep the line that fits.] Only the IRS decides on tax-exempt status. Only the funder decides on a grant. Only the agency decides on a contract.')
D.add_paragraph('Agreement',style='Heading 1'); D.add_paragraph('[Paste your current terms here before sending.]'); table(D,[['For the client','For AshCapps Media LLC'],['Name:\n\nSignature:\n\nDate:','Name:\n\nSignature:\n\nDate:']],[3.25,3.25]); D.save(TPL/'ashcapps-proposal-template.docx')
# ---------- report
D=base(WEB,title='Report'); pagenum(D); cover(D,'Report title, *last part in italics*',['By Ashley Capps, AshCapps Media','[Month year]'],3.6)
D.add_paragraph('The short version',style='Heading 1'); D.add_paragraph('[Answer the main question in two or three sentences. A reader who stops here should still know what you found.]'); bl(D,['[Finding, with a number and a year]','[Finding, with a number and a year]','[Finding, with a number and a year]'])
D.add_paragraph('What the records show',style='Heading 1'); D.add_paragraph('First topic',style='Heading 2'); D.add_paragraph('[Say what the record says, then name the record. Link to it so the reader can open it.]')
D.add_picture(str(BRAND/'data-viz/bar-chart.png'),width=Inches(6.5)); D.add_paragraph('Source: [name of the record, year, page]. This chart uses sample numbers. Replace it with your own, made in Google Sheets.',style='Caption')
D.add_paragraph('Second topic',style='Heading 2'); D.add_paragraph('[Text]'); D.add_paragraph('[A short quote from a record or a person who agreed to be quoted.]',style='Quote')
table(D,[['Year','Money in','Money out','Savings at year end'],['[Year]','$[amount]','$[amount]','$[amount]'],['[Year]','$[amount]','$[amount]','$[amount]'],['[Year]','$[amount]','$[amount]','$[amount]']],[1.3,1.7,1.7,1.8],(1,2,3))
D.add_paragraph('What the records do not show',style='Heading 1'); D.add_paragraph('[Name the gaps: records that were not public, years that were missing, questions that are still open.]')
D.add_paragraph('Sources',style='Heading 1'); bl(D,['[Agency or organization]. [Name of record]. [Date]. [Link]','[Agency or organization]. [Name of record]. [Date]. [Link]'],'List Number'); D.save(TPL/'ashcapps-report-template.docx')
# ---------- press release
D=base(WEB,title='Press release'); p=D.add_paragraph('For immediate release',style='Heading 2'); D.add_paragraph('Headline with the result in it, *in one sentence*',style='Title').clear(); rich(D.paragraphs[-1],'Headline with the result in it, *in one sentence*'); D.paragraphs[-1].runs[0].font.size=D.paragraphs[-1].runs[1].font.size=Pt(26)
D.add_paragraph('[One line that adds the next most important fact]',style='Subtitle'); D.add_paragraph('[CITY, State], [Month day, year]: [Who did what, when and where, with the number that matters. This is the whole story in one or two sentences.]')
for x in('[Why it matters to people in this city, in plain words.]',): D.add_paragraph(x)
D.add_paragraph('“[A quote that sounds like a person talking, not a slogan],” said [full name], [title].',style='Quote')
for x in('[Details: how it works, who it serves, what it costs, what happens next.]','[Name every sponsor or partner who was promised a mention.]'): D.add_paragraph(x)
D.add_paragraph('About [organization]',style='Heading 2'); D.add_paragraph('[Two sentences: what it does and who it serves. Year it started. Website.]'); D.add_paragraph('Media contact',style='Heading 2'); D.add_paragraph('[Name], [title]\n[Phone]\n[Email]'); q=D.add_paragraph('###'); q.alignment=AL.CENTER; D.save(TPL/'ashcapps-press-release-template.docx')
# ---------- meeting notes
D=base(WEB,title='Meeting notes'); p=D.add_paragraph(style='Title'); rich(p,'Meeting *notes*'); D.add_paragraph('[Client or project]     [Month day, year]',style='Subtitle')
D.add_paragraph('What was decided',style='Heading 1'); bl(D,['[Decision]','[Decision]']); D.add_paragraph('What happens next',style='Heading 1'); table(D,[['Task','Who','Due'],['[Task]','[Name]','[Date]'],['[Task]','[Name]','[Date]'],['[Task]','[Name]','[Date]']],[3.9,1.4,1.2]); D.add_paragraph('Questions still open',style='Heading 1'); bl(D,['[Question]']); D.save(TPL/'ashcapps-meeting-notes-template.docx')
B=HERE/'.build/r'; subprocess.run(['soffice','--headless','--convert-to','pdf','--outdir',str(B),*map(str,TPL.glob('*.docx'))],check=True,stdout=subprocess.DEVNULL)
