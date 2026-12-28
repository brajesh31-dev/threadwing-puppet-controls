import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile,stat} from 'node:fs/promises';
import {resolve,relative,extname,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
const {chromium}=createRequire(import.meta.url)('playwright');
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const cat=JSON.parse(await readFile(resolve(root,'catalog-expansion-i.json'),'utf8'));
const integrated=JSON.parse(await readFile(resolve(root,'catalog.json'),'utf8'));
const mime={'.html':'text/html','.js':'text/javascript','.css':'text/css','.webp':'image/webp','.json':'application/json'};
const server=createServer(async(req,res)=>{try{const path=resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://localhost').pathname));if(relative(root,path).startsWith('..'))throw Error('path');const file=(await stat(path)).isDirectory()?resolve(path,'index.html'):path;res.writeHead(200,{'content-type':mime[extname(file)]||'application/octet-stream'});res.end(await readFile(file));}catch{res.writeHead(404);res.end()}});
const port=await new Promise(r=>server.listen(0,'127.0.0.1',()=>r(server.address().port)));const origin='http://127.0.0.1:'+port;
const state=(a,p='value')=>a.evaluate((e,k)=>e[k],p);
const form=a=>a.evaluate(e=>JSON.parse(new FormData(e.closest('form')).get(e.getAttribute('name'))));
const eventList=a=>a.evaluate(e=>e._browserEvents);
const capture=a=>a.evaluate(e=>{e._browserEvents=[];e.addEventListener('threadwing-change',x=>e._browserEvents.push({bubbles:x.bubbles,composed:x.composed,detail:structuredClone(x.detail)}))});
const press=async(page,l)=>await page.evaluate(()=>navigator.maxTouchPoints>0)?l.tap():l.click();
const hit=async(a,sel)=>{
 await a.locator('.stage').scrollIntoViewIfNeeded();
 const d=await a.evaluate((e,sel)=>{const root=e.shadowRoot,o=root.querySelector(sel),b=root.querySelector('.base'),stage=root.querySelector('.stage'),r=o.getBoundingClientRect(),sr=stage.getBoundingClientRect();const top=root.elementFromPoint(r.x+r.width/2,r.y+r.height/2);return{z:Number(getComputedStyle(o).zIndex),base:Number(getComputedStyle(b).zIndex),w:r.width,h:r.height,hit:o===top||o.contains(top),inside:r.left>=sr.left-.5&&r.right<=sr.right+.5&&r.top>=sr.top-.5&&r.bottom<=sr.bottom+.5}},sel);
 assert.ok(d.z>d.base&&d.w>3&&d.h>3&&d.hit&&d.inside,sel+' actual paint/hit geometry '+JSON.stringify(d));
};
const art=(a)=>a.evaluate(e=>{const s=e.shadowRoot;return Promise.all([...s.querySelectorAll('img')].map(async i=>{await i.decode();return i.naturalWidth>0&&i.naturalHeight>0}))});
const scenarios={
'priority-dispenser':async(page,a,b)=>{
 assert.equal((await state(a,'ordered'))[0].label,'Mask');await a.getByLabel('Prop ticket').selectOption('Bell');await a.getByLabel('Priority').fill('3');await press(page,a.getByRole('button',{name:'Enqueue ticket'}));
 assert.deepEqual((await state(a,'ordered')).map(x=>x.label),['Mask','Bell','Cord']);assert.equal((await state(b,'ordered')).length,2);
 await hit(a,'.queue');await press(page,a.getByRole('button',{name:'Dequeue highest'}));assert.equal((await state(a,'ordered'))[0].label,'Bell');assert.match(await a.locator('#released').textContent(),/Mask/);assert.deepEqual((await form(a)).queue.map(x=>x.label),['Cord','Bell']);await hit(a,'.receiver');
},
'run-ribbon':async(page,a,b)=>{
 await a.getByLabel('Source text').fill('🎭🎭aaa ');assert.deepEqual(await state(a,'runs'),[['🎭',2],['a',3],[' ',1]]);assert.equal((await state(b)).source,'AAABBBCCDAA');
 await hit(a,'.runlist');await a.getByLabel('Run list (JSON)').fill('[["雪",2],["A",1]]');await press(page,a.getByRole('button',{name:'Decode run list'}));assert.deepEqual(await form(a),{source:'雪雪A'});
 await a.getByLabel('Run list (JSON)').fill('[["A",1000]]');await press(page,a.getByRole('button',{name:'Decode run list'}));assert.equal(await a.getByLabel('Run list (JSON)').getAttribute('aria-invalid'),'true');assert.equal((await state(a)).source,'雪雪A');
},
'check-punch':async(page,a,b)=>{
 await a.getByLabel('Fictional six digits').fill('123450');assert.equal(await state(a,'expected'),3);assert.equal(await state(a,'valid'),false);assert.equal(await a.evaluate(e=>e.checkValidity()),false);
 await hit(a,'.check');const old=await a.locator('.mechanism').evaluate(e=>e.getBoundingClientRect().top);await press(page,a.getByRole('button',{name:'Append check digit'}));assert.equal(await state(a,'valid'),true);assert.equal(await a.evaluate(e=>e.checkValidity()),true);assert.deepEqual(await form(a),{digits:'123453'});assert.equal((await state(b)).digits,'123457');
 await page.waitForFunction(old=>document.querySelector('tw-check-punch').shadowRoot.querySelector('.mechanism').getBoundingClientRect().top>old+5,old);
},
'lap-spool':async(page,a,b)=>{
 const start=a.getByRole('button',{name:'Start stopwatch'});await press(page,start);
 await page.waitForFunction(()=>document.querySelector('tw-lap-spool').elapsed>80);await press(page,a.getByRole('button',{name:'Record lap'}));assert.equal((await state(a)).laps.length,1);assert.ok((await state(a)).laps[0]>0);assert.deepEqual(await state(b),{elapsedMs:0,laps:[],running:false});
 await page.waitForFunction(()=>document.querySelector('tw-lap-spool').elapsed>180);await a.getByRole('button',{name:'Pause stopwatch'}).focus();await page.keyboard.press('Enter');const saved=await state(a);assert.equal(saved.running,false);assert.deepEqual(await form(a),saved);await page.waitForTimeout(120);assert.equal(await state(a,'elapsed'),saved.elapsedMs);await hit(a,'.clockread');
 const transform=await a.locator('.mechanism').evaluate(e=>getComputedStyle(e).transform);assert.notEqual(transform,'none');assert.ok(saved.laps[0]<=saved.elapsedMs);
},
'segment-tray':async(page,a,b)=>{
 assert.equal(await state(a,'remainder'),40);await a.getByLabel('Lane A').fill('60');assert.deepEqual(await state(a),{parts:[60,30,10]});assert.equal(await state(a,'remainder'),0);assert.equal(await state(b,'remainder'),40);assert.deepEqual(await form(a),{parts:[60,30,10]});
 await hit(a,'.segments');await a.getByLabel('Lane B').fill('10');assert.equal(await state(a,'remainder'),20);
 await page.waitForFunction(()=>{const s=document.querySelector('tw-segment-tray').shadowRoot,r=s.querySelector('#lanes').children[3],b=r.firstElementChild;return Math.abs(b.getBoundingClientRect().width-(r.clientWidth*.2))<2.1});
},
'angle-stage':async(page,a,b)=>{
 await a.getByLabel('Angle in degrees').fill('359');await press(page,a.getByRole('button',{name:'+15°'}));assert.deepEqual(await state(a),{angle:14});await a.getByLabel('Angle in degrees').focus();await page.keyboard.press('Home');assert.equal((await state(a)).angle,0);await hit(a,'.dial-hit');
 const r=await a.locator('#dial').boundingBox();const x=r.x+r.width*.82,y=r.y+r.height*.5;if(await page.evaluate(()=>navigator.maxTouchPoints>0))await page.touchscreen.tap(x,y);else await page.mouse.click(x,y);assert.ok(Math.abs((await state(a)).angle-90)<3);
 assert.equal((await state(b)).angle,45);assert.equal((await form(a)).angle,(await state(a)).angle);const m=await a.locator('.mechanism').evaluate(e=>getComputedStyle(e).zIndex);assert.ok(Number(m)>4);
},
'word-index':async(page,a,b)=>{
 await a.getByLabel('Workshop words').fill('Élan élan Thread thread a.b');await a.getByLabel('Find literal substring').fill('a.b');assert.equal(await state(a,'occurrences'),1);assert.deepEqual((await state(a,'frequencies')).slice(0,2),[{word:'élan',count:2},{word:'thread',count:2}]);
 assert.equal(await a.locator('#preview mark').textContent(),'a.b');assert.equal(await a.locator('#result mark').textContent(),'a.b');assert.equal((await state(b)).query,'thread');await hit(a,'.wordstage');
},
'match-thread':async(page,a,b)=>{
 await a.getByLabel('First sequence').fill('BANANA');await a.getByLabel('Second sequence').fill('ATANA');assert.equal(await state(a,'subsequence'),'AANA');assert.equal((await state(a,'pairs')).length,4);assert.equal(await a.locator('#lines line').count(),4);assert.notEqual(await state(b,'subsequence'),'AANA');await hit(a,'.loom');
 const result=await a.evaluate(e=>{const svg=e.shadowRoot.querySelector('#lines');return [...svg.querySelectorAll('line')].map(l=>({p1:l.getAttribute('x1'),p2:l.getAttribute('x2'),w:l.getBoundingClientRect().width,h:l.getBoundingClientRect().height,stroke:getComputedStyle(l).stroke}))});assert.ok(result.every(x=>x.h>0&&x.stroke!=='none'));assert.equal(Number(result[0].p1),(1.5/6*100));assert.equal(Number(result[0].p2),10);
}
};
const initial={'priority-dispenser':{queue:[{id:1,label:'Mask',priority:3},{id:2,label:'Cord',priority:1}],nextId:3},'run-ribbon':{source:'AAABBBCCDAA'},'check-punch':{digits:'123457'},'lap-spool':{elapsedMs:0,laps:[],running:false},'segment-tray':{parts:[20,30,10]},'angle-stage':{angle:45},'word-index':{text:'Thread cord thread brass. Élan élan.',query:'thread'},'match-thread':{left:'ABCADE',right:'BACDE'}};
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
   await scenarios[c.slug](page,a,b);const ev=await eventList(a);assert.ok(ev.length>0&&ev.every(x=>x.bubbles&&x.composed&&x.detail.action&&x.detail.previous!==x.detail.value));
   await page.getByRole('button',{name:'Reset form'}).click();assert.deepEqual(await state(a),initial[c.slug]);assert.equal((await eventList(a)).length,ev.length);
   await a.evaluate(e=>e.disabled=true);assert.equal(await a.evaluate(e=>new FormData(e.closest('form')).get('choice')),null);assert.ok(await a.locator('.fields input,.fields button,.fields textarea,.fields select').evaluateAll(es=>es.every(e=>e.disabled)));await a.evaluate(e=>e.disabled=false);
   if(reducedMotion==='reduce'){assert.ok(await a.locator('.mechanism').evaluate(e=>getComputedStyle(e).transitionDuration.split(',').every(s=>parseFloat(s)<=.001)))}
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'post-state overflow '+c.slug);count++;
  }
  assert.deepEqual(errors,[]);assert.deepEqual(external,[]);await context.close();
 }
 console.log('PASS '+count+' actual native scenarios across three viewport widths, normal/reduced motion, actual paint/hit geometry and state; zero external requests/page errors.');
}finally{await browser?.close();server.close()}
