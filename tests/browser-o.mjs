import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile,stat} from 'node:fs/promises';
import {resolve,relative,extname,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
const {chromium}=createRequire(import.meta.url)('playwright');
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const cat=JSON.parse(await readFile(resolve(root,'catalog-expansion-o.json'),'utf8'));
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
const discAnchor=async(a,disc,x,y)=>{
 const d=await a.evaluate(async(e,{disc,x,y})=>{const s=e.shadowRoot,svg=s.querySelector('#plot'),part=s.querySelector('[data-disc="'+disc+'"]'),v=svg.viewBox.baseVal,expected=new DOMPoint(v.width*x/100,v.height*y/100).matrixTransform(svg.getScreenCTM());let error=Infinity;for(let i=0;i<100;i++){const p=new DOMPoint(0,0).matrixTransform(part.getScreenCTM());error=Math.hypot(p.x-expected.x,p.y-expected.y);if(error<.65)break;await new Promise(requestAnimationFrame)}return{error,peg:part.dataset.peg,level:part.dataset.level,width:part.width.baseVal.value}}, {disc,x,y});
 assert.ok(d.error<.7,'Independently moving physical disc anchor '+disc+': '+JSON.stringify(d));return d;
};
const scenarios={
'hull-frame':async(page,a,b)=>{
 assert.deepEqual(await state(a,'hull'),[[1,1],[8,2],[6,8],[1,7]]);assert.equal(await state(a,'area'),37);await anchorAt(a,'[data-vertex="3"]');
 await move(a,'.mechanism','transform',()=>a.getByLabel('Point 5 Y').fill('10'));assert.equal(await state(a,'area'),44.5);assert.deepEqual(await state(a,'hull'),[[1,1],[8,2],[6,8],[1,10]]);assert.deepEqual((await form(a))[4],[1,10]);assert.equal(await state(b,'area'),37);await anchorAt(a,'[data-vertex="3"]');
 const poly=await a.locator('polygon[data-hull]').evaluate(e=>[...Array(e.points.numberOfItems)].map((_,i)=>{const p=e.points.getItem(i);return[p.x,p.y]})),scale=(poly[1][0]-poly[0][0])/7;assert.ok(scale>0&&Math.abs((poly[0][1]-poly[3][1])/scale-9)<.002);
 await a.evaluate(e=>e.value=Array.from({length:5},()=>[2,2]));assert.deepEqual(await state(a,'hull'),[[2,2]]);assert.equal(await state(a,'area'),0);assert.equal(await a.locator('[data-hull]').count(),0);await anchorAt(a,'[data-vertex="0"]');
},
'packing-choice':async(page,a,b)=>{
 assert.deepEqual(await state(a,'optimum'),{items:['A','E'],weight:9,score:16});await geometry(a,[16+2*68/6,80]);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Capacity').fill('5'));assert.deepEqual(await state(a,'optimum'),{items:['C'],weight:5,score:9});assert.equal(await a.locator('[data-prop="C"].chosen').count(),1);await geometry(a,[16+68/6,80]);assert.equal((await state(b,'optimum')).score,16);
 await move(a,'.mechanism','transform',()=>press(page,a.getByRole('button',{name:'Prop C'})));assert.deepEqual(await state(a,'optimum'),{items:['A','D'],weight:5,score:8});assert.deepEqual(await form(a),{capacity:5,mask:59});await geometry(a,[16+2*68/6,80]);
},
'probability-shuttle':async(page,a,b)=>{
 assert.deepEqual(await state(a,'distribution'),{numerators:[2,8,0],denominator:10});assert.equal(await state(a,'leader'),'B');await geometry(a,[50,82]);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Step count').fill('2'));assert.deepEqual(await state(a,'distribution'),{numerators:[4,32,64],denominator:100});assert.equal(await state(a,'leader'),'C');await geometry(a,[75,82]);assert.deepEqual(await state(b,'distribution'),{numerators:[2,8,0],denominator:10});
 const widths=await a.locator('[data-state]').evaluateAll(es=>es.map(n=>n.width.baseVal.value/n.ownerSVGElement.viewBox.baseVal.width));assert.ok(widths.every((w,i)=>Math.abs(w-[.024,.192,.384][i])<.001));
 await move(a,'.mechanism','transform',async()=>{await a.getByLabel('Step count').focus();await page.keyboard.press('Home')});assert.deepEqual(await form(a),{scenario:'circulate',start:'A',steps:0});assert.deepEqual(await state(a,'distribution'),{numerators:[1,0,0],denominator:1});await geometry(a,[25,82]);
},
'hanoi-stand':async(page,a,b)=>{
 assert.deepEqual(await state(a),[[4,3,2,1],[],[]]);assert.equal(await a.locator('[data-disc]').count(),4);await geometry(a,[24,36]);
 const widths=await a.locator('[data-disc]').evaluateAll(es=>es.map(e=>[Number(e.dataset.disc),e.width.baseVal.value]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]));assert.ok(widths.every((n,i)=>i===0||n>widths[i-1]));await a.evaluate(e=>{e._disk2=e.shadowRoot.querySelector('[data-disc="2"]')});
 await move(a,'.mechanism','transform',()=>press(page,a.getByRole('button',{name:'Move top disc'})));assert.deepEqual(await form(a),[[4,3,2],[1],[]]);await geometry(a,[50,66]);assert.equal(await a.getByRole('button',{name:'Move top disc'}).isDisabled(),true);assert.deepEqual(await state(b),[[4,3,2,1],[],[]]);
 await a.getByLabel('Destination peg').selectOption('2');await press(page,a.getByRole('button',{name:'Move top disc'}));assert.deepEqual(await state(a),[[4,3],[1],[2]]);assert.equal(await a.evaluate(e=>e._disk2===e.shadowRoot.querySelector('[data-disc="2"]')),true);assert.equal((await discAnchor(a,2,76,66)).peg,'2');
 await a.getByLabel('Source peg').selectOption('1');await move(a,'.mechanism','transform',()=>press(page,a.getByRole('button',{name:'Move top disc'})));assert.deepEqual(await form(a),[[4,3],[],[2,1]]);await geometry(a,[76,56]);assert.equal((await discAnchor(a,1,76,56)).level,'1');
},
'nonogram-strip':async(page,a,b)=>{
 assert.deepEqual(await state(a,'runs'),[2,1]);assert.equal(await a.evaluate(e=>e.checkValidity()),true);await geometry(a,[83,80]);
 await move(a,'.mechanism','transform',()=>press(page,a.getByRole('button',{name:'Cell 1',exact:true})));assert.deepEqual(await state(a,'runs'),[3,1]);assert.equal(await state(a,'mismatchIndex'),0);assert.equal(await a.evaluate(e=>e.checkValidity()),false);await geometry(a,[17.35,67]);assert.equal(await a.locator('[data-mismatch]').count(),1);
 await move(a,'.mechanism','transform',async()=>{await a.getByRole('button',{name:'Cell 1',exact:true}).focus();await page.keyboard.press('Enter')});assert.deepEqual(await form(a),{mask:22,clue:'2,1'});assert.equal(await a.evaluate(e=>e.checkValidity()),true);await geometry(a,[83,80]);assert.equal((await state(b)).mask,22);
},
'product-slate':async(page,a,b)=>{
 assert.deepEqual(await state(a,'product'),[5,4,1,2]);assert.equal(await state(a,'leader'),0);await geometry(a,[37,44]);
 await move(a,'.mechanism','transform',()=>a.getByLabel('B 1,1').fill('-3'));assert.deepEqual(await state(a,'product'),[-1,4,1,2]);assert.equal(await state(a,'leader'),1);await geometry(a,[63,44]);assert.equal((await state(b,'product'))[0],5);
 await move(a,'.mechanism','transform',()=>a.getByLabel('B 1,2').fill('-3'));assert.deepEqual(await state(a,'product'),[-1,1,1,2]);assert.equal(await state(a,'leader'),3);await geometry(a,[63,69]);assert.deepEqual(await form(a),{a:[1,2,0,1],b:[-3,-3,1,2]});
 const tip=await a.evaluate(e=>{const r=e.shadowRoot,s=r.querySelector('#plot'),cell=s.querySelector('[data-result="3"]'),part=r.querySelector('#mechanism'),p=new DOMPoint(cell.x.baseVal.value+cell.width.baseVal.value/2,cell.y.baseVal.value+cell.height.baseVal.value).matrixTransform(s.getScreenCTM()),q=new DOMPoint(0,0).matrixTransform(part.getScreenCTM());return Math.hypot(p.x-q.x,p.y-q.y)});assert.ok(tip<.7);
},
'key-rack':async(page,a,b)=>{
 assert.equal(await a.evaluate(e=>e.checkValidity()),true);await geometry(a,[83,80]);await a.evaluate(e=>{e._previews=[];e.addEventListener('threadwing-preview',x=>e._previews.push(x.detail))});
 await move(a,'.mechanism','transform',()=>a.getByLabel('Inspect key').fill('N'));assert.deepEqual(await state(a,'conflicts'),[0,2]);assert.equal(await a.evaluate(e=>e.checkValidity()),false);await geometry(a,[21.5,80]);assert.equal(await a.locator('.fields input[aria-invalid=true]').count(),2);
 await a.getByLabel('Try a local key').selectOption('N');assert.deepEqual(await state(a,'preview'),{key:'N',matches:[0,2]});assert.match(await a.locator('#status').textContent(),/ambiguous/);
 await a.getByLabel('Inspect key').fill('X');assert.equal(await a.evaluate(e=>e.checkValidity()),true);assert.equal(await state(a,'preview'),null);await geometry(a,[83,80]);const events=(await eventList(a)).length;
 await move(a,'.mechanism','transform',async()=>{await a.getByLabel('Try a local key').focus();await page.keyboard.press('x')});assert.deepEqual(await state(a,'preview'),{key:'X',matches:[2]});await geometry(a,[59.5,80]);assert.equal((await eventList(a)).length,events);assert.deepEqual(await form(a),['N','P','X','R']);assert.deepEqual(await state(b),['N','P','I','R']);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Try a local key').selectOption('R'));assert.deepEqual(await state(a,'preview'),{key:'R',matches:[3]});assert.equal((await a.evaluate(e=>e._previews)).length,3);await geometry(a,[78.5,80]);await a.getByLabel('Try a local key').selectOption('');assert.equal(await state(a,'preview'),null);assert.equal((await eventList(a)).length,events);await geometry(a,[83,80]);
},
'byte-rail':async(page,a,b)=>{
 assert.deepEqual(await state(a,'bytes'),[18,52]);assert.equal(await state(a,'hex'),'1234');await geometry(a,[32,79]);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Byte order').selectOption('little'));assert.deepEqual(await state(a,'bytes'),[52,18]);assert.deepEqual(await form(a),{number:4660,order:'little'});await geometry(a,[68,79]);assert.deepEqual(await state(b,'bytes'),[18,52]);
 await a.getByLabel('First byte').fill('255');assert.equal(await state(a,'hex'),'12FF');assert.deepEqual(await form(a),{number:4863,order:'little'});
 await move(a,'.mechanism','transform',()=>a.getByLabel('Byte order').selectOption('big'));assert.deepEqual(await state(a,'bytes'),[18,255]);await geometry(a,[32,79]);await a.getByLabel('Second byte').fill('0');assert.equal(await state(a,'hex'),'1200');assert.deepEqual(await form(a),{number:4608,order:'big'});
}
};
const initial={'hull-frame':[[1,1],[8,2],[6,8],[3,5],[1,7]],'packing-choice':{capacity:9,mask:63},'probability-shuttle':{scenario:'circulate',start:'A',steps:1},'hanoi-stand':[[4,3,2,1],[],[]],'nonogram-strip':{mask:22,clue:'2,1'},'product-slate':{a:[1,2,0,1],b:[3,0,1,2]},'key-rack':['N','P','I','R'],'byte-rail':{number:4660,order:'big'}};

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
   const button=a.locator('.fields button:not(:disabled)').first();if(await button.count())await press(page,button);else if(c.slug==='key-rack')await a.getByLabel('Next key').fill('X');else{const input=a.locator('.fields input').first();await input.focus();await page.keyboard.press('ArrowUp')}assert.equal((await eventList(a)).length,ev.length+1);assert.deepEqual(await a.evaluate(e=>e._nativeEvents),{input:ev.length+1,change:ev.length+1});
   if(reducedMotion==='reduce'){assert.ok(await a.locator('.mechanism').evaluate(e=>getComputedStyle(e).transitionDuration.split(',').every(s=>parseFloat(s)<=.001)))}
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'post-state overflow '+c.slug);count++;
  }
  assert.deepEqual(errors,[]);assert.deepEqual(external,[]);await context.close();
 }
 console.log('PASS '+count+' actual native scenarios across three viewport widths, normal/reduced motion, actual paint/hit geometry and state; zero external requests/page errors.');
}finally{await browser?.close();server.close()}
