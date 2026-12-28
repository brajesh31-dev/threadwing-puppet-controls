import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile,stat} from 'node:fs/promises';
import {resolve,relative,extname,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
const {chromium}=createRequire(import.meta.url)('playwright');
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const cat=JSON.parse(await readFile(resolve(root,'catalog-expansion-p.json'),'utf8'));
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
'delimited-folio':async(page,a,b)=>{
 assert.deepEqual((await state(a,'parsed')).fields,['oak','red,blue','pin']);assert.equal(await a.evaluate(e=>e.checkValidity()),true);await anchorAt(a,'[data-boundary="0"]');
 await move(a,'.mechanism','transform',()=>a.getByLabel('Field separator').selectOption(';'));assert.equal((await state(a,'parsed')).fields,null);assert.equal(await a.evaluate(e=>e.checkValidity()),false);await geometry(a,[83,82]);assert.deepEqual((await state(b,'parsed')).fields,['oak','red,blue','pin']);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Local record').fill('oak;"red;blue";pin'));assert.deepEqual((await state(a,'parsed')).fields,['oak','red;blue','pin']);assert.equal(await a.evaluate(e=>e.checkValidity()),true);await anchorAt(a,'[data-boundary="0"]');assert.deepEqual(await form(a),{source:'oak;"red;blue";pin',delimiter:';'});
 await a.getByLabel('Local record').fill('a;"b""c";');assert.deepEqual((await state(a,'parsed')).fields,['a','b"c','']);assert.equal(await a.locator('[data-field]').count(),3);
},
'recency-rack':async(page,a,b)=>{
 assert.deepEqual(await state(a),{capacity:3,keys:['C','B','A']});await geometry(a,[44,46]);
 await move(a,'.mechanism','transform',()=>press(page,a.getByRole('button',{name:'Touch A'})));assert.deepEqual((await state(a)).keys,['A','C','B']);assert.equal(await state(a,'newest'),'A');await geometry(a,[18,46]);
 await move(a,'.mechanism','transform',()=>press(page,a.getByRole('button',{name:'Touch D'})));assert.deepEqual((await state(a)).keys,['D','A','C']);assert.equal(await state(a,'oldest'),'C');await geometry(a,[57,46]);assert.deepEqual((await state(b)).keys,['C','B','A']);
 await a.getByLabel('Capacity').selectOption('2');assert.deepEqual(await form(a),{capacity:2,keys:['D','A']});assert.equal(await a.locator('[data-rack]').count(),2);
},
'nearest-beacon':async(page,a,b)=>{
 assert.equal(await state(a,'nearest'),2);await anchorAt(a,'[data-point="2"]');
 await a.getByLabel('Point 4 X').fill('10');await a.getByLabel('Point 4 Y').fill('6');assert.equal(await state(a,'nearest'),2);await anchorAt(a,'[data-point="2"]');
 await move(a,'.mechanism','transform',()=>a.getByLabel('Metric').selectOption('manhattan'));assert.equal(await state(a,'nearest'),3);assert.equal((await state(a,'distances'))[3],4);await anchorAt(a,'[data-point="3"]');assert.equal(await state(b,'nearest'),2);
 const edge=await a.locator('[data-nearest]').evaluate(n=>{const s=n.ownerSVGElement,p=s.querySelector('[data-target]'),q=s.querySelector('[data-point="3"]');return Math.hypot(n.x1.baseVal.value-p.cx.baseVal.value,n.y1.baseVal.value-p.cy.baseVal.value,n.x2.baseVal.value-q.cx.baseVal.value,n.y2.baseVal.value-q.cy.baseVal.value)});assert.ok(edge<.03);assert.equal((await form(a)).metric,'manhattan');
},
'quadratic-press':async(page,a,b)=>{
 assert.deepEqual(await state(a,'roots'),[-1,1]);assert.equal(await state(a,'discriminant'),4);await anchorAt(a,'[data-root="0"]');
 await move(a,'.mechanism','transform',()=>a.getByLabel('Coefficient C').fill('1'));assert.deepEqual(await state(a,'roots'),[]);assert.equal(await state(a,'discriminant'),-4);await geometry(a,[83,79]);assert.deepEqual(await state(b,'roots'),[-1,1]);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Coefficient C').fill('-1'));assert.deepEqual(await state(a,'roots'),[-1,1]);await anchorAt(a,'[data-root="0"]');assert.deepEqual(await form(a),{a:1,b:0,c:-1});
 await a.getByLabel('Coefficient A').focus();await page.keyboard.press('ArrowUp');const roots=await state(a,'roots');assert.ok(Math.abs(roots[0]+Math.SQRT1_2)<1e-10);assert.equal(await a.locator('polyline[data-curve]').evaluate(e=>e.points.numberOfItems),61);await anchorAt(a,'[data-root="0"]');
},
'traversal-stand':async(page,a,b)=>{
 assert.deepEqual(await state(a,'order'),['A','B','D','E','C','F','G']);await geometry(a,[86,93]);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Traversal').selectOption('postorder'));assert.deepEqual(await state(a,'order'),['D','E','B','F','G','C','A']);await geometry(a,[14,93]);assert.equal((await state(b,'order'))[0],'A');
 await press(page,a.getByRole('button',{name:'A–B'}));assert.deepEqual(await state(a,'order'),['F','G','C','A']);assert.equal(await a.locator('[data-node]').count(),4);assert.equal(await a.locator('[data-branch]').count(),3);await geometry(a,[14,93]);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Traversal').selectOption('level'));assert.deepEqual(await state(a,'order'),['A','C','F','G']);assert.deepEqual(await form(a),{mask:62,mode:'level'});await geometry(a,[86,93]);
},
'flow-loom':async(page,a,b)=>{
 assert.equal((await state(a,'result')).value,5);await anchorAt(a,'[data-total]');
 await move(a,'.mechanism','transform',()=>a.getByLabel('Capacity S→A').fill('0'));const r=await state(a,'result');assert.equal(r.value,2);assert.equal(r.flows[0],0);assert.equal(await a.locator('[data-arrow]').count(),7);await anchorAt(a,'[data-total]');assert.equal((await state(b,'result')).value,5);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Capacity S→B').fill('0'));assert.equal((await state(a,'result')).value,0);assert.deepEqual((await state(a,'result')).cut,['S']);assert.deepEqual(await form(a),[0,0,2,2,3,2,4]);await anchorAt(a,'[data-total]');
},
'half-float-rail':async(page,a,b)=>{
 assert.deepEqual(await state(a,'decoded'),{classification:'normal',negative:false,value:1});assert.equal(await a.locator('[data-bit]').count(),16);await anchorAt(a,'[data-exp-mark]');
 await move(a,'.mechanism','transform',()=>a.getByLabel('Exponent').fill('16'));assert.deepEqual(await state(a,'decoded'),{classification:'normal',negative:false,value:2});await anchorAt(a,'[data-exp-mark]');assert.equal(await state(b),15360);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Exponent').fill('31'));assert.deepEqual(await state(a,'decoded'),{classification:'infinity',negative:false,value:null});await anchorAt(a,'[data-exp-mark]');
 await a.getByLabel('Fraction').fill('1');assert.equal((await state(a,'decoded')).classification,'nan');await move(a,'.mechanism','transform',()=>a.getByLabel('Raw word').fill('32768'));assert.deepEqual(await state(a,'decoded'),{classification:'zero',negative:true,value:0});assert.equal(await state(a,'display'),'−0');assert.equal(await form(a),32768);await anchorAt(a,'[data-exp-mark]');
},
'word-grid':async(page,a,b)=>{
 assert.deepEqual(await state(a,'matches'),[[0,1,2,3]]);await anchorAt(a,'[data-cell="0"]');
 await move(a,'.mechanism','transform',()=>a.getByLabel('Local word').fill('LEAF'));assert.deepEqual(await state(a,'matches'),[[12,13,14,15]]);await anchorAt(a,'[data-cell="12"]');assert.deepEqual(await state(b,'matches'),[[0,1,2,3]]);
 await a.getByLabel('Local word').fill('PIN');assert.deepEqual(await state(a,'matches'),[[8,9,10]]);await anchorAt(a,'[data-cell="8"]');assert.equal(await form(a),'PIN');
 await move(a,'.mechanism','transform',()=>a.getByLabel('Local word').fill('ZZ'));assert.deepEqual(await state(a,'matches'),[]);assert.equal(await a.locator('[data-match]').count(),0);await geometry(a,[83,84]);
}
};
const initial={'delimited-folio':{source:'oak,"red,blue",pin',delimiter:','},'recency-rack':{capacity:3,keys:['C','B','A']},'nearest-beacon':{points:[[1,8],[4,2],[8,3],[9,9]],target:[6,6],metric:'euclidean'},'quadratic-press':{a:1,b:0,c:-1},'traversal-stand':{mask:63,mode:'preorder'},'flow-loom':[3,2,2,2,3,2,4],'half-float-rail':15360,'word-grid':'CORD'};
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
   const button=a.locator('.fields button:not(:disabled)').first();if(await button.count())await press(page,button);else if(c.slug==='delimited-folio')await a.getByLabel('Local record').fill('oak');else{const input=a.locator('.fields input').first();await input.focus();await page.keyboard.press('ArrowUp')}assert.equal((await eventList(a)).length,ev.length+1);assert.deepEqual(await a.evaluate(e=>e._nativeEvents),{input:ev.length+1,change:ev.length+1});
   if(reducedMotion==='reduce'){assert.ok(await a.locator('.mechanism').evaluate(e=>getComputedStyle(e).transitionDuration.split(',').every(s=>parseFloat(s)<=.001)))}
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'post-state overflow '+c.slug);count++;
  }
  assert.deepEqual(errors,[]);assert.deepEqual(external,[]);await context.close();
 }
 console.log('PASS '+count+' actual native scenarios across three viewport widths, normal/reduced motion, actual paint/hit geometry and state; zero external requests/page errors.');
}finally{await browser?.close();server.close()}
