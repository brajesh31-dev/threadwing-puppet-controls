import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile,stat} from 'node:fs/promises';
import {resolve,relative,extname,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
const {chromium}=createRequire(import.meta.url)('playwright');
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const cat=JSON.parse(await readFile(resolve(root,'catalog-expansion-m.json'),'utf8'));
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
'route-stage':async(page,a,b)=>{
 assert.deepEqual(await state(a,'outcome'),{cost:6,path:['A','B','C','D','E']});await anchorAt(a,'[data-route-count="5"]');
 await move(a,'.mechanism','transform',()=>a.getByLabel('Cost B–C').fill('0'));assert.deepEqual(await state(a,'outcome'),{cost:6,path:['A','B','D','E']});assert.equal(await a.locator('line.route').count(),3);await anchorAt(a,'[data-route-count="4"]');
 const endpoints=await a.locator('line.route').evaluateAll(es=>{const pairs=[[0,1],[0,2],[1,3],[2,3],[1,2],[2,4],[3,4]];return es.map(n=>{const s=n.ownerSVGElement,[i,j]=pairs[Number(n.dataset.edge)],p=s.querySelector('[data-node="'+i+'"]'),q=s.querySelector('[data-node="'+j+'"]');return Math.hypot(n.x1.baseVal.value-p.cx.baseVal.value,n.y1.baseVal.value-p.cy.baseVal.value,n.x2.baseVal.value-q.cx.baseVal.value,n.y2.baseVal.value-q.cy.baseVal.value)})});assert.ok(endpoints.every(x=>x<.03));
 await a.getByLabel('Destination').selectOption('A');assert.deepEqual(await state(a,'outcome'),{cost:0,path:['A']});assert.deepEqual(await form(a),{weights:[2,4,3,2,0,6,1],from:'A',to:'A'});assert.deepEqual(await state(b,'outcome'),{cost:6,path:['A','B','C','D','E']});await anchorAt(a,'[data-route-count="1"]');
},
'life-stencil':async(page,a,b)=>{
 assert.equal(await state(a,'next'),546);await anchorAt(a,'[data-cell="1"]');
 await move(a,'.mechanism','transform',()=>press(page,a.getByRole('button',{name:'Next generation'})));assert.deepEqual(await form(a),{mask:546,generation:1});assert.equal(await state(a,'next'),112);assert.equal(await a.locator('.alive').count(),3);await anchorAt(a,'[data-cell="4"]');assert.deepEqual(await state(b),{mask:112,generation:0});
 await a.getByRole('button',{name:'Next generation'}).focus();await page.keyboard.press('Enter');assert.deepEqual(await state(a),{mask:112,generation:2});await anchorAt(a,'[data-cell="1"]');await press(page,a.getByRole('button',{name:'Cell row 4 column 4'}));assert.equal((await state(a)).generation,0);
},
'prime-plate':async(page,a,b)=>{
 assert.equal(await state(a,'factor'),3);assert.equal((await state(a,'primes')).length,9);await anchorAt(a,'[data-inspection]');
 await move(a,'.mechanism','transform',()=>a.getByLabel('Inspect number').fill('17'));assert.equal(await state(a,'factor'),17);assert.equal(await a.locator('[data-number="17"].inspected.prime').count(),1);await anchorAt(a,'[data-inspection]');assert.equal((await state(b)).inspect,15);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Sieve limit').fill('10'));assert.deepEqual(await form(a),{limit:10,inspect:10});assert.deepEqual(await state(a,'primes'),[2,3,5,7]);assert.equal(await state(a,'factor'),2);await anchorAt(a,'[data-inspection]');
},
'interleave-rail':async(page,a,b)=>{
 assert.equal((await state(a,'weave')).output,'MCAO');assert.equal(await a.evaluate(e=>e.checkValidity()),true);await geometry(a,[29,87]);
 await move(a,'.mechanism','transform',()=>press(page,a.getByRole('button',{name:'Complete remaining'})));assert.equal((await state(a,'weave')).output,'MCAOPRD');assert.equal((await state(a,'weave')).complete,true);assert.equal(await a.locator('[data-output]').count(),7);await geometry(a,[39.5,87]);assert.equal((await state(b,'weave')).output,'MCAO');
 await a.getByLabel('Pull pattern A/B').fill('AAAA');assert.equal((await state(a,'weave')).error,3);assert.equal(await a.evaluate(e=>e.checkValidity()),false);await geometry(a,[25.5,87]);
 await move(a,'.mechanism','transform',()=>press(page,a.getByRole('button',{name:'Alternate pulls'})));assert.deepEqual(await form(a),{left:'MAP',right:'CORD',pattern:'ABABABB'});assert.equal(await a.evaluate(e=>e.checkValidity()),true);await geometry(a,[39.5,87]);
},
'best-span':async(page,a,b)=>{
 assert.deepEqual(await state(a,'best'),{start:2,end:3,sum:8});await geometry(a,[52,81]);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Score 2').fill('4'));assert.deepEqual(await state(a,'best'),{start:0,end:3,sum:14});assert.equal(await a.locator('.best').count(),4);await geometry(a,[39.5,81]);assert.deepEqual(await form(a),[2,4,5,3,-2,1]);assert.equal((await state(b,'best')).sum,8);
 const span=await a.locator('[data-span]').evaluate(e=>{const s=e.ownerSVGElement,first=s.querySelector('[data-score="0"]'),last=s.querySelector('[data-score="3"]');return[Math.abs(e.x1.baseVal.value-first.x.baseVal.value),Math.abs(e.x2.baseVal.value-last.x.baseVal.value-last.width.baseVal.value)]});assert.ok(span.every(x=>x<.03));
 await a.evaluate(e=>e.value=[-2,-1,-3,-1,-4,-2]);assert.deepEqual(await state(a,'best'),{start:1,end:1,sum:-1});assert.equal(await a.locator('.best').count(),1);await geometry(a,[33.25,81]);
},
'path-count-loom':async(page,a,b)=>{
 assert.equal(await state(a,'total'),20);await anchorAt(a,'[data-path-total]');
 await move(a,'.mechanism','transform',()=>press(page,a.getByRole('button',{name:'Obstacle row 2 column 2'})));assert.equal(await state(a,'total'),8);assert.equal(await form(a),32);assert.equal(await a.locator('[data-cell="5"].blocked').count(),1);await anchorAt(a,'[data-path-total]');assert.equal(await state(b,'total'),20);
 await move(a,'.mechanism','transform',()=>press(page,a.getByRole('button',{name:'Obstacle row 1 column 1'})));assert.equal(await state(a,'total'),0);assert.ok((await state(a,'counts')).every(x=>x===0));await anchorAt(a,'[data-path-total]');
},
'scatter-frame':async(page,a,b)=>{
 assert.deepEqual(await state(a,'centroid'),[5,5]);assert.ok(Math.abs(await state(a,'correlation')-28/Math.sqrt(800))<1e-10);await anchorAt(a,'[data-centroid]');
 await move(a,'.mechanism','transform',()=>a.getByLabel('Point 1 X').fill('0'));assert.deepEqual(await state(a,'centroid'),[4.75,5]);assert.deepEqual((await form(a))[0],[0,2]);await anchorAt(a,'[data-centroid]');assert.deepEqual(await state(b,'centroid'),[5,5]);
 const points=await a.locator('[data-point]').evaluateAll(es=>es.map(e=>[e.cx.baseVal.value,e.cy.baseVal.value]));const scale=(points[3][0]-points[0][0])/9;assert.ok(Math.abs((points[1][0]-points[0][0])/scale-3)<.002&&Math.abs((points[0][1]-points[3][1])/scale-6)<.002);
 await a.evaluate(e=>e.value=[[0,5],[3,5],[7,5],[9,5]]);assert.equal(await state(a,'correlation'),null);await anchorAt(a,'[data-centroid]');
},
'elimination-carousel':async(page,a,b)=>{
 assert.deepEqual(await state(a,'order'),[3,6,4,2,5,1]);assert.equal(await state(a,'nextLabel'),3);await direction(a,30);await geometry(a,[50,50]);
 await move(a,'.mechanism','transform',()=>press(page,a.getByRole('button',{name:'Next turn'})));assert.equal(await state(a,'nextLabel'),6);assert.deepEqual(await state(a,'remaining'),[1,2,4,5,6]);assert.equal(await a.locator('[data-label="3"].removed').count(),1);await direction(a,210);
 await move(a,'.mechanism','transform',()=>press(page,a.getByRole('button',{name:'Next turn'})));assert.equal(await state(a,'nextLabel'),4);assert.deepEqual(await form(a),{size:6,step:3,turn:2});await direction(a,90);
 await a.getByRole('button',{name:'Previous turn'}).focus();await page.keyboard.press('Enter');assert.equal(await state(a,'nextLabel'),6);await direction(a,210);assert.equal((await state(b)).turn,0);
 await a.getByLabel('Count step').fill('1');assert.equal(await state(a,'nextLabel'),1);await direction(a,-90);await geometry(a,[50,50]);
}
};
const initial={'route-stage':{weights:[2,4,3,2,1,6,1],from:'A',to:'E'},'life-stencil':{mask:112,generation:0},'prime-plate':{limit:24,inspect:15},'interleave-rail':{left:'MAP',right:'CORD',pattern:'ABAB'},'best-span':[2,-4,5,3,-2,1],'path-count-loom':0,'scatter-frame':[[1,2],[3,4],[7,6],[9,8]],'elimination-carousel':{size:6,step:3,turn:0}};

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
