// Ask AshCapps post covers (2400x1350) and section art (1280x1280): the ring only, never a cropped or recolored logo.
// Run from the repo root: node brand/source/make_substack.mjs
import {createRequire} from 'module'; import fs from 'fs';
const {chromium}=createRequire(import.meta.url)('playwright');
const C=Object.fromEntries(Object.entries(JSON.parse(fs.readFileSync('brand/source/tokens.json')).color).map(([k,v])=>[k,v.hex]));
const ringSvg=fs.readFileSync('brand/patterns/ring-terracotta.svg','utf8');
const ring=c=>'data:image/svg+xml;base64,'+Buffer.from(ringSvg.replaceAll(C.terracotta,c)).toString('base64');
const sets={'look-it-up-yourself':['slate','navy','terracotta'],'nonprofit-desk':['rust','navy','terracotta'],'you-asked':['terracotta-dark','navy','blush'],'follow-the-records':['navy','navy-light','terracotta'],'welcome':['navy','terracotta','terracotta']};
const b=await chromium.launch(); const jobs=[];
for(const [n,[bg,r,bar]] of Object.entries(sets)) for(const [kind,w,h] of [['cover',2400,1350],['section',1280,1280]]){
  if(n==='welcome'&&kind==='section') continue;
  jobs.push((async()=>{const p=await b.newPage({viewport:{width:w,height:h}});
  await p.setContent(`<body style="margin:0;width:${w}px;height:${h}px;background:${C[bg]};position:relative;overflow:hidden"><img src="${ring(C[r])}" style="position:absolute;height:${h*.86}px;top:${h*.06}px;right:${kind==='cover'?-w*.1:-w*.24}px"><div style="position:absolute;left:0;right:0;bottom:0;height:${Math.round(h*.03)}px;background:${C[bar]}"></div>`);
  await p.locator('img').evaluate(i=>i.decode()); await p.screenshot({path:`brand/social/substack/${kind}-${n}.png`}); await p.close();})());
}
await Promise.all(jobs);
const p=await b.newPage({viewport:{width:1500,height:620}});
if(process.argv[2]){await p.setContent('<body style="margin:8px;display:flex;flex-wrap:wrap;gap:8px;font:12px sans-serif">'+fs.readdirSync('brand/social/substack').map(f=>`<div><img height=230 src="data:image/png;base64,${fs.readFileSync('brand/social/substack/'+f).toString('base64')}"><br>${f}</div>`).join(''));await p.waitForTimeout(400);await p.screenshot({path:process.argv[2],fullPage:true});}
await b.close();
