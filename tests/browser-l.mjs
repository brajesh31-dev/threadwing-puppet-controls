import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile,stat} from 'node:fs/promises';
import {resolve,relative,extname,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
const {chromium}=createRequire(import.meta.url)('playwright');
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const cat=JSON.parse(await readFile(resolve(root,'catalog-expansion-l.json'),'utf8'));
const integrated=JSON.parse(await readFile(resolve(root,'catalog.json'),'utf8'));
const mime={'.html':'text/html','.js':'text/javascript','.css':'text/css','.webp':'image/webp','.json':'application/json'};
const server=createServer(async(req,res)=>{try{const path=resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://localhost').pathname));if(relative(root,path).startsWith('..'))throw Error('path');const file=(await stat(path)).isDirectory()?resolve(path,'index.html'):path;res.writeHead(200,{'content-type':mime[extname(file)]||'application/octet-stream'});res.end(await readFile(file));}catch{res.writeHead(404);res.end()}});
const port=await new Promise(r=>server.listen(0,'127.0.0.1',()=>r(server.address().port)));const origin='http://127.0.0.1:'+port;
const state=(a,p='value')=>a.evaluate((e,k)=>e[k],p);
const form=a=>a.evaluate(e=>JSON.parse(new FormData(e.closest('form')).get(e.getAttribute('name'))));
const eventList=a=>a.evaluate(e=>e._browserEvents);
const capture=a=>a.evaluate(e=>{e._browserEvents=[];e._nativeEvents={input:0,change:0};for(const t of ['input','change'])e.addEventListener(t,()=>e._nativeEvents[t]++);e.addEventListener('threadwing-change',x=>e._browserEvents.push({bubbles:x.bubbles,composed:x.composed,detail:structuredClone(x.detail)}))});
const press=async(page,l)=>await page.evaluate(()=>navigator.maxTouchPoints>0)?l.tap():l.click();
const hit=async(a,sel)=>{
 await a.locator('.stage').scrollIntoViewIfNeeded();
 const d=await a.evaluate((e,sel)=>{const root=e.shadowRoot,o=root.querySelector(sel),b=root.querySelector('.base'),stage=root.querySelector('.stage'),r=o.getBoundingClientRect(),sr=stage.getBoundingClientRect();const top=root.elementFromPoint(r.x+r.width/2,r.y+r.height/2);return{z:Number(getComputedStyle(o).zIndex),base:Number(getComputedStyle(b).zIndex),w:r.width,h:r.height,hit:o===top||o.contains(top),inside:r.left>=sr.left-.5&&r.right<=sr.right+.5&&r.top>=sr.top-.5&&r.bottom<=sr.bottom+.5}},sel);
 assert.ok(d.z>d.base&&d.w>3&&d.h>3&&d.hit&&d.inside,sel+' actual paint/hit geometry '+JSON.stringify(d));
};
const art=(a)=>a.evaluate(async e=>{const s=e.shadowRoot,base=s.querySelector('.base'),part=new Image();part.src=s.querySelector('#mechanism').getAttribute('href');await Promise.all([base.decode(),part.decode()]);return [base.naturalWidth>0&&base.naturalHeight>0,part.naturalWidth>0&&part.naturalHeight>0]});
const move=async(a,sel,prop,action)=>{const before=await a.locator(sel).evaluate((e,k)=>getComputedStyle(e)[k],prop);await action();await a.locator(sel).evaluate((e,{before,prop})=>new Promise((resolve,reject)=>{let n=0;const tick=()=>{if(getComputedStyle(e)[prop]!==before)return resolve();if(++n>100)return reject(Error('moving artwork did not change '+prop));requestAnimationFrame(tick)};tick()}),{before,prop});};
// Each material SVG shares the true, centered object-fit image coordinate system.
// Compare independently calculated contain-paint bounds against screen transformation,
// and test actual movement of the independently rendered raster anchor and stage hits.
const geometry=async(a,expected)=>{
 await a.locator('.stage').scrollIntoViewIfNeeded();
 const d=await a.evaluate(async(e,expected)=>{
  const r=e.shadowRoot,base=r.querySelector('.base'),svg=r.querySelector('#plot'),part=r.querySelector('#mechanism'),marks=r.querySelector('#marks');
  const box=base.getBoundingClientRect(),w=base.naturalWidth,h=base.naturalHeight,scale=Math.min(box.width/w,box.height/h),ox=box.x+(box.width-w*scale)/2,oy=box.y+(box.height-h*scale)/2;
  const point=(x,y)=>new DOMPoint(x,y).matrixTransform(svg.getScreenCTM()),dist=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y);
  const corners=[[0,0],[w,0],[0,h],[w,h]].map(([x,y])=>dist(point(x,y),{x:ox+x*scale,y:oy+y*scale}));
  const [x,y]=part.dataset.center.split(',').map(Number),anchor={x:ox+x*scale,y:oy+y*scale};
  let p,error;for(let i=0;i<100;i++){p=new DOMPoint(0,0).matrixTransform(part.getScreenCTM());error=dist(p,anchor);if(error<.65)break;await new Promise(requestAnimationFrame)}
  const partRect=part.getBoundingClientRect(),stage=r.querySelector('.stage').getBoundingClientRect(),target=[...marks.children].find(n=>n.tagName==='rect'||n.tagName==='polygon'||n.tagName==='circle'||n.tagName==='line');
  let hit=true;if(target){const b=target.getBoundingClientRect(),top=r.elementFromPoint(b.x+b.width/2,b.y+b.height/2);hit=Boolean(top&&(top===svg||svg.contains(top)))}
  const requested=expected?dist(anchor,point(expected[0]*w/100,expected[1]*h/100)):0;
  return{w,h,view:[svg.viewBox.baseVal.width,svg.viewBox.baseVal.height],fit:getComputedStyle(base).objectFit,errors:corners,error,requested,hit,inside:partRect.left>=stage.left-.75&&partRect.top>=stage.top-.75&&partRect.right<=stage.right+.75&&partRect.bottom<=stage.bottom+.75,anchor:[x,y],size:[partRect.width,partRect.height]};
 },expected??null);
 assert.deepEqual(d.view,[d.w,d.h]);assert.equal(d.fit,'contain');assert.ok(d.errors.every(x=>x<.7)&&d.error<.7&&d.requested<.7&&d.hit&&d.inside&&d.size.every(x=>x>3),'Material registration '+JSON.stringify(d));
};
const anchorAt=async(a,selector)=>{
 await geometry(a);
 const d=await a.evaluate((e,selector)=>{const r=e.shadowRoot,part=r.querySelector('#mechanism'),target=r.querySelector(selector),svg=r.querySelector('#plot'),b=target.getBBox(),center=new DOMPoint(b.x+b.width/2,b.y+b.height/2).matrixTransform(svg.getScreenCTM()),origin=new DOMPoint(0,0).matrixTransform(part.getScreenCTM());return Math.hypot(origin.x-center.x,origin.y-center.y)},selector);
 assert.ok(d<.7,'Physical material anchor must coincide with actual mark '+selector+': '+d);
};
const direction=async(a,angle)=>{
 const actual=await a.locator('.mechanism').evaluate(async(e,want)=>{let value=0;for(let i=0;i<100;i++){const m=e.getScreenCTM(),p=new DOMPoint(0,0).matrixTransform(m),q=new DOMPoint(10,0).matrixTransform(m);value=Math.atan2(q.y-p.y,q.x-p.x)*180/Math.PI;if(Math.abs(((value-want+540)%360)-180)<.7)break;await new Promise(requestAnimationFrame)}return value},angle);
 assert.ok(Math.abs(((actual-angle+540)%360)-180)<.7,'Actual winding arm direction '+actual+' expected '+angle);
};
const scenarios={
'carry-rack':async(page,a,b)=>{
 assert.equal(await state(a,'sum'),434);await geometry(a,[59,76]);
 await move(a,'.mechanism','transform',()=>a.getByLabel('First count').fill('999'));assert.equal(await state(a,'sum'),1255);assert.deepEqual((await state(a,'columns')).map(x=>x.digit),[5,5,2,1]);assert.equal(await a.locator('[data-carry]').count(),3);await geometry(a,[45,76]);assert.deepEqual(await form(a),{a:999,b:256});assert.equal(await state(b,'sum'),434);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Second count').fill('0'));await geometry(a,[83,76]);await a.getByLabel('Second count').focus();await page.keyboard.press('ArrowUp');assert.equal(await state(a,'sum'),1000);await geometry(a,[45,76]);
},
'mirror-stencil':async(page,a,b)=>{
 assert.deepEqual(await state(a,'mismatch'),[[0,3],[5,6]]);await anchorAt(a,'[data-cell="0"]');
 await move(a,'.mechanism','transform',()=>press(page,a.getByRole('button',{name:'Mirror repair'})));assert.deepEqual(await state(a,'mismatch'),[]);assert.deepEqual(await form(a),{mask:105,axis:'vertical'});assert.equal(await a.locator('.mismatch').count(),0);await geometry(a,[49.5,83]);assert.deepEqual(await state(b,'mismatch'),[[0,3],[5,6]]);
 await a.getByLabel('Reflection axis').selectOption('horizontal');assert.equal((await state(a,'mismatch')).length,4);assert.equal(await a.locator('[data-axis="horizontal"]').count(),1);await anchorAt(a,'[data-cell="0"]');
},
'precedence-loom':async(page,a,b)=>{
 assert.deepEqual(await state(a,'ordering'),{order:['A','B','C','D'],unresolved:[],acyclic:true});await geometry(a,[80,85]);
 await move(a,'.mechanism','transform',()=>press(page,a.getByRole('button',{name:'B→A'})));assert.deepEqual(await state(a,'ordering'),{order:['D'],unresolved:['A','B','C'],acyclic:false});assert.equal(await a.locator('.blocked').count(),3);assert.equal(await form(a),27);await geometry(a,[32,85]);assert.equal((await state(b,'ordering')).acyclic,true);
 const end=await a.locator('[data-edge]').evaluateAll(es=>es.map(n=>{const s=n.ownerSVGElement,[i,j]=n.dataset.edge.split(':'),p=s.querySelector('[data-node="'+i+'"]'),q=s.querySelector('[data-node="'+j+'"]'),start=n.getPointAtLength(0),stop=n.getPointAtLength(n.getTotalLength());return{start:Math.hypot(start.x-p.cx.baseVal.value,start.y-p.cy.baseVal.value),end:Math.hypot(stop.x-q.cx.baseVal.value,stop.y-q.cy.baseVal.value)-q.r.baseVal.value}}));assert.ok(end.every(v=>v.start<.05&&Math.abs(v.end)<.08));
 await a.getByRole('button',{name:'B→A'}).focus();await page.keyboard.press('Enter');assert.equal((await state(a,'ordering')).acyclic,true);await geometry(a,[80,85]);
},
'huffman-tree':async(page,a,b)=>{
 assert.deepEqual(await state(a,'codes'),{A:'1',B:'00',C:'010',D:'011'});assert.equal(await state(a,'cost'),15);await geometry(a,[81,90]);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Weight A').fill('0'));assert.deepEqual(await state(a,'codes'),{B:'0',C:'10',D:'11'});assert.equal(await state(a,'cost'),6);assert.deepEqual(await form(a),{freq:[0,2,1,1]});assert.equal(await state(b,'cost'),15);await geometry(a,[65,90]);
 const edges=await a.locator('[data-branch]').evaluateAll(es=>es.map(n=>{const s=n.ownerSVGElement,[key]=n.dataset.branch.split(':'),p=s.querySelector('[data-node-key="'+key+'"]'),nodes=[...s.querySelectorAll('[data-node-key]')];const d=Math.min(...nodes.filter(x=>x!==p).map(x=>Math.hypot(n.x2.baseVal.value-x.cx.baseVal.value,n.y2.baseVal.value-x.cy.baseVal.value)));return[Math.hypot(n.x1.baseVal.value-p.cx.baseVal.value,n.y1.baseVal.value-p.cy.baseVal.value),d]}));assert.ok(edges.every(a=>a.every(x=>x<.03)));
 await a.getByLabel('Weight D').fill('0');assert.equal(await state(a,'cost'),3);await geometry(a,[49,90]);
},
'affine-jig':async(page,a,b)=>{
 assert.equal(await state(a,'signedArea'),1);await anchorAt(a,'[data-vertex="2"]');
 await move(a,'.mechanism','transform',()=>a.getByLabel('Scale X').fill('-1'));assert.equal(await state(a,'signedArea'),-1);assert.deepEqual(await state(a,'vertices'),[[0,0],[-1,0],[0,1],[1,1]]);await anchorAt(a,'[data-vertex="2"]');assert.equal(await state(b,'signedArea'),1);
 const shape=await a.locator('polygon').evaluate(e=>[...Array(e.points.numberOfItems)].map((_,i)=>{const q=e.points.getItem(i);return[q.x,q.y]})),[p,q,r,t]=shape,scale=Math.abs(p[0]-q[0]);assert.ok(scale>0&&Math.abs(p[1]-r[1]-scale)<.03&&Math.abs(r[0]-p[0])<.03&&Math.abs(t[0]-p[0]-scale)<.03);
 await a.getByLabel('Scale Y').fill('0');assert.equal(await state(a,'signedArea'),0);assert.deepEqual(await form(a),{sx:-1,sy:0,shear:1,tx:0,ty:0});await anchorAt(a,'[data-vertex="2"]');
},
'quartile-press':async(page,a,b)=>{
 assert.deepEqual(await state(a,'summary'),{min:2,q1:4,median:8,q3:12,max:17});await geometry(a,[42.6,20]);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Value 2').fill('20'));assert.deepEqual(await state(a,'summary'),{min:2,q1:4,median:11,q3:17,max:20});await geometry(a,[53.7,20]);assert.equal((await form(a))[1],20);assert.equal((await state(b,'summary')).median,8);
 const box=await a.locator('[data-quartiles]').evaluate(e=>({width:e.width.baseVal.value,frame:e.ownerSVGElement.viewBox.baseVal.width}));assert.ok(Math.abs(box.width/box.frame-13*3.7/100)<.001);await a.evaluate(e=>e.value=Array(7).fill(8));assert.equal(await a.locator('line[data-quartiles]').count(),1);assert.equal((await state(a,'summary')).median,8);await geometry(a,[42.6,20]);
},
'latin-folio':async(page,a,b)=>{
 assert.equal(await a.evaluate(e=>e.checkValidity()),true);await geometry(a,[84,84]);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Cell 1,2').selectOption('1'));assert.deepEqual(await state(a,'conflicts'),[0,1,5]);assert.equal(await a.evaluate(e=>e.checkValidity()),false);assert.equal(await a.locator('.conflict').count(),3);assert.equal(await a.locator('.fields select[aria-invalid=true]').count(),3);assert.match(await a.locator('#status').textContent(),/1,1; 1,2; 2,2/);await geometry(a,[84,26]);assert.equal(await b.evaluate(e=>e.checkValidity()),true);
 await a.getByLabel('Cell 1,2').selectOption('2');assert.equal(await a.evaluate(e=>e.checkValidity()),true);await geometry(a,[84,84]);
 for(const [label,v] of [['1,3','3'],['1,4','4'],['2,3','4'],['2,4','3'],['3,1','3'],['3,2','4'],['4,1','4'],['4,2','3']])await a.getByLabel('Cell '+label).selectOption(v);
 assert.equal(await state(a,'complete'),true);assert.deepEqual(await form(a),[1,2,3,4,2,1,4,3,3,4,1,2,4,3,2,1]);assert.equal(await state(b,'complete'),false);
},
'cycle-spool':async(page,a,b)=>{
 assert.deepEqual(await state(a,'slots'),[12,34,56,null]);await direction(a,180);await geometry(a,[50,50]);
 await move(a,'.mechanism','transform',()=>press(page,a.getByRole('button',{name:'Write tag'})));assert.deepEqual(await state(a,'slots'),[12,34,56,78]);assert.equal(await state(a,'nextSlot'),0);await direction(a,-90);
 await a.getByLabel('Tag to write').fill('90');await move(a,'.mechanism','transform',()=>press(page,a.getByRole('button',{name:'Write tag'})));assert.deepEqual(await state(a,'slots'),[90,34,56,78]);assert.deepEqual(await form(a),{items:[34,56,78,90],cursor:1});assert.deepEqual(await state(b,'slots'),[12,34,56,null]);await direction(a,0);assert.equal(await a.locator('[data-slot="1"].next').count(),1);await geometry(a,[50,50]);
}
};
const initial={'carry-rack':{a:178,b:256},'mirror-stencil':{mask:33,axis:'vertical'},'precedence-loom':19,'huffman-tree':{freq:[5,2,1,1]},'affine-jig':{sx:1,sy:1,shear:1,tx:0,ty:0},'quartile-press':[2,5,4,8,11,17,12],'latin-folio':[1,2,0,0,2,1,0,0,0,0,1,2,0,0,2,1],'cycle-spool':{items:[12,34,56],cursor:3}};

let browser,count=0;
try{
 const path=process.env.CHROMIUM_PATH;assert.ok(path,'Use an existing authorized hosted Chrome; no installer');
 browser=await chromium.launch({headless:true,executablePath:path});
 for(const width of [930,390,320])for(const reducedMotion of ['no-preference','reduce']){
  const context=await browser.newContext({viewport:{width,height:844},reducedMotion,hasTouch:width!==930});
  const page=await context.newPage(),errors=[],external=[];page.on('pageerror',e=>errors.push(String(e)));page.on('request',r=>{if(!r.url().startsWith(origin)&&!r.url().startsWith('data:'))external.push(r.url())});
  await page.goto(origin+'/index.html');await page.evaluate(tags=>Promise.all(tags.map(t=>customElements.whenDefined(t))),cat.components.map(x=>x.tag));assert.equal(await page.locator('.entry').count(),integrated.implemented);assert.equal(await page.locator('[data-count=implemented]').textContent(),String(integrated.implemented));assert.equal(await page.locator('[data-count=live]').textContent(),String(integrated.live));assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
  for(const c of cat.components){
   await page.goto(origin+'/controls/'+c.slug+'/demo.html');await page.evaluate(tag=>customElements.whenDefined(tag),c.tag);
   const a=page.locator(c.tag).first(),b=page.locator(c.tag).nth(1);assert.ok((await art(a)).every(Boolean));await capture(a);assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'overflow '+c.slug);
   await geometry(a);await scenarios[c.slug](page,a,b);await geometry(a);const ev=await eventList(a);assert.ok(ev.length>0&&ev.every(x=>x.bubbles&&x.composed&&x.detail.action&&JSON.stringify(x.detail.previous)!==JSON.stringify(x.detail.value)));assert.deepEqual(await a.evaluate(e=>e._nativeEvents),{input:ev.length,change:ev.length});
   await page.getByRole('button',{name:'Reset form'}).click();assert.deepEqual(await state(a),initial[c.slug]);assert.equal((await eventList(a)).length,ev.length);
   await a.evaluate(e=>e.disabled=true);assert.equal(await a.evaluate(e=>new FormData(e.closest('form')).get('choice')),null);assert.ok(await a.locator('.fields input,.fields button,.fields textarea,.fields select').evaluateAll(es=>es.every(e=>e.disabled)));await a.evaluate(e=>e.disabled=false);
   await a.evaluate(e=>{const p=e.parentNode,n=e.nextSibling,f=document.createElement('fieldset');f.disabled=true;p.insertBefore(f,e);f.append(e);e._fieldset=f;e._next=n});assert.equal(await a.evaluate(e=>new FormData(e.closest('form')).get('choice')),null);assert.ok(await a.locator('.fields input,.fields button,.fields select').evaluateAll(es=>es.every(e=>e.disabled)));await a.evaluate(e=>{const f=e._fieldset,p=f.parentNode;p.insertBefore(e,f);f.remove();delete e._fieldset;delete e._next});
   await a.evaluate(e=>{const p=e.parentNode,n=e.nextSibling;e.remove();p.insertBefore(e,n)});assert.deepEqual(await state(a),initial[c.slug]);assert.equal((await eventList(a)).length,ev.length);
   const button=a.locator('.fields button:not(:disabled)').first();if(await button.count())await press(page,button);else{const input=a.locator('.fields input').first();await input.focus();await page.keyboard.press('ArrowUp')}assert.equal((await eventList(a)).length,ev.length+1);assert.deepEqual(await a.evaluate(e=>e._nativeEvents),{input:ev.length+1,change:ev.length+1});
   if(reducedMotion==='reduce'){assert.ok(await a.locator('.mechanism').evaluate(e=>getComputedStyle(e).transitionDuration.split(',').every(s=>parseFloat(s)<=.001)))}
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'post-state overflow '+c.slug);count++;
  }
  assert.deepEqual(errors,[]);assert.deepEqual(external,[]);await context.close();
 }
 console.log('PASS '+count+' actual native scenarios across three viewport widths, normal/reduced motion, actual paint/hit geometry and state; zero external requests/page errors.');
}finally{await browser?.close();server.close()}
