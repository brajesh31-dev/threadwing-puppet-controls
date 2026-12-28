import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile,stat} from 'node:fs/promises';
import {resolve,relative,extname,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
const require=createRequire(import.meta.url);
const {chromium}=require('playwright');
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const cat=JSON.parse(await readFile(resolve(root,'catalog-expansion-f.json'),'utf8'));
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
'aspect-jig':async(page,a,b)=>{
 await capture(a);await a.locator('#width').fill('73');await a.locator('#width').press('Tab');assert.deepEqual(await state(a),{width:74,height:37,locked:true});assert.deepEqual(await state(b),{width:60,height:30,locked:true});assert.deepEqual(JSON.parse(await form(a)),{width:74,height:37,locked:true});await a.locator('#height').fill('90');await a.locator('#height').press('Tab');assert.deepEqual(await state(a),{width:100,height:50,locked:true});await activate(page,a.getByRole('checkbox',{name:'Lock 2:1 ratio'}));await a.locator('#height').fill('83');await a.locator('#height').press('Tab');assert.deepEqual(await state(a),{width:100,height:83,locked:false});await a.getByRole('checkbox',{name:'Lock 2:1 ratio'}).focus();await page.keyboard.press('Space');assert.deepEqual(await state(a),{width:100,height:50,locked:true});assert.equal(await a.locator('.dimensions').textContent(),'100 × 50');assert.equal((await eventList(a)).length,5);
},
'fraction-wheel':async(page,a,b)=>{
 // Actual painted sector regression: every quarter including empty/full; verify the
 // browser-resolved color stop angles, concentric square geometry and topmost hits.
 const assertSector=async(n,d)=>{
  await a.evaluate((e,v)=>e.value=v,[n,d]);await a.locator('.stage').scrollIntoViewIfNeeded();
  const visual=await a.evaluate(e=>{const s=e.shadowRoot,fill=s.querySelector('.fill'),dial=s.querySelector('.dial'),orbit=s.querySelector('.pointer-orbit'),read=s.querySelector('.readout'),stage=s.querySelector('.stage');const f=fill.getBoundingClientRect(),b=dial.getBoundingClientRect(),r=read.getBoundingClientRect();const css=getComputedStyle(fill),point=(rect)=>s.elementFromPoint(rect.x+rect.width/2,rect.y+rect.height/2);return {gradient:css.backgroundImage,sweep:getComputedStyle(stage).getPropertyValue('--sweep').trim(),borderRadius:css.borderRadius,zFill:Number(css.zIndex),zDial:Number(getComputedStyle(dial).zIndex),zOrbit:Number(getComputedStyle(orbit).zIndex),zRead:Number(getComputedStyle(read).zIndex),fill:[f.x,f.y,f.width,f.height],dial:[b.x,b.y,b.width,b.height],read:[r.x,r.y,r.width,r.height],fillTop:point(f)===fill,readTop:point(r)===read,readout:read.textContent}});
  const sweep=360*n/d;
  assert.match(visual.gradient,/^conic-gradient/);
  const stops=[...visual.gradient.matchAll(/(rgba?\([^)]*\))\s*(-?[\d.]+)(deg|%)/g)].map(m=>({color:m[1],angle:Number(m[2])*(m[3]==='%'?3.6:1)}));
  assert.equal(stops.length,4,visual.gradient);
  assert.deepEqual(stops.map(x=>x.angle),[0,sweep,sweep,360]);
  assert.equal(stops[0].color,stops[1].color);assert.equal(stops[2].color,stops[3].color);assert.notEqual(stops[0].color,stops[2].color);
  assert.equal(visual.sweep,sweep+'deg');assert.equal(visual.borderRadius,'50%');
  assert.ok(visual.zDial<visual.zFill&&visual.zFill<visual.zOrbit&&visual.zOrbit<visual.zRead);
  const [x,y,w,h]=visual.fill,[dx,dy,dw,dh]=visual.dial,[rx,ry,rw,rh]=visual.read;
  assert.ok(w>0&&Math.abs(w-h)<1.5&&Math.abs(dw-dh)<1.5,'face and sector must be circular');
  assert.ok(Math.abs(w/dw-.64)<.02&&Math.abs(x+w/2-(dx+dw/2))<1.5&&Math.abs(y+h/2-(dy+dh/2))<1.5,'sector must be centered and inside original carved face');
  assert.ok(ry>=dy+dh-1&&rw>0&&rh>0,'readout must sit below dial');
  assert.ok(visual.fillTop&&visual.readTop,'actual hit-tested sector and readable label must not be occluded');
  assert.equal(visual.readout,n+' / '+d+' · '+(100*n/d).toFixed(1)+'%');
  assert.equal(await form(a),JSON.stringify([n,d]));
 };
 await capture(a);for(const n of [0,1,2,3,4])await assertSector(n,4);
 assert.equal((await eventList(a)).length,0,'silent host updates');
 await a.evaluate(e=>e.value=[6,8]);
 assert.deepEqual(await state(a,'reduced'),[3,4]);await activate(page,a.getByRole('button',{name:'Reduce fraction'}));assert.deepEqual(await state(a),[3,4]);assert.deepEqual(await state(b),[6,8]);assert.equal(await form(a),'[3,4]');assert.ok(await a.getByRole('button',{name:'Reduce fraction'}).isDisabled());assert.equal(await a.evaluate(e=>e.shadowRoot.activeElement?.id),'n');await a.locator('#d').fill('2');await a.locator('#d').press('Tab');assert.deepEqual(await state(a),[2,2]);await a.locator('#n').fill('0');await a.locator('#n').press('Tab');assert.deepEqual(await state(a,'reduced'),[0,1]);await a.getByRole('button',{name:'Reduce fraction'}).focus();await page.keyboard.press('Enter');assert.deepEqual(await state(a),[0,1]);await a.evaluate(e=>e.value=[99,0]);assert.deepEqual(await state(a),[1,1]);assert.equal((await eventList(a)).length,4);
},
'tray-assignment':async(page,a,b)=>{
 await capture(a);await a.getByRole('combobox',{name:'Prop A'}).selectOption('2');assert.deepEqual(await state(a),[2,1,3]);assert.deepEqual(await state(b),[1,2,3]);assert.equal(await form(a),'[2,1,3]');assert.equal(await a.locator('b[data-prop="1"]').evaluate(e=>e.style.getPropertyValue('--slot')),'1');await a.getByRole('combobox',{name:'Prop C'}).selectOption('2');assert.deepEqual(await state(a),[3,1,2]);await activate(page,a.getByRole('button',{name:'Restore sockets'}));assert.deepEqual(await state(a),[1,2,3]);await a.evaluate(e=>e.value=[2,2,3]);assert.deepEqual(await state(a),[1,2,3]);assert.equal((await eventList(a)).length,3);
},
'snap-rail':async(page,a,b)=>{
 await capture(a);assert.equal(await state(a,'snapped'),40);await a.locator('#step').selectOption('25');assert.deepEqual(await state(a),{raw:43,step:25});assert.equal(await state(a,'snapped'),50);assert.deepEqual(await state(b),{raw:43,step:10});await activate(page,a.getByRole('button',{name:'Commit snapped'}));assert.deepEqual(JSON.parse(await form(a)),{raw:50,step:25});assert.ok(await a.getByRole('button',{name:'Commit snapped'}).isDisabled());await a.locator('#raw').focus();await page.keyboard.press('ArrowRight');assert.equal((await state(a)).raw,51);assert.equal(await state(a,'snapped'),50);assert.equal(await a.locator('.stage').evaluate(e=>e.style.getPropertyValue('--raw')),'51');await a.evaluate(e=>e.value={raw:200,step:7});assert.deepEqual(await state(a),{raw:100,step:10});assert.equal((await eventList(a)).length,3);
},
'draw-cabinet':async(page,a,b)=>{
 await capture(a);await activate(page,a.getByRole('button',{name:'Draw next cue'}));const first=(await state(a,'drawn'))[0];assert.deepEqual(await state(b,'drawn'),[]);await a.getByRole('button',{name:'Draw next cue'}).focus();await page.keyboard.press('Space');await activate(page,a.getByRole('button',{name:'Draw next cue'}));await activate(page,a.getByRole('button',{name:'Draw next cue'}));assert.equal(new Set(await state(a,'drawn')).size,4);assert.deepEqual(JSON.parse(await form(a)),{seed:7,drawn:4});assert.ok(await a.getByRole('button',{name:'Draw next cue'}).isDisabled());assert.equal(await a.evaluate(e=>e.shadowRoot.activeElement?.className),'restart');await activate(page,a.getByRole('button',{name:'Restart same order'}));await activate(page,a.getByRole('button',{name:'Draw next cue'}));assert.equal((await state(a,'drawn'))[0],first);await a.locator('#seed').fill('8');await a.locator('#seed').press('Tab');assert.deepEqual(await state(a),{seed:8,drawn:0});assert.equal((await eventList(a)).length,7);
},
'expression-strip':async(page,a,b)=>{
 await capture(a);assert.equal(await state(a,'result'),14);await a.locator('input').fill('8/0');assert.equal(await state(a,'result'),null);assert.equal(await a.evaluate(e=>e.closest('form').checkValidity()),false);await a.locator('input').fill('12-3*2');assert.equal(await state(a,'result'),6);assert.equal(await state(b,'result'),14);assert.equal(await form(a),'12-3*2');assert.equal(await a.evaluate(e=>e.closest('form').checkValidity()),true);await a.locator('input').fill('<b>7</b>');assert.equal(await state(a,'result'),null);assert.equal(await a.locator('.print b').count(),0);await activate(page,a.getByRole('button',{name:'Use 2+3*4'}));assert.equal(await state(a,'result'),14);assert.equal((await eventList(a)).length,4);
},
'contrast-lens':async(page,a,b)=>{
 await capture(a);const ratio=await state(a,'ratio');assert.ok(ratio>10);await a.locator('#fg').selectOption('#f9e8c5');assert.equal(await state(a,'ratio'),1);assert.deepEqual(await state(b),{fg:'#241912',bg:'#f9e8c5'});assert.ok(await a.getByRole('button',{name:'Swap swatches'}).isDisabled());await a.locator('#bg').selectOption('#52766e');const mixed=await state(a,'ratio');assert.ok(mixed>1);await a.getByRole('button',{name:'Swap swatches'}).focus();await page.keyboard.press('Enter');assert.equal(await state(a,'ratio'),mixed);assert.deepEqual(JSON.parse(await form(a)),{fg:'#52766e',bg:'#f9e8c5'});assert.equal(await a.locator('.ratio').textContent(),mixed.toFixed(2)+':1');await a.evaluate(e=>e.value={fg:'url(no)',bg:'#f9e8c5'});assert.equal((await state(a)).fg,'#241912');assert.equal((await eventList(a)).length,3);
},
'margin-diff':async(page,a,b)=>{
 await capture(a);assert.deepEqual(await state(a,'diff'),{prefix:'',removed:'paper',added:'cloth',suffix:' cue'});await a.locator('#before').fill('A <old> Z');await a.locator('#after').fill('A <new> Z');assert.deepEqual(await state(a,'diff'),{prefix:'A <',removed:'old',added:'new',suffix:'> Z'});assert.deepEqual(await state(b),{before:'paper cue',after:'cloth cue'});assert.equal(await a.locator('del').textContent(),'old');assert.equal(await a.locator('ins').textContent(),'new');assert.equal(await a.locator('.paper old,.paper new').count(),0);await activate(page,a.getByRole('button',{name:'Swap versions'}));assert.equal((await state(a,'diff')).removed,'new');assert.deepEqual(JSON.parse(await form(a)),{before:'A <new> Z',after:'A <old> Z'});await a.evaluate(e=>e.value={before:'same',after:'same'});assert.ok(await a.getByRole('button',{name:'Swap versions'}).isDisabled());assert.deepEqual(await state(a,'diff'),{prefix:'same',removed:'',added:'',suffix:''});assert.equal((await eventList(a)).length,3);
}
};
const initial={'aspect-jig':{width:60,height:30,locked:true},'fraction-wheel':[6,8],'tray-assignment':[1,2,3],'snap-rail':{raw:43,step:10},'draw-cabinet':{seed:7,drawn:0},'expression-strip':'2+3*4','contrast-lens':{fg:'#241912',bg:'#f9e8c5'},'margin-diff':{before:'paper cue',after:'cloth cue'}};
try{
 browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_PATH?{executablePath:process.env.CHROMIUM_PATH}:{})});
 for(const width of [930,390,320])for(const reducedMotion of ['no-preference','reduce']){
  const context=await browser.newContext({viewport:{width,height:844},reducedMotion,hasTouch:width!==930});
  const page=await context.newPage(),errors=[],external=[];page.on('pageerror',e=>errors.push(String(e)));page.on('request',r=>{if(!r.url().startsWith(origin)&&!r.url().startsWith('data:'))external.push(r.url())});
  await page.goto(origin+'/index.html');await page.evaluate(tags=>Promise.all(tags.map(t=>customElements.whenDefined(t))),cat.components.map(x=>x.tag));assert.equal(await page.locator('.entry').count(),integrated.implemented);assert.equal(await page.locator('.stats [data-count=implemented]').textContent(),String(integrated.implemented));assert.equal(await page.locator('.stats [data-count=live]').textContent(),String(integrated.live));assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'gallery overflow');await page.evaluate(()=>Promise.all([...document.querySelectorAll('img')].map(i=>i.decode())));
  for(const c of cat.components){const [a,b]=await load(page,c.slug);assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'demo overflow '+c.slug);await scenarios[c.slug](page,a,b);const es=await eventList(a);assert.ok(es.length>0&&es.every(e=>e.bubbles&&e.composed));await page.getByRole('button',{name:'Reset form'}).click();assert.deepEqual(await state(a),initial[c.slug]);assert.equal((await eventList(a)).length,es.length);if(c.slug==='draw-cabinet'){await a.evaluate(e=>{const form=e.closest('form');e.remove();form.prepend(e)});await activate(page,a.getByRole('button',{name:'Draw next cue'}));assert.equal((await state(a)).drawn,1);assert.equal((await eventList(a)).length,es.length+1);await page.getByRole('button',{name:'Reset form'}).click()}if(reducedMotion==='reduce'){const ds=await a.evaluate(e=>[...e.shadowRoot.querySelectorAll('.obj')].map(x=>getComputedStyle(x).transitionDuration));assert.ok(ds.every(v=>v.split(',').every(n=>parseFloat(n)<=.001)),c.slug+' reduced-motion transition')} {await a.evaluate(e=>e.disabled=true);assert.equal(await form(a),null,'disabled form omitted '+c.slug);await a.evaluate(e=>e.disabled=false)}assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'post-state overflow '+c.slug);count++}
  assert.deepEqual(errors,[]);assert.deepEqual(external,[]);await context.close();
 }
 console.log('PASS '+count+' actual native scenarios across 930/390/320 CSS pixels, both motion modes and 6 gallery profiles; zero unexpected external requests/page errors.');
}finally{await browser?.close();server.close()}
