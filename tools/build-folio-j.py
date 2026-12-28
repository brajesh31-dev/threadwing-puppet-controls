"""Generate eight standalone native elements; no dependency imports at runtime."""
from pathlib import Path
import json,base64,html,re,hashlib
ROOT=Path(__file__).resolve().parents[1]
SPECS=[]
def add(slug,title,serial,description,contract,initial,fields,overlay,style,extra,normalize,bind,draw,props,typ):
 SPECS.append(dict(slug=slug,title=title,tag='tw-'+slug,serial=serial,description=description,contract=contract,initial=initial,fields=fields,overlay=overlay,style=style,extra=extra,normalize=normalize,bind=bind,draw=draw,props=props,typ=typ))
add('cord-network','Cord Network','NO.71 • GRAPH CONNECTIVITY',
'Toggle the six possible cords among four rehearsal pegs; real connected groups appear on the board and the brass shuttle follows the number of connected groups.',
'Four fixed nodes A–D, six undirected edges in AB, AC, AD, BC, BD, CD order. Value is a six-bit mask (0–63), ordered connected components are computed by graph traversal. Buttons toggle individual edges by keyboard/touch; no network access.',
21,
'<div class="row" id="edges"><button type="button" id="e0">A–B</button><button type="button" id="e1">A–C</button><button type="button" id="e2">A–D</button><button type="button" id="e3">B–C</button><button type="button" id="e4">B–D</button><button type="button" id="e5">C–D</button></div>',
'<svg class="plot overlay" viewBox="0 0 354 243" preserveAspectRatio="xMidYMid meet" aria-hidden="true" id="graph"></svg>',
'.plot{left:2%;top:4%;width:96%;height:92%;overflow:hidden}.plot line{stroke:#e9c68a;stroke-width:3.4;stroke-linecap:round;filter:drop-shadow(0 1.3px .8px #1f120b)}.plot circle{fill:transparent;stroke:none}.plot circle.knot{fill:#e3b878;stroke:#8b5e2e;stroke-width:1.1}.plot text{fill:#f9dfb0;stroke:#472a16;stroke-width:1.5;paint-order:stroke;font:700 15px Georgia,serif;text-anchor:middle;dominant-baseline:middle}.mechanism{width:22%;height:14%;top:83%;left:var(--x,20%);transform:translateX(-50%);filter:drop-shadow(0 3px 2px #1b110b88)}button[aria-pressed=true]{background:#704832;color:#fff1d6}',
'''get links(){return [[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]].filter((_,i)=>this._s&(1<<i))}get groups(){const todo=new Set([0,1,2,3]),groups=[];while(todo.size){const q=[todo.values().next().value],g=[];todo.delete(q[0]);while(q.length){const x=q.shift();g.push(x);for(const [a,b] of this.links){const n=a===x?b:b===x?a:-1;if(todo.has(n)){todo.delete(n);q.push(n)}}}groups.push(g.sort().map(x=>'ABCD'[x]))}return groups}''',
'''return integer(v,0,63)''',
'''for(let i=0;i<6;i++)this.on('e'+i,'click',()=>this.commit(this._s^(1<<i),'toggle-'+i))''',
'''// The viewBox is the exact 354 × 243 frame crop. SVG meet and the base's contain both center-letterbox it in the same CSS box. Coordinates are the four observed grommet centers in original artwork pixels, not percent-of-stage guesses.
const nodes=[[64,73],[288,73],[64,173],[288,173]],g=this.el('graph'),links=this.links;g.replaceChildren();const svg=(tag,attrs,text)=>{const e=document.createElementNS('http://www.w3.org/2000/svg',tag);for(const [k,v] of Object.entries(attrs))e.setAttribute(k,String(v));if(text)e.textContent=text;g.append(e)};for(const [a,b] of links)svg('line',{x1:nodes[a][0],y1:nodes[a][1],x2:nodes[b][0],y2:nodes[b][1],'data-edge':'ABCD'[a]+'ABCD'[b]});nodes.forEach(([cx,cy],i)=>{const node='ABCD'[i];svg('circle',{cx,cy,r:4.5,'data-node':node,class:links.some(pair=>pair.includes(i))?'knot':''});svg('text',{x:cx+(i%2?23:-23),y:cy,'data-label':node},node)});for(let i=0;i<6;i++)this.el('e'+i).setAttribute('aria-pressed',String(Boolean(this._s&(1<<i))));this.stage.style.setProperty('--x',(18+this.groups.length*14)+'%');this.status.textContent=this.groups.map(x=>x.join('–')).join(' | ')+' • '+this.groups.length+' connected '+(this.groups.length===1?'group':'groups') ''',
'readonly groups:string[][];readonly links:number[][];','export type Value=number;')
add('coin-counter','Coin Counter','NO.72 • EXACT MINIMUM CHANGE',
'Set a fictional token amount and choose available denominations. The brass stack and numbered coin wells show the actual fewest-token exact solution, or no exact change.',
'Amount 0–40, enabled denominations 1, 3, 7, 10; dynamic programming chooses minimum count and prefers larger denominations on ties. This is local educational arithmetic, not currency or a payment. Empty denominations allow only zero.',
{'amount':14,'mask':15},
'<label>Token target<input id="amount" type="number" min="0" max="40"></label><div class="row"><button type="button" id="d0">1</button><button type="button" id="d1">3</button><button type="button" id="d2">7</button><button type="button" id="d3">10</button></div>',
'<div class="wells overlay" id="wells" aria-hidden="true"></div>',
'.wells{left:12%;right:12%;top:27%;height:36%;display:flex;gap:4px;align-items:center;justify-content:space-evenly}.wells b{background:#efcf86;color:#2c1b10;border:2px solid #ab7939;border-radius:50%;font:.75rem system-ui;padding:6px;display:grid;place-items:center;min-width:38px;min-height:38px;box-shadow:0 4px 3px #0006}.mechanism{width:24%;height:36%;left:38%;top:var(--top,53%);transform:scale(var(--size,1))}button[aria-pressed=true]{background:#704832;color:#fff1d6}',
'''get solution(){const ds=[10,7,3,1].filter(d=>this._s.mask&(1<<[1,3,7,10].indexOf(d))),dp=[[]];for(let n=1;n<=this._s.amount;n++){let best=null;for(const d of ds){if(n>=d&&dp[n-d]!==null&&dp[n-d]!==undefined){const c=[d,...dp[n-d]].sort((a,b)=>b-a);if(!best||c.length<best.length||c.length===best.length&&c.some((x,i)=>x!==best[i]&&x>best[i]&&c.slice(0,i).every((z,j)=>z===best[j])))best=c}}dp.push(best)}return dp[this._s.amount]}''',
'''return{amount:integer(v?.amount,0,40),mask:integer(v?.mask,0,15)}''',
'''this.on('amount','input',()=>this.commit({...this._s,amount:this.el('amount').value},'amount'));for(let i=0;i<4;i++)this.on('d'+i,'click',e=>{e.preventDefault();this.commit({...this._s,mask:this._s.mask^(1<<i)},'denomination')})''',
'''setInput(this.el('amount'),this._s.amount);for(let i=0;i<4;i++)this.el('d'+i).setAttribute('aria-pressed',String(Boolean(this._s.mask&(1<<i))));const v=this.solution;this.el('wells').replaceChildren(...[1,3,7,10].map(d=>{const b=document.createElement('b');b.textContent=d+'×'+(v?.filter(x=>x===d).length||0);return b}));this.stage.style.setProperty('--top',(57-Math.min(30,(v?.length||0)*3))+'%');this.stage.style.setProperty('--size',v===null?'.45':'1');this.status.textContent=v===null?'No exact token change':v.length+' tokens: '+(v.join(' + ')||'zero')''',
'readonly solution:number[]|null;','export interface Value {amount:number;mask:number}')
add('weekly-leaf','Weekly Leaf','NO.73 • RECURRING REHEARSAL DAYS',
'Select a local start weekday and recurring weekdays. Six actual next rehearsal offsets appear on the seven-slot calendar and the enamel marker moves to the first selected offset.',
'Start Monday=0 through Sunday=6, weekday bitmask Monday bit0. The next six occurrences include offset zero if selected; offsets from the fictional start, no external calendars or timezone. Empty selection yields no occurrences.',
{'day':2,'mask':21},
'<label>Start weekday<select id="day"><option value="0">Monday</option><option value="1">Tuesday</option><option value="2">Wednesday</option><option value="3">Thursday</option><option value="4">Friday</option><option value="5">Saturday</option><option value="6">Sunday</option></select></label><div class="row"><button type="button" id="w0">Mon</button><button type="button" id="w1">Tue</button><button type="button" id="w2">Wed</button><button type="button" id="w3">Thu</button><button type="button" id="w4">Fri</button><button type="button" id="w5">Sat</button><button type="button" id="w6">Sun</button></div>',
'<div class="week overlay" id="week" aria-hidden="true"></div>',
'.week{left:8%;right:8%;top:24%;height:42%;display:grid;grid-template-columns:repeat(7,1fr);gap:3px;align-items:center}.week span{background:#c7b794;color:#392716;min-width:0;display:grid;place-items:center;height:46%;border:1px solid #6a5133;border-radius:3px;font:700 clamp(.53rem,2vw,.8rem) system-ui}.week .selected{background:#e7ab67;color:#2e170e}.mechanism{width:12%;height:25%;left:var(--x,8%);top:59%;transform:translateX(-50%)}button[aria-pressed=true]{background:#704832;color:#fff1d6}',
'''get offsets(){const a=[];if(!this._s.mask)return a;for(let n=0;a.length<6;n++)if(this._s.mask&(1<<((this._s.day+n)%7)))a.push(n);return a}''',
'''return{day:integer(v?.day,0,6),mask:integer(v?.mask,0,127)}''',
'''this.on('day','change',()=>this.commit({...this._s,day:this.el('day').value},'start'));for(let i=0;i<7;i++)this.on('w'+i,'click',e=>{e.preventDefault();this.commit({...this._s,mask:this._s.mask^(1<<i)},'weekday')})''',
'''setInput(this.el('day'),this._s.day);this.el('week').replaceChildren(...Array.from({length:7},(_,i)=>{const s=document.createElement('span');s.textContent=['M','Tu','W','Th','F','Sa','Su'][i];s.className=this._s.mask&(1<<i)?'selected':'';this.el('w'+i).setAttribute('aria-pressed',String(Boolean(s.className)));return s}));const a=this.offsets;this.stage.style.setProperty('--x',a.length?(14+12*((this._s.day+a[0])%7))+'%':'4%');this.status.textContent=a.length?'Next offsets: '+a.join(', '):'No rehearsal days' ''',
'readonly offsets:number[];','export interface Value {day:number;mask:number}')
add('permutation-rack','Permutation Rack','NO.74 • LEXICOGRAPHIC PERMUTATION',
'Choose an exact rank from 0–23 or increment it; the four physical ticket positions show the corresponding permutation, reconstructed without storing all possible orders.',
'Four unique labels A–D; 0–23 lexicographic factorial-number-system rank. Native number and next/previous buttons share canonical rank. The read-only order is independently generated from rank.',
7,
'<label>Permutation rank<input id="rank" type="number" min="0" max="23"></label><div class="row"><button id="prev" type="button">Previous</button><button id="next" type="button">Next</button></div>',
'<div class="slots overlay" id="slots" aria-hidden="true"></div>',
'.slots{left:15%;right:15%;top:29%;height:48%;display:grid;grid-template-columns:repeat(4,1fr);gap:5px;align-items:center}.slots span{background:linear-gradient(#f1d8a0,#ad8648);color:#342312;border:2px solid #634525;border-radius:4px;height:53%;display:grid;place-items:center;font:700 1.2rem Georgia;box-shadow:0 3px 5px #0008}.mechanism{width:16%;height:35%;top:var(--y,43%);left:var(--x,20%);transform:translateX(-50%)}',
'''get order(){let n=this._s;const pool=['A','B','C','D'],out=[];for(const f of [6,2,1,1]){const i=Math.floor(n/f);out.push(pool.splice(i,1)[0]);n%=f}return out}''',
'''return integer(v,0,23)''',
'''this.on('rank','input',()=>this.commit(this.el('rank').value,'rank'));this.on('prev','click',()=>this.commit(this._s-1,'previous'));this.on('next','click',()=>this.commit(this._s+1,'next'))''',
'''setInput(this.el('rank'),this._s);const order=this.order;this.el('slots').replaceChildren(...order.map(x=>{const s=document.createElement('span');s.textContent=x;return s}));this.stage.style.setProperty('--x',(22+18*order.indexOf('A'))+'%');this.stage.style.setProperty('--y',(49-(this._s%3)*6)+'%');this.el('prev').disabled=this.disabled||this._s===0;this.el('next').disabled=this.disabled||this._s===23;this.status.textContent='Rank '+this._s+' • '+order.join(' → ')''',
'readonly order:string[];','export type Value=number;')
add('domino-jig','Domino Jig','NO.75 • DOMINO PLACEMENT',
'Seat actual two-cell pieces on a four-by-four board. Overlap and outside placements are rejected; the ivory tile slides to the current candidate and valid placed tiles keep their exact two cells.',
'Board 4×4, value placements {cell:0–15,vertical:boolean} ordered; normalize drops colliding or out-of-bounds pieces. Set candidate by cell select and orientation. Place/remove last; complete means all 16 cells occupied. Candidate is local view state, not form value.',
[],
'<div class="row"><label>Start cell<select id="cell"></select></label><label>Direction<select id="dir"><option value="0">Across</option><option value="1">Down</option></select></label></div><div class="row"><button id="place" type="button">Seat tile</button><button id="undo" type="button">Remove last</button></div>',
'<div class="board overlay" id="board" aria-hidden="true"></div>',
'.board{left:27%;width:46%;height:74%;top:12%;display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(4,1fr);gap:2px;background:#39281a;border:2px solid #ae844d;padding:3px}.board i{background:#806045;border:1px inset #a68b63;border-radius:3px;display:grid;place-items:center;color:#2e2017;font:700 .72rem system-ui}.board i.filled{background:#e4c58d}.board i.candidate{outline:2px solid #eebf68;outline-offset:-3px}.mechanism{width:11.5%;height:37%;left:var(--x,38.5%);top:var(--y,21.25%);transform:translate(-50%,-50%) rotate(var(--rotation,90deg));opacity:var(--opacity,.8)}',
'''_cell=0;_vertical=false;resetValue(){this._cell=0;this._vertical=false;this.value=[]}pair(p){const a=p.cell,b=p.vertical?a+4:a+1;return b<16&&(p.vertical||a%4!==3)?[a,b]:[]}get occupied(){return this._s.flatMap(p=>this.pair(p)).sort((a,b)=>a-b)}get canPlace(){const pair=this.pair({cell:this._cell,vertical:this._vertical});return pair.length===2&&pair.every(x=>!this.occupied.includes(x))}''',
'''const out=[],seen=new Set;for(const x of Array.isArray(v)?v.slice(0,16):[]){const p={cell:integer(x?.cell,0,15),vertical:Boolean(x?.vertical)},a=this.pair(p);if(a.length===2&&a.every(c=>!seen.has(c))){out.push(p);a.forEach(c=>seen.add(c))}}return out''',
'''const el=this.el('cell');if(!el.options.length)for(let i=0;i<16;i++){const o=document.createElement('option');o.value=String(i);o.textContent='Row '+(Math.floor(i/4)+1)+', column '+(i%4+1);el.append(o)}this.on('cell','change',()=>{this._cell=Number(el.value);this.render()});this.on('dir','change',()=>{this._vertical=this.el('dir').value==='1';this.render()});this.on('place','click',()=>{if(this.canPlace)this.commit([...this._s,{cell:this._cell,vertical:this._vertical}],'place')});this.on('undo','click',()=>this.commit(this._s.slice(0,-1),'remove'))''',
'''setInput(this.el('cell'),this._cell);setInput(this.el('dir'),Number(this._vertical));const cand=this.pair({cell:this._cell,vertical:this._vertical});this.el('board').replaceChildren(...Array.from({length:16},(_,i)=>{const x=document.createElement('i'),p=this._s.findIndex(v=>this.pair(v).includes(i));if(p>=0){x.classList.add('filled');x.textContent=String(p+1)}if(cand.includes(i))x.classList.add('candidate');return x}));this.stage.style.setProperty('--x',(27+(this._cell%4+(this._vertical?.5:1))*11.5)+'%');this.stage.style.setProperty('--y',(12+(Math.floor(this._cell/4)+(this._vertical?1:.5))*18.5)+'%');this.stage.style.setProperty('--rotation',this._vertical?'0deg':'90deg');this.stage.style.setProperty('--opacity',this.canPlace?'.9':'.35');this.el('place').disabled=this.disabled||!this.canPlace;this.el('undo').disabled=this.disabled||!this._s.length;this.status.textContent=this.occupied.length+'/16 cells • '+(this.occupied.length===16?'Complete':this.canPlace?'Candidate fits':'Candidate blocked')''',
'readonly occupied:number[];readonly canPlace:boolean;','export interface Placement {cell:number;vertical:boolean} export type Value=Placement[];')
add('automaton-gate','Automaton Gate','NO.76 • FINITE-STATE REHEARSAL',
'Enter a real sequence of A/B rehearsal cues. The puppet traverses the three-stage carved gate based on the deterministic automaton that recognizes the suffix ABA.',
'Uppercase A/B only, maximum 24 accepted characters. Four states 0,1,2,3 track longest suffix matching prefix of ABA; state3 is accepting. Native textarea, buttons append, clear. Invalid characters are normalized away; no code evaluation.',
'AB',
'<label>Rehearsal A/B sequence<input id="sequence" type="text" autocomplete="off" spellcheck="false"></label><div class="row"><button id="a" type="button">Append A</button><button id="b" type="button">Append B</button><button id="clear" type="button">Clear</button></div>',
'<div class="gates overlay" id="gates" aria-hidden="true"></div>',
'.gates{left:10%;right:10%;top:22%;height:38%;display:grid;grid-template-columns:repeat(4,1fr);gap:4px;align-items:center}.gates span{display:grid;place-items:center;background:#6e4b2d;color:#fff3d6;border:1px solid #ac8050;border-radius:25% 25% 5% 5%;height:65%;font:700 .7rem system-ui}.gates .active{background:#ecc480;color:#302013;box-shadow:0 0 14px #f0bc6a}.mechanism{left:var(--x,10%);width:17%;height:40%;top:50%;transform:translateX(-50%) rotate(var(--turn,0deg))}',
'''get trace(){const table=[[1,0],[1,2],[3,0],[1,2]],r=[0];for(const c of this._s)r.push(table[r.at(-1)][c==='A'?0:1]);return r}get accepted(){return this.trace.at(-1)===3}''',
'''return String(v??'').toUpperCase().replace(/[^AB]/g,'').slice(0,24)''',
'''this.on('sequence','input',()=>this.commit(this.el('sequence').value,'edit'));for(const c of ['a','b'])this.on(c,'click',()=>this.commit(this._s+c.toUpperCase(),'append'));this.on('clear','click',()=>this.commit('','clear'))''',
'''setInput(this.el('sequence'),this._s);const t=this.trace,s=t.at(-1);this.el('gates').replaceChildren(...['Start','A','AB','ABA'].map((v,i)=>{const x=document.createElement('span');x.textContent=v;x.className=i===s?'active':'';return x}));this.stage.style.setProperty('--x',(20+20*s)+'%');this.stage.style.setProperty('--turn',s===3?'10deg':'0deg');for(const k of ['a','b'])this.el(k).disabled=this.disabled||this._s.length>=24;this.el('clear').disabled=this.disabled||!this._s;this.status.textContent='State '+s+' • '+(this.accepted?'Accept: ends in ABA':'Not accepted')+' • Trace '+t.join('→')''',
'readonly trace:number[];readonly accepted:boolean;','export type Value=string;')
add('parcel-nest','Parcel Nest','NO.77 • FIRST-FIT PACKING',
'Choose actual wooden parcel sizes and pack them into fixed ten-unit crates. Each parcel appears in its real first-fit crate, opening a new crate only when necessary.',
'At most eight integer parcel sizes 1–10, in insertion order. First-fit (not optimal) scans existing crates in order for sufficient remaining capacity. Add, remove last, clear; derived bins preserve insertion order.',
[6,4,7,2],
'<div class="row"><label>Parcel size<input id="size" type="number" min="1" max="10" value="3"></label><button id="add" type="button">Pack parcel</button></div><div class="row"><button id="undo" type="button">Remove last</button><button id="clear" type="button">Clear crates</button></div>',
'<div class="crates overlay" id="bins" aria-hidden="true"></div>',
'.crates{left:10%;right:10%;top:14%;height:66%;display:grid;grid-template-columns:repeat(2,1fr);gap:4px;align-content:start}.crate{display:flex;height:26px;gap:1px;min-width:0;background:#352419;border:1px solid #bd9556;padding:2px;border-radius:3px}.crate b{background:linear-gradient(#d69c57,#b4793b);border:1px solid #805226;color:#261910;border-radius:2px;min-width:0;overflow:hidden;text-align:center;font:700 .63rem system-ui;box-shadow:inset 0 1px #f7d39b}.mechanism{width:20%;height:26%;left:var(--x,10%);top:73%;transform:translateX(-50%)}',
'''get bins(){const bins=[];for(const size of this._s){let b=bins.find(x=>x.reduce((a,c)=>a+c,0)+size<=10);if(!b){b=[];bins.push(b)}b.push(size)}return bins}''',
'''return (Array.isArray(v)?v:[]).slice(0,8).map(x=>integer(x,1,10))''',
'''this.on('add','click',()=>{if(this._s.length<8)this.commit([...this._s,integer(this.el('size').value,1,10)],'pack')});this.on('undo','click',()=>this.commit(this._s.slice(0,-1),'remove'));this.on('clear','click',()=>this.commit([],'clear'))''',
'''const bins=this.bins;this.el('bins').replaceChildren(...bins.map(arr=>{const d=document.createElement('div');d.className='crate';for(const n of arr){const x=document.createElement('b');x.style.width=n*10+'%';x.textContent=String(n);d.append(x)}return d}));this.stage.style.setProperty('--x',(12+Math.min(72,bins.length*9))+'%');this.el('add').disabled=this.disabled||this._s.length>=8;for(const k of ['undo','clear'])this.el(k).disabled=this.disabled||!this._s.length;this.status.textContent=bins.length+' crates • '+bins.map(x=>x.reduce((a,b)=>a+b,0)+'/10').join(', ')''',
'readonly bins:number[][];','export type Value=number[];')
add('gear-coupler','Gear Coupler','NO.78 • GEAR RATIO AND PHASE',
'Set both tooth counts and handwheel position; a separate pair of brass gear images rotates in opposing directions and the actual ideal gear ratio and driven phase update.',
'Driver and driven tooth counts 12–60; driver angle 0–359 degrees. Ideal external gear ratio driver/driven; driven angle is negative driver angle times ratio modulo 360. Educational phase model, not mechanical clearance or physical gear design.',
{'driver':24,'driven':36,'angle':90},
'<div class="row"><label>Driver teeth<input id="driver" type="number" min="12" max="60"></label><label>Driven teeth<input id="driven" type="number" min="12" max="60"></label></div><label>Handwheel angle<input id="angle" type="range" min="0" max="359"></label>',
'<img class="other overlay" id="other" alt=""><div class="dialoverlay overlay" id="read" aria-hidden="true"></div>',
'.mechanism,.other{width:35%;height:52%;top:19%;object-fit:contain;pointer-events:none;filter:drop-shadow(0 4px 4px #0009);transition:transform .22s ease}.mechanism{left:15%;transform:rotate(var(--a,0deg))}.other{left:50%;transform:rotate(var(--b,0deg));z-index:6}.dialoverlay{bottom:9%;left:20%;right:20%;text-align:center;color:#fff2d7;background:#37251ad9;border-radius:5px;padding:4px;font:.75rem system-ui}',
'''get ratio(){return this._s.driver/this._s.driven}get drivenAngle(){return ((-this._s.angle*this.ratio)%360+360)%360}''',
'''return{driver:integer(v?.driver,12,60),driven:integer(v?.driven,12,60),angle:integer(v?.angle,0,359)}''',
'''this.el('other').src=this.shadowRoot.querySelector('.mechanism').src;for(const k of ['driver','driven','angle'])this.on(k,'input',()=>this.commit({...this._s,[k]:this.el(k).value},k))''',
'''for(const k of ['driver','driven','angle'])setInput(this.el(k),this._s[k]);this.stage.style.setProperty('--a',this._s.angle+'deg');this.stage.style.setProperty('--b',(-this._s.angle*this.ratio)+'deg');this.el('read').textContent=this._s.angle+'° ↔ '+this.drivenAngle.toFixed(1)+'°';this.status.textContent='Ideal ratio '+this.ratio.toFixed(3)+' • driven phase '+this.drivenAngle.toFixed(1)+'°; illustration not tooth-for-tooth' ''',
'readonly ratio:number;readonly drivenAngle:number;','export interface Value {driver:number;driven:number;angle:number}')

