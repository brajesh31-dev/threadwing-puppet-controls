import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile,stat} from 'node:fs/promises';
import {resolve,relative,extname,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
const require=createRequire(import.meta.url);
const {chromium}=require('playwright');
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const catalog=JSON.parse(await readFile(resolve(root,'catalog.json'),'utf8'));
const firstSix=catalog.components.slice(0,6);
const types={'.html':'text/html','.js':'text/javascript','.css':'text/css','.webp':'image/webp','.json':'application/json'};
const server=createServer(async(req,res)=>{try{const path=resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://localhost').pathname));const rel=relative(root,path);if(rel.startsWith('..'))throw Error('bad path');const file=(await stat(path)).isDirectory()?resolve(path,'index.html'):path;res.writeHead(200,{'content-type':types[extname(file)]||'application/octet-stream'});res.end(await readFile(file));}catch{res.writeHead(404);res.end()}});
const port=await new Promise(r=>server.listen(0,'127.0.0.1',()=>r(server.address().port)));
const origin='http://127.0.0.1:'+port;
let browser;const results=[];
const load=async(page,slug)=>{await page.goto(origin+'/controls/'+slug+'/demo.html');const tag=catalog.components.find(c=>c.slug===slug).tag;await page.evaluate(tag=>customElements.whenDefined(tag),tag);return [page.locator(tag).first(),page.locator(tag).nth(1)]};
const state=async(el,prop='value')=>el.evaluate((e,p)=>e[p],prop);
const changes=async(el)=>el.evaluate(e=>{e._testEvents=[];for(const t of ['threadwing-input','threadwing-change'])e.addEventListener(t,ev=>e._testEvents.push({type:t,bubbles:ev.bubbles,composed:ev.composed,detail:structuredClone(ev.detail)}));});
const emitted=async el=>el.evaluate(e=>e._testEvents);
const form=async el=>el.evaluate(e=>new FormData(e.closest('form')).get(e.getAttribute('name')));
const scenarios={
 'puppet-salute':async(page,a,b)=>{await changes(a);const old=await state(a,'checked');await a.getByRole('switch').click();assert.equal(await state(a,'checked'),!old);assert.equal(await state(b,'checked'),false);assert.equal(await form(a),'on');const ev=await emitted(a);assert.equal(ev.length,1);assert.equal(ev[0].detail.checked,true);assert.ok(ev[0].composed&&ev[0].bubbles);await a.evaluate(e=>e.checked=false);assert.equal((await emitted(a)).length,1);await a.getByRole('switch').focus();await page.keyboard.press('Space');assert.equal(await state(a,'checked'),true);await page.getByRole('button',{name:'Reset controls'}).click();assert.equal(await state(a,'checked'),false);},
 'thread-tension':async(page,a,b)=>{await changes(a);await a.locator('#range').fill('72');assert.equal(await state(a),72);assert.equal(await state(b),35);assert.equal(await form(a),'72');assert.equal(await a.locator('.stage').evaluate(e=>e.style.getPropertyValue('--t')),'72');const e=await emitted(a);assert.ok(e.some(x=>x.type==='threadwing-change'&&x.detail.value===72));await a.evaluate(e=>e.value=101);assert.equal(await state(a),100);assert.equal((await emitted(a)).length,e.length);await page.getByRole('button',{name:'Reset controls'}).click();assert.equal(await state(a),35);},
 'scene-cradle':async(page,a,b)=>{await changes(a);assert.equal(await state(a),'moon');await a.getByRole('radio',{name:'Moon'}).focus();await page.keyboard.press('ArrowRight');assert.equal(await state(a),'mask');assert.equal(await state(b),'bird');assert.equal(await form(a),'mask');assert.equal(await a.getByRole('radio',{name:'Mask'}).getAttribute('aria-checked'),'true');assert.equal(await a.locator('.stage').evaluate(e=>e.style.getPropertyValue('--scene')),'2');assert.equal((await emitted(a)).length,1);await page.getByRole('button',{name:'Reset controls'}).click();assert.equal(await state(a),'moon');},
 'cue-clamp':async(page,a,b)=>{await changes(a);const hold=a.getByRole('button',{name:'Hold to set cue',exact:true});await hold.focus();await page.keyboard.down('Space');await page.waitForTimeout(150);await page.keyboard.up('Space');assert.equal(await state(a,'checked'),false);assert.equal((await emitted(a)).length,0);await hold.focus();await page.keyboard.down('Space');await page.waitForTimeout(1100);await page.keyboard.up('Space');assert.equal(await state(a,'checked'),true);assert.equal(await state(b,'checked'),false);assert.equal(await form(a),'set');assert.equal((await emitted(a)).length,1);await a.getByRole('button',{name:'Release cue'}).click();assert.equal(await state(a,'checked'),false);assert.equal((await emitted(a)).length,2);},
 'prop-rail':async(page,a,b)=>{await changes(a);await a.getByRole('button',{name:'moon, position 2'}).click();await a.getByRole('button',{name:'← Earlier'}).click();assert.deepEqual(await state(a),['moon','bird','mask','lantern']);assert.deepEqual(await state(b),['bird','moon','mask','lantern']);assert.equal(await form(a),JSON.stringify(['moon','bird','mask','lantern']));assert.equal((await emitted(a)).length,1);const v=await state(a);v.push('invalid');assert.equal((await state(a)).length,4);await page.getByRole('button',{name:'Reset controls'}).click();assert.deepEqual(await state(a),['bird','moon','mask','lantern']);},
 'curtain-wind-timer':async(page,a,b)=>{await changes(a);await a.locator('#seconds').fill('5');await a.locator('#seconds').press('Tab');assert.equal(await state(a,'duration'),5);await a.getByRole('button',{name:'Start'}).click();await page.waitForTimeout(300);assert.equal(await state(a,'running'),true);assert.equal(await state(b,'elapsed'),0);await a.getByRole('button',{name:'Pause'}).click();const elapsed=await state(a,'elapsed');assert.ok(elapsed>0);await page.waitForTimeout(200);assert.equal(await state(a,'elapsed'),elapsed);await a.getByRole('button',{name:'Resume'}).click();await a.evaluate(e=>{const p=e.parentElement;e.remove();p.prepend(e)});assert.equal(await state(a,'running'),false);const frozen=await state(a,'elapsed');await page.waitForTimeout(150);assert.equal(await state(a,'elapsed'),frozen);await a.getByRole('button',{name:'Reset',exact:true}).click();assert.equal(await state(a,'elapsed'),0);assert.equal(await form(a),'0');assert.ok((await emitted(a)).some(x=>x.detail.action==='pause'));},
};
try{
 browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_PATH?{executablePath:process.env.CHROMIUM_PATH}:{})});
 for(const viewport of [{width:930,height:900},{width:390,height:844},{width:320,height:800}])for(const motion of ['no-preference','reduce']){
  const context=await browser.newContext({viewport,reducedMotion:motion,hasTouch:viewport.width!==930});
  const page=await context.newPage(),errors=[],external=[];
  page.on('pageerror',e=>errors.push(String(e)));page.on('request',r=>{if(!r.url().startsWith(origin)&&!r.url().startsWith('data:'))external.push(r.url())});
  await page.goto(origin+'/index.html');
  await page.evaluate(tags=>Promise.all(tags.map(x=>customElements.whenDefined(x))),catalog.components.map(c=>c.tag));
  assert.equal(await page.locator('main .entry').count(),catalog.implemented);assert.equal(await page.locator('.stats [data-count=implemented]').textContent(),String(catalog.implemented));assert.equal(await page.locator('.stats [data-count=live]').textContent(),String(catalog.live));
  await page.locator('#gallery-search').fill('bobbin stepper');assert.equal(await page.locator('#gallery-count').textContent(),'1 of '+catalog.implemented+' controls');assert.equal(await page.locator('.entry:not([hidden])').count(),1);
  await page.locator('#gallery-search').fill('no such mechanism');assert.equal(await page.locator('#gallery-count').textContent(),'0 of '+catalog.implemented+' controls');assert.equal(await page.locator('#gallery-empty').isVisible(),true);
  await page.locator('#gallery-clear').click();assert.equal(await page.locator('#gallery-count').textContent(),catalog.implemented+' of '+catalog.implemented+' controls');assert.equal(await page.locator('.entry:not([hidden])').count(),catalog.implemented);assert.match(await page.locator('.stats').textContent(),new RegExp(catalog.live+'\\s*VERIFIED LIVE'));
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'gallery overflow');
  assert.equal(await page.evaluate(()=>[...document.querySelectorAll('img')].every(i=>i.complete&&i.naturalWidth>0)),true);
  // Verify each independent demo has two genuine isolated control instances.
  for(const c of firstSix){const [a,b]=await load(page,c.slug);assert.equal(await a.count(),1);assert.equal(await b.count(),1);await a.evaluate(e=>Promise.all([...e.shadowRoot.querySelectorAll('img')].map(i=>i.decode())));assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'demo overflow '+c.slug);await scenarios[c.slug](page,a,b);results.push(c.slug+' '+viewport.width+' '+motion);}
  assert.deepEqual(errors,[]);assert.deepEqual(external,[]);await context.close();
 }
 console.log('PASS',results.length,'native standalone interaction scenarios, three gallery widths, both motion preferences, zero external requests/page errors.');
}finally{await browser?.close();server.close()}
