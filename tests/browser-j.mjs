import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile,stat} from 'node:fs/promises';
import {resolve,relative,extname,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
const {chromium}=createRequire(import.meta.url)('playwright');
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const cat=JSON.parse(await readFile(resolve(root,'catalog-expansion-j.json'),'utf8'));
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
const art=(a)=>a.evaluate(e=>{const s=e.shadowRoot;return Promise.all([...s.querySelectorAll('img')].map(async i=>{await i.decode();return i.naturalWidth>0&&i.naturalHeight>0}))});
const move=async(a,sel,prop,action)=>{const before=await a.locator(sel).evaluate((e,k)=>getComputedStyle(e)[k],prop);await action();await a.locator(sel).evaluate((e,{before,prop})=>new Promise((resolve,reject)=>{let n=0;const tick=()=>{if(getComputedStyle(e)[prop]!==before)return resolve();if(++n>100)return reject(Error('moving artwork did not change '+prop));requestAnimationFrame(tick)};tick()}),{before,prop});};
// Independently measured grommet centers from the original decoded frame, in artwork pixels.
// Compare SVG points with the actual centered object-fit:contain image paint box at every viewport.
const pegGeometry=async(a,expectedMask)=>{
 await a.locator('.stage').scrollIntoViewIfNeeded();
 const result=await a.evaluate((e,mask)=>{
  const r=e.shadowRoot,base=r.querySelector('.base'),svg=r.querySelector('#graph'),box=base.getBoundingClientRect();
  const full=[[64,73],[288,73],[64,173],[288,173]],pairs=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
  const scale=Math.min(box.width/base.naturalWidth,box.height/base.naturalHeight);
  const offsetX=box.x+(box.width-base.naturalWidth*scale)/2,offsetY=box.y+(box.height-base.naturalHeight*scale)/2;
  const actual=full.map(([x,y])=>({x:offsetX+x*scale,y:offsetY+y*scale}));
  const matrix=svg.getScreenCTM(),toScreen=(x,y)=>new DOMPoint(x,y).matrixTransform(matrix);
  const dist=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y);
  const peg=[...svg.querySelectorAll('circle[data-node]')].map((n,i)=>{
    const p=toScreen(n.cx.baseVal.value,n.cy.baseVal.value),label=svg.querySelector('[data-label="'+n.dataset.node+'"]'),labelBox=label.getBoundingClientRect();
    const active=pairs.some(([x,y],j)=>(mask&(1<<j))&&(x===i||y===i));
    const top=r.elementFromPoint(p.x,p.y);
    return {id:n.dataset.node,error:dist(p,actual[i]),active:n.classList.contains('knot')===active,
      paints:!active||top===n,clear:i%2?labelBox.left>p.x+14*scale:labelBox.right<p.x-14*scale};
   });
  const edges=[...svg.querySelectorAll('line')].map(n=>{const [a,b]=[...n.dataset.edge].map(x=>'ABCD'.indexOf(x));return {name:n.dataset.edge,start:dist(toScreen(n.x1.baseVal.value,n.y1.baseVal.value),actual[a]),end:dist(toScreen(n.x2.baseVal.value,n.y2.baseVal.value),actual[b]),visible:getComputedStyle(n).stroke!=='none'&&n.getTotalLength()>0}});
  return {width:base.naturalWidth,height:base.naturalHeight,fit:getComputedStyle(base).objectFit,position:getComputedStyle(base).objectPosition,peg,edges};
 },expectedMask);
 assert.deepEqual([result.width,result.height,result.fit,result.position],[354,243,'contain','50% 50%']);
 assert.equal(result.peg.length,4);
 assert.ok(result.peg.every(p=>p.error<.6&&p.active&&p.paints&&p.clear),'Grommet centers, knots, adjacent labels: '+JSON.stringify(result.peg));
 const names=['AB','AC','AD','BC','BD','CD'].filter((_,i)=>expectedMask&(1<<i));
 assert.deepEqual(result.edges.map(x=>x.name),names);assert.ok(result.edges.every(x=>x.start<.6&&x.end<.6&&x.visible),'Real cord endpoints: '+JSON.stringify(result.edges));
};
const scenarios={
'cord-network':async(page,a,b)=>{
 await a.evaluate(e=>e.value=0);assert.equal((await state(a,'groups')).length,4);await hit(a,'.plot');await pegGeometry(a,0);
 await move(a,'.mechanism','left',()=>press(page,a.getByRole('button',{name:'A–B'})));assert.equal(await a.locator('#graph line').count(),1);assert.deepEqual(await state(a,'groups'),[['A','B'],['C'],['D']]);assert.equal(await form(a),1);assert.equal(await state(b),21);await pegGeometry(a,1);
 await a.getByRole('button',{name:'C–D'}).focus();await page.keyboard.press('Enter');assert.equal(await state(a),33);assert.equal((await state(a,'groups')).length,2);await pegGeometry(a,33);
 for(const name of ['A–C','A–D','B–C','B–D'])await press(page,a.getByRole('button',{name}));assert.equal(await state(a),63);assert.equal(await form(a),63);assert.equal((await state(a,'groups')).length,1);assert.equal(await a.locator('#status').textContent(),'A–B–C–D • 1 connected group');await pegGeometry(a,63);assert.equal(await state(b),21);
},
'coin-counter':async(page,a,b)=>{
 await a.getByLabel('Token target').fill('17');assert.deepEqual(await state(a,'solution'),[10,7]);await hit(a,'.wells');
 await move(a,'.mechanism','top',()=>press(page,a.getByRole('button',{name:'7',exact:true})));assert.deepEqual(await state(a,'solution'),[10,3,3,1]);assert.deepEqual(await form(a),{amount:17,mask:11});assert.deepEqual(await state(b,'solution'),[7,7]);
 for(const name of ['1','3','10'])await press(page,a.getByRole('button',{name,exact:true}));assert.equal(await state(a,'solution'),null);
},
'weekly-leaf':async(page,a,b)=>{
 await a.getByLabel('Start weekday').selectOption('3');assert.deepEqual(await state(a,'offsets'),[1,4,6,8,11,13]);await hit(a,'.week');
 await move(a,'.mechanism','left',()=>press(page,a.getByRole('button',{name:'Fri',exact:true})));assert.deepEqual(await state(a,'offsets'),[4,6,11,13,18,20]);assert.deepEqual(await form(a),{day:3,mask:5});assert.equal((await state(b)).day,2);
},
'permutation-rack':async(page,a,b)=>{
 await a.getByLabel('Permutation rank').fill('23');assert.deepEqual(await state(a,'order'),['D','C','B','A']);assert.equal(await a.getByRole('button',{name:'Next'}).isDisabled(),true);await hit(a,'.slots');
 await move(a,'.mechanism','top',async()=>{await a.getByRole('button',{name:'Previous'}).focus();await page.keyboard.press('Enter')});assert.equal(await form(a),22);assert.equal(await state(b),7);assert.deepEqual(await state(a,'order'),['D','C','A','B']);
},
'domino-jig':async(page,a,b)=>{
 await hit(a,'.board');await press(page,a.getByRole('button',{name:'Seat tile'}));assert.deepEqual(await state(a,'occupied'),[0,1]);assert.equal(await a.getByRole('button',{name:'Seat tile'}).isDisabled(),true);assert.equal(await state(b,'occupied').then(x=>x.length),0);
 await move(a,'.mechanism','left',()=>a.getByLabel('Start cell').selectOption('2'));await a.getByLabel('Direction').selectOption('1');await press(page,a.getByRole('button',{name:'Seat tile'}));assert.deepEqual(await state(a,'occupied'),[0,1,2,6]);assert.equal((await form(a)).length,2);await a.getByLabel('Start cell').selectOption('15');assert.equal(await state(a,'canPlace'),false);await press(page,a.getByRole('button',{name:'Remove last'}));assert.equal(await a.locator('.board .filled').count(),2);
},
'automaton-gate':async(page,a,b)=>{
 await hit(a,'.gates');assert.equal(await state(a,'accepted'),false);await move(a,'.mechanism','left',()=>press(page,a.getByRole('button',{name:'Append A'})));assert.equal(await state(a,'accepted'),true);assert.deepEqual(await state(a,'trace'),[0,1,2,3]);assert.equal(await form(a),'ABA');assert.equal(await state(b),'AB');await a.getByLabel('Rehearsal A/B sequence').fill('AB!AB');assert.equal(await state(a),'ABAB');assert.equal(await state(a,'accepted'),false);
},
'parcel-nest':async(page,a,b)=>{
 await hit(a,'.crates');await a.getByLabel('Parcel size').fill('10');await move(a,'.mechanism','left',()=>press(page,a.getByRole('button',{name:'Pack parcel'})));assert.deepEqual(await state(a,'bins'),[[6,4],[7,2],[10]]);assert.equal(await a.locator('.crate').count(),3);assert.equal((await form(a)).length,5);assert.equal((await state(b)).length,4);await press(page,a.getByRole('button',{name:'Remove last'}));assert.equal((await state(a,'bins')).length,2);
},
'gear-coupler':async(page,a,b)=>{
 await hit(a,'.dialoverlay');assert.equal(await state(a,'drivenAngle'),300);await a.getByLabel('Driver teeth').fill('36');assert.equal(await state(a,'ratio'),1);assert.equal(await state(a,'drivenAngle'),270);await move(a,'.mechanism','transform',async()=>{await a.getByLabel('Handwheel angle').focus();await page.keyboard.press('End')});assert.equal((await form(a)).angle,359);assert.equal(await state(a,'drivenAngle'),1);assert.equal((await state(b)).angle,90);assert.notEqual(await a.locator('.other').evaluate(e=>getComputedStyle(e).transform),'none');
}
};
const initial={'cord-network':21,'coin-counter':{amount:14,mask:15},'weekly-leaf':{day:2,mask:21},'permutation-rack':7,'domino-jig':[],'automaton-gate':'AB','parcel-nest':[6,4,7,2],'gear-coupler':{driver:24,driven:36,angle:90}};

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
   await scenarios[c.slug](page,a,b);const ev=await eventList(a);assert.ok(ev.length>0&&ev.every(x=>x.bubbles&&x.composed&&x.detail.action&&JSON.stringify(x.detail.previous)!==JSON.stringify(x.detail.value)));assert.deepEqual(await a.evaluate(e=>e._nativeEvents),{input:ev.length,change:ev.length});
   await page.getByRole('button',{name:'Reset form'}).click();assert.deepEqual(await state(a),initial[c.slug]);assert.equal((await eventList(a)).length,ev.length);
   await a.evaluate(e=>e.disabled=true);assert.equal(await a.evaluate(e=>new FormData(e.closest('form')).get('choice')),null);assert.ok(await a.locator('.fields input,.fields button,.fields textarea,.fields select').evaluateAll(es=>es.every(e=>e.disabled)));await a.evaluate(e=>e.disabled=false);
   await a.evaluate(e=>{const p=e.parentNode,n=e.nextSibling;e.remove();p.insertBefore(e,n)});assert.deepEqual(await state(a),initial[c.slug]);assert.equal((await eventList(a)).length,ev.length);
   if(c.slug==='gear-coupler'){await a.getByLabel('Handwheel angle').focus();await page.keyboard.press('End')}else await press(page,a.locator('.fields button:not(:disabled)').first());assert.equal((await eventList(a)).length,ev.length+1);assert.deepEqual(await a.evaluate(e=>e._nativeEvents),{input:ev.length+1,change:ev.length+1});
   if(reducedMotion==='reduce'){assert.ok(await a.locator('.mechanism').evaluate(e=>getComputedStyle(e).transitionDuration.split(',').every(s=>parseFloat(s)<=.001)))}
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'post-state overflow '+c.slug);count++;
  }
  assert.deepEqual(errors,[]);assert.deepEqual(external,[]);await context.close();
 }
 console.log('PASS '+count+' actual native scenarios across three viewport widths, normal/reduced motion, actual paint/hit geometry and state; zero external requests/page errors.');
}finally{await browser?.close();server.close()}
