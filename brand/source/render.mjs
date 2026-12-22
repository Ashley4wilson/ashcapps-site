// Renders a list of {html|svg, w, h, scale, png, pdf, transparent, jpg} jobs with Chromium. Usage: node render.mjs jobs.json
import {createRequire} from 'module'; import fs from 'fs'; import path from 'path';
const {chromium}=createRequire('/')('playwright');
const jobs=JSON.parse(fs.readFileSync(process.argv[2])); const b=await chromium.launch(); let i=0;
async function work(){const pg={};while(i<jobs.length){const j=jobs[i++];const s=j.scale||1;const p=pg[s]??=await(await b.newContext({deviceScaleFactor:s})).newPage();
 try{await p.setViewportSize({width:Math.ceil(j.w),height:Math.ceil(j.h)});
 if(j.svg){await p.setContent(`<body style="margin:0"><style>svg{display:block;width:${j.w}px;height:${j.h}px}</style>${fs.readFileSync(j.svg,'utf8')}`)}else await p.goto('file://'+path.resolve(j.html));
 await p.evaluate(()=>document.fonts.ready);
 const o=await p.evaluate(()=>[...document.querySelectorAll('[data-fit]')].filter(e=>e.scrollHeight>e.clientHeight+1||e.scrollWidth>e.clientWidth+1).map(e=>e.className+': '+e.textContent.slice(0,40)));if(o.length)console.log('OVERFLOW',j.html,o.join(' | '));
  const hit=await p.evaluate(()=>{const R=[...document.querySelectorAll('svg.ring:not([data-soft]) path')];if(!R.length)return[];const bad=new Set();const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(!n.data.trim()||n.parentElement.closest('style,title,svg'))continue;const pg=n.parentElement.closest('.pg');const r=document.createRange();r.selectNodeContents(n);for(const q of r.getClientRects())for(let i=0;i<=12;i++)for(const y of[.25,.75])for(const pth of R){if(pth.closest('.pg')!==pg||pth.closest('[data-art]'))continue;const pt=new DOMPoint(q.x+q.width*i/12,q.y+q.height*y).matrixTransform(pth.getScreenCTM().inverse());if(pth.isPointInFill(pt)){bad.add(n.data.trim().slice(0,40));break}}}return[...bad]});if(hit.length)console.log('RING OVER TEXT',j.html,hit.join(' | '));
 for(const f of [j.png,j.jpg,j.pdf])if(f)fs.mkdirSync(path.dirname(f),{recursive:true});
 if(j.png)await p.screenshot({path:j.png,omitBackground:!!j.transparent}); if(j.jpg)await p.screenshot({path:j.jpg,type:'jpeg',quality:90});
 if(j.pdf)await p.pdf({path:j.pdf,width:j.w+'px',height:j.h+'px',printBackground:true,pageRanges:j.pages||''});}catch(e){console.log('ERR',j.html||j.svg,e.message)}}}
await Promise.all([1,2,3,4].map(work)); await b.close(); console.log('rendered',jobs.length);
