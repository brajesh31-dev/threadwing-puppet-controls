import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile,stat} from 'node:fs/promises';
import {resolve,relative,extname,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
const {chromium}=createRequire(import.meta.url)('playwright');
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const cat=JSON.parse(await readFile(resolve(root,'catalog-expansion-q.json'),'utf8'));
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
'horner-rack':async(page,a,b)=>{
 assert.deepEqual(await state(a,'trace'),[1,0,1,2]);await anchorAt(a,'[data-result]');
 await move(a,'.mechanism','transform',()=>a.getByLabel('Evaluation x').fill('3'));assert.deepEqual(await state(a,'trace'),[1,1,4,12]);await anchorAt(a,'[data-result]');assert.equal(await state(b,'result'),2);assert.deepEqual(await form(a),{coefficients:[1,-2,1,0],x:3});
},
'window-sum-slate':async(page,a,b)=>{
 assert.equal(await state(a,'result'),7);assert.equal((await state(a,'selection')).length,4);await anchorAt(a,'[data-window]');
 await move(a,'.mechanism','transform',()=>a.getByLabel('Bottom row').fill('3'));assert.equal(await state(a,'result'),13);assert.equal((await state(a,'selection')).length,8);await anchorAt(a,'[data-window]');assert.equal(await state(b,'result'),7);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Right column').fill('3'));assert.equal(await state(a,'result'),29);assert.equal((await state(a,'selection')).length,16);await anchorAt(a,'[data-window]');assert.deepEqual(await form(a),{top:0,bottom:3,left:0,right:3});
},
'partition-tower':async(page,a,b)=>{
 assert.equal(await state(a,'count'),7);await anchorAt(a,'[data-count-mark]');
 await move(a,'.mechanism','transform',()=>a.getByLabel('Integer').fill('12'));assert.equal(await state(a,'count'),47);await anchorAt(a,'[data-count-mark]');assert.equal(await state(b,'count'),7);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Largest part').fill('12'));assert.equal(await state(a,'count'),77);await anchorAt(a,'[data-count-mark]');assert.deepEqual(await form(a),{n:12,cap:12});
},
'line-crossing':async(page,a,b)=>{
 assert.deepEqual(await state(a,'intersection'),{kind:'point',point:[1,1]});await anchorAt(a,'[data-intersection]');
 await move(a,'.mechanism','transform',()=>a.getByLabel('Intercept B').fill('0'));assert.deepEqual(await state(a,'intersection'),{kind:'point',point:[0,0]});await anchorAt(a,'[data-intersection]');assert.deepEqual(await state(b,'intersection'),{kind:'point',point:[1,1]});
 await move(a,'.mechanism','transform',()=>a.getByLabel('Slope B').fill('1'));assert.deepEqual(await state(a,'intersection'),{kind:'coincident',point:null});await geometry(a,[82,80]);assert.equal(await a.locator('[data-intersection]').count(),0);
 await a.getByLabel('Intercept B').fill('2');assert.equal((await state(a,'intersection')).kind,'parallel');assert.deepEqual(await form(a),{m1:1,b1:0,m2:1,b2:2});
},
'gray-code-rail':async(page,a,b)=>{
 assert.equal(await state(a,'gray'),5);await anchorAt(a,'[data-gray-mark]');assert.equal(await a.locator('[data-bit]').count(),16);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Binary number').fill('128'));assert.equal(await state(a,'gray'),192);await anchorAt(a,'[data-gray-mark]');assert.equal(await state(b),6);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Gray number').fill('255'));assert.equal(await state(a),170);await anchorAt(a,'[data-gray-mark]');assert.equal(await form(a),170);
},
'circle-chord':async(page,a,b)=>{
 assert.ok(Math.abs(await state(a,'length')-2*Math.sqrt(55))<1e-9);await anchorAt(a,'[data-midpoint]');
 await move(a,'.mechanism','transform',()=>a.getByLabel('Chord height').fill('8'));assert.equal(await state(a,'length'),0);await anchorAt(a,'[data-midpoint]');assert.ok(Math.abs(await state(b,'length')-2*Math.sqrt(55))<1e-9);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Chord height').fill('10'));assert.equal(await state(a,'length'),null);await geometry(a,[83,80]);assert.equal(await a.locator('[data-midpoint]').count(),0);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Radius').fill('10'));assert.equal(await state(a,'length'),0);await anchorAt(a,'[data-midpoint]');assert.deepEqual(await form(a),{radius:10,height:10});
},
'roman-tablet':async(page,a,b)=>{
 assert.equal(await state(a,'roman'),'CMXLIV');await anchorAt(a,'[data-roman-mark]');
 await move(a,'.mechanism','transform',()=>a.getByLabel('Integer').fill('3999'));assert.equal(await state(a,'roman'),'MMMCMXCIX');await anchorAt(a,'[data-roman-mark]');assert.equal(await state(b,'roman'),'CMXLIV');
 await move(a,'.mechanism','transform',()=>a.getByLabel('Integer').fill('1'));assert.equal(await state(a,'roman'),'I');await anchorAt(a,'[data-roman-mark]');assert.equal(await form(a),1);
},
'sequence-period':async(page,a,b)=>{
 assert.equal(await state(a,'period'),2);assert.equal(await state(a,'block'),'AB');await anchorAt(a,'[data-slot="1"]');
 await move(a,'.mechanism','transform',()=>a.getByLabel('Sequence A–F').fill('ABCABC'));assert.equal(await state(a,'period'),3);await anchorAt(a,'[data-slot="2"]');assert.equal(await state(b,'period'),2);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Sequence A–F').fill('ABCAB'));assert.equal(await state(a,'period'),5);await anchorAt(a,'[data-slot="4"]');assert.equal(await form(a),'ABCAB');
 await move(a,'.mechanism','transform',()=>a.getByLabel('Sequence A–F').fill(''));assert.equal(await state(a,'period'),0);await geometry(a,[82,80]);
}
};
const initial={'horner-rack':{coefficients:[1,-2,1,0],x:2},'window-sum-slate':{top:0,bottom:1,left:0,right:1},'partition-tower':{n:5,cap:5},'line-crossing':{m1:1,b1:0,m2:-1,b2:2},'gray-code-rail':6,'circle-chord':{radius:8,height:3},'roman-tablet':944,'sequence-period':'ABABAB'};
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
   const button=a.locator('.fields button:not(:disabled)').first();if(await button.count())await press(page,button);else if(c.slug==='sequence-period')await a.getByLabel('Sequence A–F').fill('ABC');else{const input=a.locator('.fields input').first();await input.focus();await page.keyboard.press('ArrowUp')}assert.equal((await eventList(a)).length,ev.length+1);assert.deepEqual(await a.evaluate(e=>e._nativeEvents),{input:ev.length+1,change:ev.length+1});
   if(reducedMotion==='reduce'){assert.ok(await a.locator('.mechanism').evaluate(e=>getComputedStyle(e).transitionDuration.split(',').every(s=>parseFloat(s)<=.001)))}
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'post-state overflow '+c.slug);count++;
  }
  assert.deepEqual(errors,[]);assert.deepEqual(external,[]);await context.close();
 }
 console.log('PASS '+count+' actual native scenarios across three viewport widths, normal/reduced motion, actual paint/hit geometry and state; zero external requests/page errors.');
}finally{await browser?.close();server.close()}
