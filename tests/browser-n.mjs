import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile,stat} from 'node:fs/promises';
import {resolve,relative,extname,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
const {chromium}=createRequire(import.meta.url)('playwright');
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const cat=JSON.parse(await readFile(resolve(root,'catalog-expansion-n.json'),'utf8'));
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
'layer-laminate':async(page,a,b)=>{
 assert.deepEqual(await state(a,'rgb'),[167,104,89]);await geometry(a,[29,79]);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Front glaze').selectOption('blue'));assert.deepEqual(await state(a,'rgb'),[131,111,109]);assert.equal(await state(a,'hex'),'#836f6d');assert.deepEqual(await form(a),{amber:60,blue:45,front:'blue'});await geometry(a,[42,79]);assert.deepEqual(await state(b,'rgb'),[167,104,89]);
 const paint=await a.evaluate(e=>{const r=e.shadowRoot,s=r.querySelector('#plot'),v=s.viewBox.baseVal,p=new DOMPoint(v.width*.36,v.height*.45).matrixTransform(s.getScreenCTM()),top=r.elementFromPoint(p.x,p.y);return{top:top?.dataset.glaze,order:[...s.querySelectorAll('[data-glaze]')].map(n=>({name:n.dataset.glaze,fill:getComputedStyle(n).fill,alpha:getComputedStyle(n).fillOpacity})),result:getComputedStyle(s.querySelector('[data-result]')).fill}});assert.deepEqual(paint,{top:'blue',order:[{name:'amber',fill:'rgb(178, 65, 45)',alpha:'0.6'},{name:'blue',fill:'rgb(46, 92, 120)',alpha:'0.45'}],result:'rgb(131, 111, 109)'});
 await a.getByLabel('Amber opacity').focus();await page.keyboard.press('End');assert.deepEqual(await state(a,'rgb'),[119,77,79]);assert.equal(await a.locator('[data-result]').evaluate(e=>getComputedStyle(e).fill),'rgb(119, 77, 79)');
},
'token-segmentation':async(page,a,b)=>{
 assert.deepEqual(await state(a,'segmentation'),['cord','maple']);assert.equal(await a.evaluate(e=>e.checkValidity()),true);await geometry(a,[46,69]);
 await move(a,'.mechanism','transform',()=>press(page,a.getByRole('button',{name:'cord',exact:true})));assert.deepEqual(await state(a,'segmentation'),['co','rd','maple']);assert.equal(await a.locator('[data-token]').count(),3);await geometry(a,[30,69]);
 const error=await a.evaluate(e=>{const r=e.shadowRoot,s=r.querySelector('#plot'),line=s.querySelector('[data-break="0"]'),part=r.querySelector('#mechanism'),p=new DOMPoint(line.x2.baseVal.value,line.y2.baseVal.value).matrixTransform(s.getScreenCTM()),q=new DOMPoint(0,0).matrixTransform(part.getScreenCTM());return Math.hypot(p.x-q.x,p.y-q.y)});assert.ok(error<.7);
 await move(a,'.mechanism','transform',()=>press(page,a.getByRole('button',{name:'co',exact:true})));assert.equal(await state(a,'segmentation'),null);assert.equal(await a.evaluate(e=>e.checkValidity()),false);await geometry(a,[83,80]);await a.getByLabel('Local label').fill('maple');assert.deepEqual(await state(a,'segmentation'),['maple']);assert.equal(await a.evaluate(e=>e.checkValidity()),true);assert.deepEqual(await form(a),{source:'maple',mask:508});assert.deepEqual(await state(b,'segmentation'),['cord','maple']);
},
'group-ledger':async(page,a,b)=>{
 assert.deepEqual(await state(a,'summary'),[{group:'oak',count:2,total:8},{group:'linen',count:1,total:-2},{group:'brass',count:1,total:4}]);await geometry(a,[26,79]);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Record 1 group').selectOption('linen'));assert.equal(await state(a,'leader'),'linen');assert.equal(await a.locator('[data-group="linen"].lead').count(),1);await geometry(a,[50,79]);assert.equal(await state(b,'leader'),'oak');
 await a.getByLabel('Record 2 units').fill('7');assert.deepEqual(await state(a,'summary'),[{group:'oak',count:1,total:5},{group:'linen',count:2,total:10},{group:'brass',count:1,total:4}]);assert.deepEqual((await form(a))[1],{group:'linen',units:7});
},
'track-allocator':async(page,a,b)=>{
 assert.deepEqual(await state(a,'allocation'),[0,1,0,0]);assert.equal(await state(a,'laneCount'),2);await geometry(a,[49,86]);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Cue 3 start').fill('3'));assert.deepEqual(await state(a,'allocation'),[0,1,2,0]);assert.equal(await state(a,'laneCount'),3);await geometry(a,[65,86]);assert.equal(await state(b,'laneCount'),2);
 const bars=await a.locator('[data-cue]').evaluateAll(es=>es.map(e=>({x:e.x.baseVal.value,w:e.width.baseVal.value,lane:Number(e.dataset.lane),frame:e.ownerSVGElement.viewBox.baseVal.width})));assert.ok(Math.abs(bars[2].w/bars[2].frame-5*74/12/100)<.002);for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)if(bars[i].lane===bars[j].lane)assert.ok(bars[i].x+bars[i].w<=bars[j].x+.03||bars[j].x+bars[j].w<=bars[i].x+.03);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Cue 1 end').fill('2'));assert.equal(await state(a,'laneCount'),2);assert.deepEqual(await form(a),[[0,2],[2,6],[3,8],[8,12]]);await geometry(a,[49,86]);
},
'scene-choice':async(page,a,b)=>{
 assert.equal(await state(a,'winner'),'F');assert.deepEqual(await state(a,'rounds'),[{counts:{M:2,F:2,H:1},eliminated:'H',winner:null},{counts:{M:2,F:3,H:0},eliminated:null,winner:'F'}]);await geometry(a,[50,82]);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Scene card 5').selectOption('HMF'));assert.equal(await state(a,'winner'),'M');assert.equal(await a.locator('[data-scene="M"].winner').count(),1);await geometry(a,[26,82]);assert.equal(await state(b,'winner'),'F');assert.equal((await form(a))[4],'HMF');
 await a.getByLabel('Scene card 3').selectOption('MHF');assert.deepEqual(await state(a,'rounds'),[{counts:{M:3,F:1,H:1},eliminated:null,winner:'M'}]);
},
'dot-cell':async(page,a,b)=>{
 assert.equal(await state(a,'letter'),'A');await anchorAt(a,'[data-dot="1"]');
 await move(a,'.mechanism','transform',()=>a.getByLabel('Basic letter').selectOption({label:'W'}));assert.equal(await state(a),58);assert.deepEqual(await state(a,'raised'),[2,4,5,6]);assert.equal(await state(a,'glyph'),'⠺');assert.equal(await a.locator('.raised').count(),4);await anchorAt(a,'[data-dot="6"]');assert.equal(await state(b,'letter'),'A');
 await a.getByRole('button',{name:'Dot 6'}).focus();await page.keyboard.press('Enter');assert.equal(await state(a,'letter'),'J');assert.equal(await form(a),26);await anchorAt(a,'[data-dot="5"]');
 await press(page,a.getByRole('button',{name:'Clear dots'}));assert.equal(await state(a),0);assert.equal(await state(a,'letter'),null);await geometry(a,[83,83]);
},
'determinant-slate':async(page,a,b)=>{
 // Explicit regression: nine determinant labels must not collide with the gallery's public .entry selector.
 assert.equal(await a.locator('.matrix-value').count(),9);assert.equal(await a.locator('.entry').count(),0);assert.deepEqual(await a.locator('.matrix-value').allTextContents(),['1','2','0','0','1','3','2','0','1']);
 assert.deepEqual(await state(a,'cofactors'),[1,6,-2]);assert.equal(await state(a,'determinant'),13);await geometry(a,[73,83]);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Cell 1,2').fill('-2'));assert.deepEqual(await state(a,'terms'),[1,-12,0]);assert.equal(await state(a,'determinant'),-11);await geometry(a,[27,83]);assert.equal(await state(b,'determinant'),13);assert.equal((await form(a))[1],-2);
 await a.getByLabel('Cell 1,2').fill('0');await a.getByLabel('Cell 1,1').fill('0');assert.equal(await state(a,'determinant'),0);assert.deepEqual(await state(a,'terms'),[0,0,0]);await geometry(a,[50,83]);
},
'complex-plane':async(page,a,b)=>{
 assert.deepEqual(await state(a,'product'),[0,5]);assert.equal(await state(a,'argument'),90);await direction(a,-90);await geometry(a,[50,50]);
 await move(a,'.mechanism','transform',()=>a.getByLabel('Second imaginary').fill('-1'));assert.deepEqual(await state(a,'product'),[3,-1]);assert.ok(Math.abs(await state(a,'modulus')-Math.sqrt(10))<1e-10);assert.equal((await form(a)).d,-1);assert.deepEqual(await state(b,'product'),[0,5]);await direction(a,Math.atan2(1,3)*180/Math.PI);
 const line=await a.locator('[data-vector="product"]').evaluate(e=>{const dx=e.x2.baseVal.value-e.x1.baseVal.value,dy=e.y2.baseVal.value-e.y1.baseVal.value;return Math.atan2(dy,dx)*180/Math.PI});assert.ok(Math.abs(line-Math.atan2(1,3)*180/Math.PI)<.05);
 await a.getByLabel('First real').fill('0');await a.getByLabel('First imaginary').fill('0');assert.deepEqual(await state(a,'product'),[0,0]);assert.equal(await state(a,'argument'),null);assert.equal(await a.locator('.mechanism').evaluate(e=>getComputedStyle(e).opacity),'0.25');await geometry(a,[50,50]);
}
};
const initial={'layer-laminate':{amber:60,blue:45,front:'amber'},'token-segmentation':{source:'cordmaple',mask:511},'group-ledger':[{'group':'oak',units:3},{'group':'linen',units:-2},{'group':'oak',units:5},{'group':'brass',units:4}],'track-allocator':[[0,4],[2,6],[4,8],[8,12]],'scene-choice':['MFH','MHF','FMH','FHM','HFM'],'dot-cell':1,'determinant-slate':[1,2,0,0,1,3,2,0,1],'complex-plane':{a:2,b:1,c:1,d:2}};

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
   const button=a.locator('.fields button:not(:disabled)').first();if(await button.count())await press(page,button);else if(c.slug==='scene-choice')await a.getByLabel('Scene card 1').selectOption('MHF');else{const input=a.locator('.fields input').first();await input.focus();await page.keyboard.press('ArrowUp')}assert.equal((await eventList(a)).length,ev.length+1);assert.deepEqual(await a.evaluate(e=>e._nativeEvents),{input:ev.length+1,change:ev.length+1});
   if(reducedMotion==='reduce'){assert.ok(await a.locator('.mechanism').evaluate(e=>getComputedStyle(e).transitionDuration.split(',').every(s=>parseFloat(s)<=.001)))}
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'post-state overflow '+c.slug);count++;
  }
  assert.deepEqual(errors,[]);assert.deepEqual(external,[]);await context.close();
 }
 console.log('PASS '+count+' actual native scenarios across three viewport widths, normal/reduced motion, actual paint/hit geometry and state; zero external requests/page errors.');
}finally{await browser?.close();server.close()}
