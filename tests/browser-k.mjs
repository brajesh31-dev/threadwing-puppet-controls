import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile,stat} from 'node:fs/promises';
import {resolve,relative,extname,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
const {chromium}=createRequire(import.meta.url)('playwright');
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const cat=JSON.parse(await readFile(resolve(root,'catalog-expansion-k.json'),'utf8'));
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
const scenarios={
'bracket-nest':async(page,a,b)=>{
 assert.equal(await a.evaluate(e=>e.checkValidity()),true);await a.getByLabel('Bracket symbols').fill('([)');assert.deepEqual(await state(a,'proof'),{valid:false,index:2,expected:']',maxDepth:2,completion:null});assert.equal(await a.evaluate(e=>e.checkValidity()),false);await geometry(a,[25.4,43]);
 await a.getByLabel('Bracket symbols').fill('([');await move(a,'.mechanism','transform',()=>press(page,a.getByRole('button',{name:'Complete open brackets'})));assert.equal(await form(a),'([])');assert.equal(await a.evaluate(e=>e.checkValidity()),true);assert.equal(await state(b),'([{}])');await geometry(a,[37.8,43]);
 await a.getByLabel('Bracket symbols').fill('()'.repeat(7));await geometry(a,[25.4,72]);
},
'triangle-brace':async(page,a,b)=>{
 assert.equal(await a.evaluate(e=>e.checkValidity()),true);
 // Let the departing jaw reach the actual invalid dock before restoring the exact starting
 // triangle. Otherwise an immediate reversal can cancel a still-unpainted transition and
 // make the computed transform equal to the original apex even when the control is correct.
 await move(a,'.mechanism','transform',()=>a.getByLabel('Side C').fill('1'));
 assert.equal(await state(a,'valid'),false);assert.equal(await a.evaluate(e=>e.checkValidity()),false);assert.equal(await a.locator('polygon').count(),0);
 await geometry(a,[83,79]);
 const dock=await a.locator('.mechanism').evaluate(e=>{const p=new DOMPoint(0,0).matrixTransform(e.getScreenCTM()).matrixTransform(e.ownerSVGElement.getScreenCTM().inverse());return[p.x,p.y]});
 await move(a,'.mechanism','transform',()=>a.getByLabel('Side C').fill('6'));assert.equal(await a.evaluate(e=>e.checkValidity()),true);assert.deepEqual(await form(a),{a:8,b:7,c:6});
 const apexRegistration=async()=>{
  await geometry(a);
  const d=await a.evaluate(e=>{const s=e.shadowRoot,part=s.querySelector('#mechanism'),apex=s.querySelector('[data-vertex="2"]'),svg=s.querySelector('#plot');
   const origin=new DOMPoint(0,0).matrixTransform(part.getScreenCTM()),p=new DOMPoint(apex.cx.baseVal.value,apex.cy.baseVal.value).matrixTransform(svg.getScreenCTM());
   const local=origin.matrixTransform(svg.getScreenCTM().inverse());return{error:Math.hypot(origin.x-p.x,origin.y-p.y),anchor:[local.x,local.y]}});
  assert.ok(d.error<.7,'Caliper tip must meet the actual constructed apex: '+JSON.stringify(d));return d.anchor;
 };
 const restored=await apexRegistration();assert.ok(Math.hypot(restored[0]-dock[0],restored[1]-dock[1])>10,'Jaw must actually move from invalid dock to reconstructed apex in frame coordinates');
 await a.getByLabel('Side A').focus();await page.keyboard.press('ArrowUp');assert.equal((await state(a)).a,9);assert.equal((await state(b)).a,8);
 const p=await a.locator('polygon').evaluate(e=>[...Array(e.points.numberOfItems)].map((_,i)=>{const q=e.points.getItem(i);return[q.x,q.y]})),dist=(x,y)=>Math.hypot(x[0]-y[0],x[1]-y[1]),scale=dist(p[0],p[1])/6;assert.ok(Math.abs(dist(p[0],p[2])/scale-7)<.002&&Math.abs(dist(p[1],p[2])/scale-9)<.002);await apexRegistration();
},
'stencil-fill':async(page,a,b)=>{
 await move(a,'.mechanism','transform',()=>a.getByLabel('Paint seed').selectOption('5'));assert.deepEqual(await state(a,'region'),[]);await geometry(a,[42.75,42]);
 await press(page,a.getByRole('button',{name:'Barrier row 2 column 2'}));assert.equal((await state(a,'region')).length,15);assert.deepEqual(await form(a),{mask:1024,seed:5});assert.equal(await a.locator('.region').count(),15);assert.equal((await state(b)).mask,1056);await geometry(a);
},
'pairing-shuttle':async(page,a,b)=>{
 assert.equal((await state(a,'matching')).length,3);await move(a,'.mechanism','transform',()=>press(page,a.getByRole('button',{name:'A–X'})));assert.equal((await state(a,'matching')).length,2);await geometry(a,[61,85]);
 await press(page,a.getByRole('button',{name:'A–Y'}));await press(page,a.getByRole('button',{name:'B–X'}));assert.deepEqual(await state(a,'matching'),[[0,1],[1,0],[2,2]]);assert.equal(await a.locator('.chosen').count(),3);assert.equal(await form(a),282);assert.equal(await state(b),273);
 const lines=await a.locator('.chosen').evaluateAll(es=>es.map(n=>{const s=n.ownerSVGElement,p=Number(n.dataset.pair),a=s.querySelector('[data-anchor="0:'+Math.floor(p/3)+'"]'),b=s.querySelector('[data-anchor="1:'+(p%3)+'"]');return Math.hypot(n.x1.baseVal.value-a.cx.baseVal.value,n.y1.baseVal.value-a.cy.baseVal.value,n.x2.baseVal.value-b.cx.baseVal.value,n.y2.baseVal.value-b.cy.baseVal.value)}));assert.ok(lines.every(x=>x<.02));await geometry(a,[83,85]);
},
'prefix-ledger':async(page,a,b)=>{
 assert.equal(await state(a,'sum'),3);await a.getByLabel('Range start').fill('4');assert.equal(await state(a,'sum'),1);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Range end').fill('5'));assert.equal(await state(a,'sum'),0);await geometry(a,[77.5,77]);await a.getByLabel('Entry 5').fill('9');assert.equal(await state(a,'sum'),10);assert.deepEqual(await form(a),{values:[3,-2,4,1,9],start:3,end:4});assert.equal(await state(b,'sum'),3);assert.equal(await a.locator('.included').count(),2);
},
'remainder-wheel':async(page,a,b)=>{
 assert.deepEqual(await state(a,'solutions'),[2,5]);await geometry(a,[50,50]);
 const phase=await a.locator('.mechanism').evaluate(async e=>{let angle=0;for(let i=0;i<100;i++){const m=e.getScreenCTM(),p=new DOMPoint(0,0).matrixTransform(m),q=new DOMPoint(10,0).matrixTransform(m);angle=Math.atan2(q.y-p.y,q.x-p.x)*180/Math.PI;if(Math.abs(angle-30)<.6)break;await new Promise(requestAnimationFrame)}return angle});assert.ok(Math.abs(phase-30)<.6,'pointer actual first-residue direction '+phase);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Remainder B').fill('1'));assert.deepEqual(await state(a,'solutions'),[]);assert.equal(await a.locator('.sol').count(),0);await a.getByLabel('Remainder B').fill('0');assert.deepEqual(await state(a,'solutions'),[0,3]);assert.deepEqual(await form(a),{a:4,b:0,m:6});assert.deepEqual(await state(b,'solutions'),[2,5]);await geometry(a,[50,50]);
},
'search-caliper':async(page,a,b)=>{
 await move(a,'.mechanism','transform',()=>a.getByLabel('Lookup value').fill('5'));assert.deepEqual(await state(a,'search'),{index:1,found:true,trace:[4,2,1,0]});await geometry(a,[21.25,70]);
 await a.getByRole('button',{name:'Next target'}).focus();await page.keyboard.press('Enter');assert.equal((await state(a,'search')).index,3);await a.getByLabel('Lookup value').fill('30');assert.equal((await state(a,'search')).index,8);assert.equal(await form(a),30);assert.equal(await state(b),12);await geometry(a,[87.75,70]);
},
'kernel-press':async(page,a,b)=>{
 assert.equal(await state(a,'result'),1);await move(a,'.mechanism','transform',()=>a.getByLabel('Weight stencil').selectOption('sharpen'));assert.equal(await state(a,'result'),17);assert.equal(await a.locator('.nonzero').count(),5);await geometry(a,[50,82-17/27*6]);
 await a.getByLabel('Cell 2,2').fill('-3');assert.equal(await state(a,'result'),-13);assert.equal((await form(a)).cells[4],-3);assert.equal(await state(b,'result'),1);await geometry(a,[50,82+13/27*6]);
}
};
const initial={'bracket-nest':'([{}])','triangle-brace':{a:8,b:7,c:6},'stencil-fill':{mask:1056,seed:0},'pairing-shuttle':273,'prefix-ledger':{values:[3,-2,4,1,-1],start:1,end:3},'remainder-wheel':{a:4,b:2,m:6},'search-caliper':12,'kernel-press':{cells:[1,0,2,-1,3,1,0,-2,2],kernel:'cross'}};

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
   const button=a.locator('.fields button:not(:disabled)').first();if(await button.count())await press(page,button);else if(c.slug==='kernel-press')await a.getByLabel('Weight stencil').selectOption('identity');else{const input=a.locator('.fields input').first();await input.focus();await page.keyboard.press('ArrowUp')}assert.equal((await eventList(a)).length,ev.length+1);assert.deepEqual(await a.evaluate(e=>e._nativeEvents),{input:ev.length+1,change:ev.length+1});
   if(reducedMotion==='reduce'){assert.ok(await a.locator('.mechanism').evaluate(e=>getComputedStyle(e).transitionDuration.split(',').every(s=>parseFloat(s)<=.001)))}
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'post-state overflow '+c.slug);count++;
  }
  assert.deepEqual(errors,[]);assert.deepEqual(external,[]);await context.close();
 }
 console.log('PASS '+count+' actual native scenarios across three viewport widths, normal/reduced motion, actual paint/hit geometry and state; zero external requests/page errors.');
}finally{await browser?.close();server.close()}