CSS=''' :host{display:block;min-width:0;max-width:100%;color:#372715;font-family:Georgia,serif;--line:#c9ab79}*{box-sizing:border-box}article{min-width:0;padding:clamp(10px,3vw,18px);border:1px solid #bba17a;border-radius:15px;background:linear-gradient(125deg,#f9efd8,#eee0c6);box-shadow:0 5px 15px #5c3d221b}h2{font-size:clamp(1.05rem,3vw,1.35rem);margin:0 0 .28rem}.serial{font:700 .63rem system-ui;letter-spacing:.14em;color:#875e35}.stage{width:100%;height:clamp(178px,48vw,258px);position:relative;isolation:isolate;overflow:hidden;border-radius:10px;background:radial-gradient(ellipse at 50% 36%,#705139,#34251c 75%);border:1px solid #573b27;box-shadow:inset 0 2px 7px #000a;margin:9px 0 12px}.base{position:absolute;z-index:1;width:96%;height:92%;left:2%;top:4%;object-fit:contain;pointer-events:none;filter:drop-shadow(0 5px 6px #000a)}.overlay{position:absolute;z-index:4}.mechanism{position:absolute;z-index:6;object-fit:contain;pointer-events:none;transition:transform .22s ease,left .22s ease,top .22s ease}.fields{display:grid;gap:7px;min-width:0}.row{display:flex;align-items:end;flex-wrap:wrap;gap:8px;min-width:0}.row label{flex:1;min-width:90px}.row button{flex:1}label{display:grid;gap:4px;font:700 .76rem system-ui;color:#503b25;min-width:0}button,input,select,textarea{font:inherit;color:#302417;min-width:0;max-width:100%;font-family:system-ui}input,select,textarea{background:#fcf5e4;border:1px solid #bfa67d;border-radius:6px;min-height:34px;padding:5px 8px;font-size:.85rem;width:100%}textarea{resize:vertical}input[type=range]{padding:0;min-height:30px;accent-color:#996c36}button{min-height:40px;padding:6px 10px;border-radius:6px;border:1px solid #927044;background:linear-gradient(#ead7ad,#ccaf78);font-size:.77rem;font-weight:700;box-shadow:inset 0 1px #fff8;color:#332614;cursor:pointer}button:active{transform:translateY(1px)}button:disabled,input:disabled,select:disabled,textarea:disabled{opacity:.55;cursor:not-allowed}button:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible{outline:3px solid #873f2e;outline-offset:2px}#status{display:block;min-height:1.3rem;padding-top:8px;color:#66431d;font:700 .78rem system-ui;overflow-wrap:anywhere}[aria-invalid=true]{border-color:#a82119}@media(prefers-reduced-motion:reduce){*,*::before,*::after{transition-duration:0.001ms!important;animation-duration:0.001ms!important}}'''
BASE='''const clone=v=>structuredClone(v);
const integer=(v,min,max)=>Math.max(min,Math.min(max,Number.isFinite(Number(v))?Math.trunc(Number(v)):min));
const setInput=(el,v)=>{if(el.value!==String(v))el.value=String(v)};
const INITIAL=__INITIAL__;
const template=__TEMPLATE__;
export class __CLASS__ extends HTMLElement{
 static formAssociated=true;static observedAttributes=['disabled','value'];
 constructor(){super();this.internals=this.attachInternals();this.attachShadow({mode:'open'}).innerHTML=template;this._s=clone(INITIAL);this._disabled=false;this._abort=null;this.stage=this.shadowRoot.querySelector('.stage');this.status=this.el('status');}
 el(id){return this.shadowRoot.getElementById(id)}
 on(id,type,fn){this.el(id).addEventListener(type,e=>{if(!this.disabled)fn(e)},{signal:this._abort.signal})}
 connectedCallback(){if(this._abort)return;this._abort=new AbortController;this.bind();for(const type of ['input','change'])this.shadowRoot.addEventListener(type,e=>e.stopPropagation(),{signal:this._abort.signal});this.render()}
 disconnectedCallback(){this.beforeDisconnect?.();this._abort?.abort();this._abort=null}
 attributeChangedCallback(n,o,v){if(o===v)return;if(n==='value'){try{this.value=JSON.parse(v)}catch{this.value=clone(INITIAL)}}else this.render()}
 get disabled(){return this.hasAttribute('disabled')||this._disabled}
 set disabled(v){this.toggleAttribute('disabled',Boolean(v))}
 formDisabledCallback(v){this._disabled=v;this.render()}
 get form(){return this.internals.form}get validity(){return this.internals.validity}get validationMessage(){return this.internals.validationMessage}get willValidate(){return this.internals.willValidate}checkValidity(){return this.internals.checkValidity()}reportValidity(){return this.internals.reportValidity()}
 formResetCallback(){if(this.resetValue)this.resetValue();else{this._draft=null;this._released='';this.value=clone(INITIAL)}}
 formStateRestoreCallback(v){if(typeof v==='string'){try{this.value=JSON.parse(v)}catch{this.value=clone(INITIAL)}}}
 __VALUE__
 commit(v,action){if(this.disabled)return;const previous=this.value;this.value=v;const next=this.value;if(JSON.stringify(previous)!==JSON.stringify(next)){this.dispatchEvent(new Event('input',{bubbles:true,composed:true}));this.dispatchEvent(new Event('change',{bubbles:true,composed:true}));this.dispatchEvent(new CustomEvent('threadwing-change',{bubbles:true,composed:true,detail:{previous,value:next,action}}))}}
 normalize(v){__NORMALIZE__}
 bind(){__BIND__}
 render(){if(!this.internals||!this.stage)return;for(const e of this.shadowRoot.querySelectorAll('button,input,textarea,select'))e.disabled=this.disabled;__DRAW__;this.internals.setFormValue(this.disabled?null:JSON.stringify(this.value))}
 __EXTRA__
}
customElements.define(__TAG__,__CLASS__);
'''
catalog=[]
for s in SPECS:
 folder=ROOT/'controls'/s['slug'];folder.mkdir(parents=True,exist_ok=True)
 urls=[]
 for kind in ['frame','mechanism']:
  data=(ROOT/'art/layers-j'/f"{s['slug']}-{kind}.webp").read_bytes();urls.append('data:image/webp;base64,'+base64.b64encode(data).decode())
 tmpl=f'<style>{CSS}{s["style"]}</style><article part="control"><div class="serial">{s["serial"]}</div><h2><slot name="label">{s["title"]}</slot></h2><div class="stage" part="stage"><img class="base" alt="" src="{urls[0]}">{s["overlay"]}<img class="mechanism" part="mechanism" alt="" src="{urls[1]}"></div><div class="fields" part="fields">{s["fields"]}</div><output id="status" part="status" role="status" aria-live="polite"></output></article>'
 cls='Tw'+''.join(x.capitalize() for x in s['slug'].split('-'))
 value='' if s['slug']=='lap-spool' else '''get value(){return clone(this._s)}set value(v){this._s=this.normalize(v);this.render()}'''
 # draft fields are reset when programmatically assigned, but retain draft during invalid reverse input
 if s['slug']=='run-ribbon':value='''get value(){return clone(this._s)}set value(v){this._s=this.normalize(v);this._draft=null;this.render()}'''
 if s['slug']=='priority-dispenser':value='''get value(){return clone(this._s)}set value(v){this._s=this.normalize(v);this.render()}'''
 code=BASE
 for k,v in {'__INITIAL__':json.dumps(s['initial'],ensure_ascii=False),'__TEMPLATE__':json.dumps(tmpl,ensure_ascii=False),'__CLASS__':cls,'__NORMALIZE__':s['normalize'],'__BIND__':s['bind'],'__DRAW__':s['draw'],'__EXTRA__':s['extra'],'__VALUE__':value,'__TAG__':json.dumps(s['tag'])}.items():code=code.replace(k,v)
 (folder/'index.js').write_text(code+'\n')
 types=f'''{s["typ"]}
export interface ChangeDetail {{value:Value;previous:Value;action:string}}
export declare class {cls} extends HTMLElement {{
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;{s["props"]}
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:{cls},event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:{cls},event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}}
declare global {{ interface HTMLElementTagNameMap {{ "{s['tag']}":{cls} }} }}
'''
 (folder/'index.d.ts').write_text(types)
 ver=hashlib.sha256((folder/'index.js').read_bytes()).hexdigest()[:12]
 (folder/'demo.html').write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{s["title"]} — Threadwing</title><style>body{{margin:auto;max-width:58rem;padding:20px;background:#eee1ca;color:#443428;font-family:Georgia,serif}}form{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,19rem),1fr));gap:24px}}a{{color:#784830}}button{{padding:10px}}</style><a href="../../index.html">← Workshop folio J</a><h1>{s["title"]}</h1><p>{html.escape(s["description"])}</p><form><{s["tag"]} name="choice"></{s["tag"]}><{s["tag"]} name="companion"></{s["tag"]}><button type="reset">Reset form</button></form><script type="module" src="./index.js?v={ver}"></script></html>')
 (folder/'package.json').write_text(json.dumps({'name':'@brajesh31-dev/threadwing-'+s['slug'],'version':'0.0.0-preview','private':True,'type':'module','exports':{'.':{'types':'./index.d.ts','import':'./index.js'}},'files':['index.js','index.d.ts','README.md','NOTICE.md']},indent=2)+'\n')
 (folder/'README.md').write_text(f'''# {s["title"]}

{s["description"]}

## Contract

{s["contract"]}

Initial value: `{json.dumps(s["initial"],ensure_ascii=False)}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<{s['tag']} name="choice"><span slot="label">{s["title"]}</span></{s['tag']}>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio J contracts](../../docs/folio-j/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
''')
 if s['slug']=='cord-network':
  with (folder/'README.md').open('a') as f:f.write('\n## Material registration\n\nThe independently painted walnut board is exactly 354 × 243 pixels. The SVG native coordinate plane shares its centered contain-fit box. Cord endpoints are registered to the four actual brass grommet centers (64, 73), (288, 73), (64, 173), (288, 173), while small thread knots sit inside occupied holes and etched labels sit to the outer side. Empty holes remain visibly inactive. The shuttle travels below the lower pegs so it never obscures the graph. Browser verification compares the decoded artwork and actual endpoint/label hit geometry at each test viewport.\n')
 (folder/'NOTICE.md').write_text('Original native code and independently generated transparent alpha artwork for Threadwing Folio J. New original Folio J source. No third-party image, character, music or external data. No code or artwork license grant/public package asserted.\n')
 catalog.append({'slug':s['slug'],'tag':s['tag'],'title':s['title'],'serial':s['serial'],'description':s['description'],'keys':[s['slug']+'-frame',s['slug']+'-mechanism'],'example':f'<{s["tag"]} name="choice"></{s["tag"]}>','api':s['contract'],'versionKey':ver})
(ROOT/'catalog-expansion-j.json').write_text(json.dumps({'target':219,'priorLive':70,'expansionImplemented':8,'expansionLive':0,'components':catalog},indent=2,ensure_ascii=False)+'\n')
print('generated',len(catalog),'standalone native modules')
