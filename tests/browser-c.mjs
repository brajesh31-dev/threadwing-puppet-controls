import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile,stat} from 'node:fs/promises';
import {resolve,relative,extname,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
const require=createRequire(import.meta.url);
const {chromium}=require('playwright');
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const cat=JSON.parse(await readFile(resolve(root,'catalog-expansion-c.json'),'utf8'));
const integrated=JSON.parse(await readFile(resolve(root,'catalog.json'),'utf8'));
const mime={'.html':'text/html','.js':'text/javascript','.css':'text/css','.webp':'image/webp','.json':'application/json'};
const server=createServer(async(req,res)=>{try{const path=resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://localhost').pathname));if(relative(root,path).startsWith('..'))throw Error('path');const file=(await stat(path)).isDirectory()?resolve(path,'index.html'):path;res.writeHead(200,{'content-type':mime[extname(file)]||'application/octet-stream'});res.end(await readFile(file));}catch{res.writeHead(404);res.end()}});
const port=await new Promise(r=>server.listen(0,'127.0.0.1',()=>r(server.address().port)));
const origin='http://127.0.0.1:'+port;
let browser;let count=0;
const load=async(page,slug)=>{await page.goto(origin+'/controls/'+slug+'/demo.html');const tag=cat.components.find(x=>x.slug===slug).tag;await page.evaluate(tag=>customElements.whenDefined(tag),tag);const a=page.locator(tag).first(),b=page.locator(tag).nth(1);await a.evaluate(e=>Promise.all([...e.shadowRoot.querySelectorAll('img')].map(img=>img.decode())));return[a,b]};
const state=(a,p='value')=>a.evaluate((e,p)=>e[p],p);
const eventList=a=>a.evaluate(e=>e._events);
const capture=a=>a.evaluate(e=>{e._events=[];for(const t of ['threadwing-change','threadwing-input','threadwing-filter'])e.addEventListener(t,x=>e._events.push({type:t,bubbles:x.bubbles,composed:x.composed,detail:structuredClone(x.detail)}))});
const form=a=>a.evaluate(e=>new FormData(e.closest('form')).get(e.getAttribute('name')));
const activate=async(page,locator)=>await page.evaluate(()=>navigator.maxTouchPoints>0)?locator.tap():locator.click();
const scenarios={
'cue-timeline':async(page,a,b)=>{
 await capture(a);await a.locator('input').focus();await page.keyboard.press('End');assert.equal(await state(a),4);assert.equal(await state(b),0);assert.equal(await form(a),'4');assert.ok(await a.getByRole('button',{name:'Next'}).isDisabled());assert.equal(await a.locator('.cue-name').textContent(),'End');await activate(page,a.getByRole('button',{name:'Previous'}));assert.equal(await state(a),3);await a.evaluate(e=>e.value=99);assert.equal(await state(a),4);assert.equal((await eventList(a)).length,2);
},
'prop-cabinet':async(page,a,b)=>{
 await capture(a);await a.getByRole('tab',{name:'Tools'}).focus();await page.keyboard.press('ArrowDown');assert.equal(await state(a),'cloth');assert.equal(await state(b),'tools');assert.equal(await form(a),'cloth');assert.equal(await a.getByRole('tab',{name:'Cloth'}).getAttribute('aria-selected'),'true');assert.equal(await a.getByRole('tabpanel',{name:'Cloth'}).isVisible(),true);assert.equal(await a.locator('#panel-tools').isVisible(),false);assert.equal(await a.evaluate(e=>e.shadowRoot.activeElement.id),'tab-cloth');await page.keyboard.press('End');assert.equal(await state(a),'papers');await a.evaluate(e=>e.value='invalid');assert.equal(await state(a),'tools');assert.equal((await eventList(a)).length,2);
},
'proof-checklist':async(page,a,b)=>{
 await capture(a);assert.ok(await a.getByRole('checkbox',{name:'Review layout'}).isDisabled());await activate(page,a.getByRole('checkbox',{name:'Mark proof'}));await a.getByRole('checkbox',{name:'Review layout'}).focus();await page.keyboard.press('Space');await activate(page,a.getByRole('checkbox',{name:'Accept rehearsal'}));assert.equal(await state(a),3);assert.equal(await state(b),0);assert.equal(await form(a),'3');assert.equal(await a.locator('.holes .done').count(),3);await activate(page,a.getByRole('checkbox',{name:'Mark proof'}));assert.equal(await state(a),0);assert.ok(await a.getByRole('checkbox',{name:'Accept rehearsal'}).isDisabled());assert.equal(await a.getByRole('checkbox',{name:'Review layout'}).isChecked(),false);assert.equal((await eventList(a)).length,4);
},
'counterweight-balance':async(page,a,b)=>{
 await capture(a);await a.locator('#left').fill('3');await a.locator('#left').press('Tab');assert.deepEqual(await state(a),[3,2]);assert.deepEqual(await state(b),[2,2]);assert.equal(await form(a),'[3,2]');assert.equal(await a.locator('.balance-indicator').textContent(),'LEVEL');await a.locator('#right').fill('10');await a.locator('#right').press('Tab');assert.deepEqual(await state(a),[3,6]);assert.equal(await a.locator('.balance-indicator').textContent(),'RIGHT HEAVIER');await activate(page,a.getByRole('button',{name:'Match right to left'}));assert.deepEqual(await state(a),[3,3]);assert.ok(await a.getByRole('button',{name:'Match right to left'}).isDisabled());await a.evaluate(e=>e.value=[-1,99]);assert.deepEqual(await state(a),[0,6]);assert.equal((await eventList(a)).length,3);
},
'folio-index':async(page,a,b)=>{
 await capture(a);await activate(page,a.getByRole('button',{name:'5',exact:true}));assert.equal(await form(a),'5');assert.equal(await state(b),1);assert.equal(await a.getByRole('button',{name:'5',exact:true}).getAttribute('aria-current'),'page');assert.match(await a.locator('.page-content').textContent(),/folds/);await a.getByRole('button',{name:'Last'}).focus();await page.keyboard.press('Enter');assert.equal(await state(a),7);assert.ok(await a.getByRole('button',{name:'Next'}).isDisabled());await a.getByRole('button',{name:'First'}).click();assert.equal(await state(a),1);assert.ok(await a.getByRole('button',{name:'Back'}).isDisabled());assert.equal((await eventList(a)).length,3);
},
'enamel-palette':async(page,a,b)=>{
 await capture(a);await a.getByRole('radio',{name:'Rust'}).focus();await page.keyboard.press('ArrowRight');assert.equal(await state(a),'#778957');assert.equal(await state(b),'#964f39');assert.equal(await form(a),'#778957');assert.equal(await a.evaluate(e=>e.style.getPropertyValue('--threadwing-selected-color')),'#778957');await activate(page,a.getByRole('radio',{name:'Slate'}));assert.equal(await state(a),'#456779');await a.evaluate(e=>e.value='url(https://invalid.example)');assert.equal(await state(a),'#964f39');assert.equal((await eventList(a)).length,2);
},
'cloth-comparator':async(page,a,b)=>{
 await capture(a);await a.locator('input').focus();await page.keyboard.press('End');assert.equal(await state(a),100);assert.equal(await state(b),50);assert.equal(await form(a),'100');assert.equal(await a.locator('.stage').evaluate(e=>e.style.getPropertyValue('--wipe')),'100');await activate(page,a.getByRole('button',{name:'Rust'}));assert.equal(await state(a),0);await activate(page,a.getByRole('button',{name:'Half'}));assert.equal(await state(a),50);assert.equal((await eventList(a)).length,3);
},
'revision-tile':async(page,a,b)=>{
 await capture(a);const commit=async v=>{await a.locator('select').selectOption(v);await a.getByRole('button',{name:'Commit'}).click()};assert.ok(await a.getByRole('button',{name:'Undo'}).isDisabled());await commit('star');await commit('diamond');assert.equal(await form(a),'diamond');assert.equal(await state(b),'plain');await a.getByRole('button',{name:'Undo'}).focus();await page.keyboard.press('Enter');assert.equal(await state(a),'star');assert.equal(await state(a,'canRedo'),true);await activate(page,a.getByRole('button',{name:'Redo'}));assert.equal(await state(a),'diamond');await a.getByRole('button',{name:'Undo'}).click();await commit('plain');assert.equal(await state(a,'canRedo'),false);assert.ok(await a.getByRole('button',{name:'Redo'}).isDisabled());assert.equal(await a.locator('.motif').textContent(),'·');assert.equal((await eventList(a)).length,6);await a.evaluate(e=>e.value='star');assert.equal(await state(a,'canUndo'),false);
}
};
const initial={'cue-timeline':0,'prop-cabinet':'tools','proof-checklist':0,'counterweight-balance':[2,2],'folio-index':1,'enamel-palette':'#964f39','cloth-comparator':50,'revision-tile':'plain'};
try{
 browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_PATH?{executablePath:process.env.CHROMIUM_PATH}:{})});
 for(const width of [930,390,320])for(const reducedMotion of ['no-preference','reduce']){
  const context=await browser.newContext({viewport:{width,height:844},reducedMotion,hasTouch:width!==930});
  const page=await context.newPage(),errors=[],external=[];page.on('pageerror',e=>errors.push(String(e)));page.on('request',r=>{if(!r.url().startsWith(origin)&&!r.url().startsWith('data:'))external.push(r.url())});
  await page.goto(origin+'/index.html');await page.evaluate(tags=>Promise.all(tags.map(t=>customElements.whenDefined(t))),cat.components.map(x=>x.tag));assert.equal(await page.locator('.entry').count(),integrated.implemented);assert.equal(await page.locator('.stats [data-count=implemented]').textContent(),String(integrated.implemented));assert.equal(await page.locator('.stats [data-count=live]').textContent(),String(integrated.live));assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'gallery overflow');await page.evaluate(()=>Promise.all([...document.querySelectorAll('img')].map(i=>i.decode())));
  for(const c of cat.components){const [a,b]=await load(page,c.slug);assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'demo overflow '+c.slug);await scenarios[c.slug](page,a,b);const es=await eventList(a);assert.ok(es.length>0&&es.every(e=>e.bubbles&&e.composed));await page.getByRole('button',{name:'Reset form'}).click();assert.deepEqual(await state(a),initial[c.slug]);assert.equal((await eventList(a)).length,es.length);if(c.slug==='cue-timeline'){await a.evaluate(e=>{const form=e.closest('form');e.remove();form.prepend(e)});await activate(page,a.getByRole('button',{name:'Next'}));assert.equal(await state(a),1);assert.equal((await eventList(a)).length,es.length+1);await page.getByRole('button',{name:'Reset form'}).click()}if(reducedMotion==='reduce'){const ds=await a.evaluate(e=>[...e.shadowRoot.querySelectorAll('.obj')].map(x=>getComputedStyle(x).transitionDuration));assert.ok(ds.every(v=>v.split(',').every(n=>parseFloat(n)<=.001)),c.slug+' reduced-motion transition')} {await a.evaluate(e=>e.disabled=true);assert.equal(await form(a),null,'disabled form omitted '+c.slug);await a.evaluate(e=>e.disabled=false)}assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'post-state overflow '+c.slug);count++}
  assert.deepEqual(errors,[]);assert.deepEqual(external,[]);await context.close();
 }
 console.log('PASS '+count+' actual native scenarios across 930/390/320 CSS pixels, both motion modes and 6 gallery profiles; zero unexpected external requests/page errors.');
}finally{await browser?.close();server.close()}
