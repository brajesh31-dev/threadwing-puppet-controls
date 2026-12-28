"""Generate eight standalone native elements; no dependency imports at runtime."""
from pathlib import Path
import json,base64,html,re,hashlib
ROOT=Path(__file__).resolve().parents[1]
SPECS=[]
def add(slug,title,serial,description,contract,initial,fields,overlay,style,extra,normalize,bind,draw,props,typ):
 SPECS.append(dict(slug=slug,title=title,tag='tw-'+slug,serial=serial,description=description,contract=contract,initial=initial,fields=fields,overlay=overlay,style=style,extra=extra,normalize=normalize,bind=bind,draw=draw,props=props,typ=typ))
add('priority-dispenser','Priority Dispenser','NO.63 • STABLE HIGH-FIRST QUEUE',
'Place original local prop tickets in a real stable priority queue. The carved rack presents highest-first order and its brass dispenser releases that exact ticket.',
'At most six synthetic tickets with labels in a fixed local vocabulary, priorities 1–5 and immutable increasing IDs. An enqueue adds a ticket; highest priority is dequeued first, FIFO among equal priorities. Host assignment is normalized; form serializes queue and next ID. No external jobs.',
{'queue':[{'id':1,'label':'Mask','priority':3},{'id':2,'label':'Cord','priority':1}],'nextId':3},
'<div class="row"><label>Prop ticket<select id="label"><option>Mask</option><option>Cord</option><option>Bell</option><option>Paper</option><option>Pin</option></select></label><label>Priority<input id="p" type="number" min="1" max="5" value="3"></label></div><div class="row"><button id="add" type="button">Enqueue ticket</button><button id="take" type="button">Dequeue highest</button></div>',
'<div class="queue overlay" id="queue" aria-hidden="true"></div><div class="receiver overlay" id="released" aria-hidden="true"></div>',
'.queue{position:absolute;top:19%;left:16%;width:68%;height:57%;display:grid;grid-template-rows:repeat(3,1fr);grid-auto-flow:column;grid-auto-columns:1fr;gap:5px;padding:1px 6px}.ticket{display:flex;align-items:center;justify-content:space-between;gap:3px;background:linear-gradient(110deg,#e5c88f,#c0a16d);border:1px solid #9f7846;border-radius:6px;color:#20170d;font:700 .72rem system-ui;padding:2px 7px;box-shadow:inset 0 1px #fff9,0 2px 4px #0008;min-width:0}.ticket span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.receiver{left:28%;right:28%;bottom:5%;min-height:14px;text-align:center;color:#fff3d6;background:#251a13;border-radius:10px;font-size:.75rem}.mechanism{width:21%;height:25%;left:72%;top:66%;transform:translateX(var(--travel,0));filter:drop-shadow(0 4px 4px #0009)}',
'''_released=''; get ordered(){return this._s.queue.slice().sort((a,b)=>b.priority-a.priority||a.id-b.id).map(x=>({...x}))}''',
'''const queue=[]; const seen=new Set();for(const x of Array.isArray(v?.queue)?v.queue:[]){if(queue.length===6)break;const id=integer(x?.id,1,999999);if(seen.has(id))continue;seen.add(id);queue.push({id,label:['Mask','Cord','Bell','Paper','Pin'].includes(x?.label)?x.label:'Mask',priority:integer(x?.priority,1,5)})}return{queue,nextId:Math.max(integer(v?.nextId,1,1000000),1,...queue.map(x=>x.id+1))}''',
'''this.on('add','click',()=>{if(this._s.queue.length>=6||this._s.nextId>=1000000)return;const q=this.value; q.queue.push({id:q.nextId++,label:this.el('label').value,priority:integer(this.el('p').value,1,5)});this._released='';this.commit(q,'enqueue')});this.on('take','click',()=>{const first=this.ordered[0];if(!first)return;this._released=first.label;const q=this.value;q.queue=q.queue.filter(x=>x.id!==first.id);this.commit(q,'dequeue')})''',
'''const q=this.ordered;this.el('queue').replaceChildren(...q.map(item=>{const x=document.createElement('div');x.className='ticket';const l=document.createElement('span');l.textContent=item.label;const p=document.createElement('b');p.textContent=item.priority;x.append(l,p);return x}));this.el('released').textContent=this._released?'Released '+this._released:'Ready';this.stage.style.setProperty('--travel',this._released?'-32%':'0%');this.el('add').disabled=this.disabled||q.length===6||this._s.nextId>=1000000;this.el('take').disabled=this.disabled||!q.length;this.status.textContent=q.length+' queued • '+(q[0]?'Next '+q[0].label+' (P'+q[0].priority+')':'empty')''',
'readonly ordered: readonly Ticket[];','export interface Ticket {id:number; label:string; priority:number}\nexport interface Value {queue:Ticket[];nextId:number}')
add('run-ribbon','Run Ribbon','NO.64 • REVERSIBLE RUNS',
'Encode real consecutive Unicode code-point runs into a compact list, then reverse a valid structured run list into the original string. The red thread spool follows actual run count.',
'Source capped 64 Unicode code points. Runs are [single code point,count] pairs. Decoder accepts JSON array, positive counts and total <=64; invalid text retained as a draft without changing committed source. Lossless including spaces and emoji.',
{'source':'AAABBBCCDAA'},
'<label>Source text<input id="source" type="text" autocomplete="off"></label><label>Run list (JSON)<textarea id="encoded" rows="2" spellcheck="false"></textarea></label><button type="button" id="decode">Decode run list</button>',
'<div class="runlist overlay" id="runs" aria-hidden="true"></div>',
'.runlist{left:20%;right:20%;top:28%;height:35%;display:flex;gap:4px;align-content:flex-start;align-items:center;flex-wrap:wrap;overflow:auto;padding:4px;color:#34220f;background:#ead8acdb;border:1px solid #a68a62;border-radius:6px}.run{background:#725036;color:#fff5db;padding:3px 5px;border-radius:4px;font:.72rem ui-monospace,monospace}.mechanism{height:39%;width:23%;left:72%;top:57%;transform:rotate(var(--angle,0deg));transform-origin:50% 50%;filter:drop-shadow(0 4px 4px #0008)}',
'''_draft=null;get runs(){const out=[];for(const c of this._s.source){const last=out.at(-1);if(last?.[0]===c)last[1]++;else out.push([c,1])}return out}''',
'''return{source:[...String(v?.source??'')].slice(0,64).join('')}''',
'''this.on('source','input',()=>{this._draft=null;this.commit({source:this.el('source').value},'encode')});this.on('encoded','input',()=>{this._draft=this.el('encoded').value;this.el('encoded').setAttribute('aria-invalid','false')});this.on('decode','click',()=>{let out='';try{const a=JSON.parse(this.el('encoded').value);if(!Array.isArray(a)||a.length>64)throw Error();for(const r of a){if(!Array.isArray(r)||r.length!==2||typeof r[0]!=='string'||[...r[0]].length!==1||!Number.isInteger(r[1])||r[1]<1||r[1]>64||[...out].length+r[1]>64)throw Error();out+=r[0].repeat(r[1])}}catch{this.el('encoded').setAttribute('aria-invalid','true');this.status.textContent='Invalid run list; committed source unchanged';return}this._draft=null;this.el('encoded').setAttribute('aria-invalid','false');this.commit({source:out},'decode')})''',
'''setInput(this.el('source'),this._s.source);setInput(this.el('encoded'),this._draft??JSON.stringify(this.runs));if(this._draft===null)this.el('encoded').setAttribute('aria-invalid','false');this.el('runs').replaceChildren(...this.runs.map(([c,n])=>{const el=document.createElement('span');el.className='run';el.textContent=(c===' '?'␠':c)+' ×'+n;return el}));this.stage.style.setProperty('--angle',this.runs.length*38+'deg');this.status.textContent=[...this._s.source].length+' code points • '+this.runs.length+' runs' ''',
'readonly runs: ReadonlyArray<readonly [string,number]>;','export interface Value {source:string}')
add('check-punch','Check Punch','NO.65 • SYNTHETIC MOD-10',
'Calculate a simple educational weighted check digit and validate six local fictional digits. The brass punch confirms or retracts based on actual native form validity.',
'First five ASCII digits use weights [1,3,1,3,1]. Expected check digit=(10−weighted sum mod 10) mod 10. Exactly six ASCII digits required. Educational model, not identity, authentication, banking, card or credential validation.',
{'digits':'123457'},
'<label>Fictional six digits<input id="digits" type="text" inputmode="numeric" maxlength="6" autocomplete="off" aria-describedby="status"></label><button id="complete" type="button">Append check digit</button>',
'<div class="check overlay" id="proof" aria-hidden="true"></div>',
'.check{position:absolute;left:23%;right:23%;top:33%;min-height:23%;display:grid;place-items:center;gap:3px;color:#3a2110;background:#f1dfb8dc;font:700 1.12rem ui-monospace,monospace;letter-spacing:.15em;border-radius:4px;padding:3px;text-align:center}.mechanism{width:22%;height:49%;left:66%;top:8%;transform:translateY(var(--drop,0));filter:drop-shadow(0 5px 5px #0009)}',
'''get expected(){const a=this._s.digits.slice(0,5);return /^\\d{5}$/.test(a)?(10-[...a].reduce((t,c,i)=>t+Number(c)*[1,3,1,3,1][i],0)%10)%10:null} get valid(){return /^\\d{6}$/.test(this._s.digits)&&Number(this._s.digits[5])===this.expected}''',
'''return{digits:String(v?.digits??'').slice(0,6)}''',
'''this.on('digits','input',()=>this.commit({digits:this.el('digits').value},'edit'));this.on('complete','click',()=>{if(this.expected!==null)this.commit({digits:this._s.digits.slice(0,5)+this.expected},'append-digit')})''',
'''setInput(this.el('digits'),this._s.digits);this.el('proof').textContent=this._s.digits||'—';this.el('digits').setAttribute('aria-invalid',String(!this.valid));this.internals.setValidity(this.valid?{}:{customError:true},this.valid?'':'Enter five fictional digits and their matching check digit.',this.el('digits'));this.stage.style.setProperty('--drop',this.valid?'55%':'0%');this.el('complete').disabled=this.disabled||this.expected===null||this.valid;this.status.textContent=this.valid?'Valid synthetic check digit '+this.expected:'Expected '+(this.expected??'five digits first') ''',
'readonly expected:number|null;readonly valid:boolean;','export interface Value {digits:string}')
add('lap-spool','Lap Spool','NO.66 • MONOTONIC LAPS',
'Run a genuine local monotonic stopwatch, pause/resume, and record up to eight cumulative lap splits. The independent brass needle rotates with measured elapsed seconds.',
'Elapsed milliseconds derived from performance.now, no wall-clock dependence. Starts with zero, pause snapshots, resume uses new monotonic epoch. Lap is an explicit cumulative snapshot; eight maximum. Reset stops. Form JSON local elapsedMs/laps/running. No scientific precision or actual timing claim.',
{'elapsedMs':0,'laps':[],'running':False},
'<div class="row"><button id="toggle" type="button">Start stopwatch</button><button id="lap" type="button">Record lap</button><button id="zero" type="button">Reset stopwatch</button></div><ol id="laplog" class="laplog" aria-label="Cumulative lap splits"></ol>',
'<div class="clockread overlay" id="clock" aria-hidden="true"></div>',
'.base{object-fit:contain;height:87%;top:7%}.clockread{left:37%;right:37%;bottom:15%;color:#2c1b11;background:#f0dfb3d9;padding:2px;text-align:center;font:700 .85rem ui-monospace,monospace;border-radius:4px}.mechanism{width:8%;height:30%;left:46%;top:48%;transform:rotate(var(--angle,180deg));transform-origin:50% 5%;filter:drop-shadow(1px 2px 2px #0009)}.laplog{max-height:4.5rem;overflow:auto;margin:4px 0 0;padding-left:1.5rem;font:.73rem system-ui}',
'''_epoch=null;_timer=null;get elapsed(){return Math.min(86400000,Math.round(this._s.elapsedMs+(this._s.running&&this._epoch!==null?performance.now()-this._epoch:0)))}get value(){return{elapsedMs:this.elapsed,laps:[...this._s.laps],running:this._s.running}}set value(v){this._s=this.normalize(v);this._epoch=this._s.running?performance.now():null;this.syncTicker();this.render()}syncTicker(){if(this._timer!==null){clearInterval(this._timer);this._timer=null}if(this._s.running&&this.isConnected)this._timer=setInterval(()=>this.render(),40)}afterConnect(){this.syncTicker()}beforeDisconnect(){if(this._s.running)this._s={...this._s,elapsedMs:this.elapsed,running:false};this._epoch=null;this.syncTicker()}resetValue(){this.value=clone(INITIAL)}''',
'''const elapsedMs=integer(v?.elapsedMs,0,86400000),laps=[];let prev=0;for(const n of Array.isArray(v?.laps)?v.laps:[]){if(laps.length===8)break;const p=integer(n,0,elapsedMs);if(p>=prev){laps.push(p);prev=p}}return{elapsedMs,laps,running:Boolean(v?.running)&&elapsedMs<86400000}''',
'''this.on('toggle','click',()=>{const q=this.value;q.running=!q.running;this.commit(q,q.running?'start':'pause')});this.on('lap','click',()=>{const q=this.value;if(q.running&&q.laps.length<8){q.laps.push(q.elapsedMs);this.commit(q,'lap')}});this.on('zero','click',()=>this.commit(clone(INITIAL),'reset'))''',
'''const t=this.elapsed;this.stage.style.setProperty('--angle',(180+(t%60000)/60000*360)+'deg');const fmt=n=>(n/1000).toFixed(2)+'s';this.el('clock').textContent=fmt(t);this.el('toggle').textContent=this._s.running?'Pause stopwatch':t?'Resume stopwatch':'Start stopwatch';this.el('lap').disabled=this.disabled||!this._s.running||this._s.laps.length>=8;this.el('laplog').replaceChildren(...this._s.laps.map((n,i)=>{const li=document.createElement('li');li.textContent=fmt(n)+' • Δ '+fmt(n-(this._s.laps[i-1]??0));return li}));const announced=Math.floor(t/1000)+' seconds • '+this._s.laps.length+' laps'+(this._s.running?' • running':' • paused');if(this.status.textContent!==announced)this.status.textContent=announced''',
'readonly elapsed:number;','export interface Value {elapsedMs:number;laps:number[];running:boolean}')
add('segment-tray','Segment Tray','NO.67 • CONSTRAINED ALLOCATION',
'Distribute 100 actual units across three independently editable tray lanes and a derived fourth remainder. A carved brass divider moves as allocation changes.',
'Three integer parts 0–100; native edits cap the changed part at 100 minus others, host assignment clamps in array order; remainder 100−sum. Form value three parts, derived remainder readonly; no quantities of real materials.',
{'parts':[20,30,10]},
'<div class="row"> <label>Lane A<input id="a" type="range" min="0" max="100"></label><output id="ao"></output></div><div class="row"><label>Lane B<input id="b" type="range" min="0" max="100"></label><output id="bo"></output></div><div class="row"><label>Lane C<input id="c" type="range" min="0" max="100"></label><output id="co"></output></div>',
'<div class="segments overlay" id="lanes" aria-hidden="true"><div><i></i><span>A</span></div><div><i></i><span>B</span></div><div><i></i><span>C</span></div><div><i></i><span>Free</span></div></div>',
'.segments{top:18%;height:59%;left:15%;right:15%;display:grid;grid-template-rows:repeat(4,1fr);gap:5px}.segments div{position:relative;border:1px solid #ba9252;border-radius:6px;background:#2b1a1088;overflow:hidden}.segments i{display:block;height:100%;width:0;background:linear-gradient(#e0bb76,#9f7038);transition:width .22s;box-shadow:inset 0 1px #fceab7}.segments span{position:absolute;inset:1px auto auto 5px;color:#fff8df;font:700 .7rem system-ui;text-shadow:0 1px 2px #000}.mechanism{height:27%;width:8%;left:var(--mark,50%);top:72%;transform:translateX(-50%);filter:drop-shadow(0 4px 4px #0009)}',
'''get remainder(){return 100-this._s.parts.reduce((a,b)=>a+b,0)}''',
'''let remaining=100;return{parts:[0,1,2].map(i=>{const n=integer(v?.parts?.[i],0,remaining);remaining-=n;return n})}''',
'''for(const [i,k] of ['a','b','c'].entries())this.on(k,'input',()=>{const q=this.value;const other=q.parts.reduce((s,n,j)=>s+(j===i?0:n),0);q.parts[i]=integer(this.el(k).value,0,100-other);this.commit(q,'lane-'+k)})''',
'''const p=this._s.parts;for(const [i,k] of ['a','b','c'].entries()){const e=this.el(k),other=p.reduce((s,n,j)=>s+(j===i?0:n),0);e.max=String(100-other);setInput(e,p[i]);this.el(k+'o').textContent=p[i]}[...p,this.remainder].forEach((n,i)=>{const el=this.el('lanes').children[i];el.firstElementChild.style.width=n+'%';el.lastElementChild.textContent=['A','B','C','Free'][i]+' '+n});this.stage.style.setProperty('--mark',(15+(100-this.remainder)*.7)+'%');this.status.textContent='Allocated '+(100-this.remainder)+' • free '+this.remainder''',
'readonly remainder:number;','export interface Value {parts:number[]}')
add('angle-stage','Angle Stage','NO.68 • CIRCULAR POINTER',
'Set an actual local integer angle from zero through 359 degrees with a circular direct pointer or native keyboard range. A separately painted brass hand rotates to the selected angle.',
'Canonical angle integer 0–359. Circular hit surface converts actual pointer coordinates top=0, clockwise increasing, normalized to 0..359; center press does not change. Pointer capture supports drag; native range provides keyboard and touch alternative. No navigational guidance.',
{'angle':45},
'<label>Angle in degrees<input id="angle" type="range" min="0" max="359" step="1" aria-describedby="status"></label><div class="row"><button id="ccw" type="button">−15°</button><button id="cw" type="button">+15°</button></div>',
'<div class="dial-hit overlay" id="dial" aria-hidden="true"></div><div class="angle-read overlay" id="deg" aria-hidden="true"></div>',
'.base{height:87%;top:6%}.dial-hit{left:50%;top:50%;transform:translate(-50%,-50%);height:79%;aspect-ratio:1;max-width:80%;border-radius:100%;touch-action:none;cursor:crosshair}.mechanism{width:10%;height:52%;left:45%;top:24%;transform:rotate(var(--angle,0deg));transform-origin:center center;pointer-events:none;filter:drop-shadow(2px 3px 2px #0009);z-index:7}.angle-read{left:37%;right:37%;bottom:7%;background:#efddb4e8;color:#2f2012;text-align:center;border-radius:12px;font:700 .83rem system-ui;padding:3px;pointer-events:none}',
'''_pointer=null;point(ev){const r=this.el('dial').getBoundingClientRect(),dx=ev.clientX-r.left-r.width/2,dy=ev.clientY-r.top-r.height/2;if(Math.hypot(dx,dy)<6)return;const n=(Math.round(Math.atan2(dx,-dy)*180/Math.PI)+360)%360;this.commit({angle:n},'direct-angle')}''',
'''return{angle:integer(v?.angle,0,359)}''',
'''this.on('angle','input',()=>this.commit({angle:Number(this.el('angle').value)},'range'));for(const [id,delta] of [['ccw',-15],['cw',15]])this.on(id,'click',()=>this.commit({angle:(this._s.angle+delta+360)%360},id));this.on('dial','pointerdown',ev=>{if(this.disabled||!ev.isPrimary)return;this._pointer=ev.pointerId;this.el('dial').setPointerCapture(ev.pointerId);this.point(ev)});this.on('dial','pointermove',ev=>{if(ev.pointerId===this._pointer&&!this.disabled)this.point(ev)});for(const type of ['pointerup','pointercancel','lostpointercapture'])this.on('dial',type,ev=>{if(ev.pointerId===this._pointer)this._pointer=null})''',
'''setInput(this.el('angle'),this._s.angle);this.el('deg').textContent=this._s.angle+'°';this.stage.style.setProperty('--angle',this._s.angle+'deg');this.status.textContent=this._s.angle+' degrees clockwise from top';this.el('dial').style.pointerEvents=this.disabled?'none':'auto' ''',
'','export interface Value {angle:number}')
add('word-index','Word Index','NO.69 • UNICODE WORD FREQUENCY',
'Type actual local text and see deterministic Unicode token frequencies, plus literal case-insensitive highlighting in a rendered slate panel. The brass bookmark follows matching coverage.',
'Text capped 180 Unicode code points; tokens are runs of letters, combining marks and numeric code points with optional interior apostrophe; lower-case NFC normalized, frequency desc with first-occurrence ties. Query capped32 code points; literal exact substring of the original text under case folding, not regex. No external lookup.',
{'text':'Thread cord thread brass. Élan élan.','query':'thread'},
'<label>Workshop words<textarea id="text" rows="3" spellcheck="false"></textarea></label><label>Find literal substring<input id="query" type="text" autocomplete="off"></label><ol id="words" class="wordlist" aria-label="Token frequencies"></ol><p id="result" class="result"></p>',
'<div class="wordstage overlay" id="preview" aria-hidden="true"></div>',
'.wordstage{left:20%;right:20%;top:30%;height:39%;overflow:auto;background:#28322f;color:#f9ecd5;padding:8px;border-radius:5px;font:.82rem Georgia;line-height:1.35;white-space:pre-wrap;overflow-wrap:anywhere}.wordstage mark,.result mark{background:#f6d58a;color:#301d0d;border-radius:2px}.mechanism{height:32%;width:10%;left:var(--mark,20%);top:55%;transform:translateX(-50%);filter:drop-shadow(0 4px 4px #0009)}.wordlist{display:flex;flex-wrap:wrap;gap:4px 10px;list-style:none;margin:0;padding:0;font:.73rem system-ui}.wordlist li{background:#e5d4b8;padding:3px 6px;border-radius:5px}.result{margin:4px 0;font-size:.8rem;overflow-wrap:anywhere}',
'''get frequencies(){const m=new Map;const t=this._s.text.normalize('NFC').toLowerCase().match(/[\\p{L}\\p{M}\\p{N}]+(?:['’][\\p{L}\\p{M}\\p{N}]+)*/gu)||[];for(const x of t)m.set(x,(m.get(x)||0)+1);return [...m].map(([word,count])=>({word,count})).sort((a,b)=>b.count-a.count)}get occurrences(){if(!this._s.query)return 0;const s=this._s.text,q=this._s.query;let n=0,i=0;for(;i<=s.length-q.length;){if(s.slice(i,i+q.length).toLowerCase()===q.toLowerCase()){n++;i+=q.length}else i++}return n}paintLiteral(el){const s=this._s.text,q=this._s.query;el.replaceChildren();let pos=0,from=0;for(;q&&pos<=s.length-q.length;){if(s.slice(pos,pos+q.length).toLowerCase()===q.toLowerCase()){el.append(document.createTextNode(s.slice(from,pos)));const m=document.createElement('mark');m.textContent=s.slice(pos,pos+q.length);el.append(m);pos+=q.length;from=pos}else pos++}el.append(document.createTextNode(s.slice(from)))}''',
'''return{ text:[...String(v?.text??'')].slice(0,180).join(''),query:[...String(v?.query??'')].slice(0,32).join('')}''',
'''for(const id of ['text','query'])this.on(id,'input',()=>this.commit({...this._s,[id]:this.el(id).value},id))''',
'''for(const id of ['text','query'])setInput(this.el(id),this._s[id]);this.paintLiteral(this.el('preview'));this.paintLiteral(this.el('result'));this.el('words').replaceChildren(...this.frequencies.slice(0,20).map(x=>{const li=document.createElement('li');li.textContent=x.word+' ×'+x.count;return li}));this.stage.style.setProperty('--mark',20+Math.min(60,this.occurrences*10)+'%');this.status.textContent=this.frequencies.length+' unique tokens • '+this.occurrences+' literal matches' ''',
'readonly frequencies:readonly {word:string;count:number}[];readonly occurrences:number;','export interface Value {text:string;query:string}')
add('match-thread','Match Thread','NO.70 • LONGEST COMMON SUBSEQUENCE',
'Edit two short local sequences and compute a deterministic longest common subsequence. Actual matching links stretch between the corresponding peg positions in the loom.',
'Each sequence limited 16 Unicode code points. Exact code-point case-sensitive LCS dynamic programming. For ties, skip a left-string character first; result pairs preserve ascending indices. Form stores both strings only. No fuzzy inference/real-world matching.',
{'left':'ABCADE','right':'BACDE'},
'<label>First sequence<input id="left" type="text" autocomplete="off" spellcheck="false"></label><label>Second sequence<input id="right" type="text" autocomplete="off" spellcheck="false"></label>',
'<div class="loom overlay" aria-hidden="true"><div class="letters top" id="first"></div><svg id="lines" viewBox="0 0 100 100" preserveAspectRatio="none"><g></g></svg><div class="letters bottom" id="second"></div></div>',
'.loom{left:14%;right:14%;top:21%;height:52%;display:grid;grid-template-rows:35% 30% 35%;padding:3px;border-radius:4px;background:#39281ac9}.letters{display:grid;align-items:center;justify-items:center;gap:2px}.letters span{min-width:0;max-width:100%;overflow:hidden;color:#2e1d0e;background:#dfc99e;border-radius:5px;border:1px solid #a57843;text-align:center;font:700 clamp(.49rem,1.7vw,.85rem) monospace;width:100%;line-height:1.35}.letters span.matched{background:#f5d37e;border-color:#f6e0ad}.loom svg{width:100%;height:100%;overflow:visible}.loom line{stroke:#ffd16d;stroke-width:1.5;vector-effect:non-scaling-stroke}.mechanism{height:20%;width:14%;left:var(--mark,14%);top:70%;transform:translateX(-50%);filter:drop-shadow(0 3px 3px #0009)}',
'''get pairs(){const a=[...this._s.left],b=[...this._s.right],dp=Array.from({length:a.length+1},()=>Array(b.length+1).fill(0));for(let i=a.length-1;i>=0;i--)for(let j=b.length-1;j>=0;j--)dp[i][j]=a[i]===b[j]?1+dp[i+1][j+1]:Math.max(dp[i+1][j],dp[i][j+1]);const pairs=[];let i=0,j=0;while(i<a.length&&j<b.length){if(a[i]===b[j]){pairs.push([i++,j++])}else if(dp[i+1][j]>=dp[i][j+1])i++;else j++}return pairs}get subsequence(){const a=[...this._s.left];return this.pairs.map(p=>a[p[0]]).join('')}''',
'''return{left:[...String(v?.left??'')].slice(0,16).join(''),right:[...String(v?.right??'')].slice(0,16).join('')}''',
'''for(const id of ['left','right'])this.on(id,'input',()=>this.commit({...this._s,[id]:this.el(id).value},id))''',
'''for(const id of ['left','right'])setInput(this.el(id),this._s[id]);const pairs=this.pairs,a=[...this._s.left],b=[...this._s.right];for(const [n,list] of [a,b].entries()){const el=this.el(n?'second':'first');el.style.gridTemplateColumns='repeat('+Math.max(1,list.length)+',minmax(0,1fr))';el.replaceChildren(...list.map((c,i)=>{const span=document.createElement('span');span.textContent=c===' '?'␠':c;if(pairs.some(p=>p[n]===i))span.className='matched';return span}))}const g=this.el('lines').firstElementChild;g.replaceChildren(...pairs.map(([i,j])=>{const l=document.createElementNS('http://www.w3.org/2000/svg','line');for(const [k,v] of Object.entries({x1:(i+.5)/a.length*100,x2:(j+.5)/b.length*100,y1:0,y2:100}))l.setAttribute(k,String(v));return l}));this.stage.style.setProperty('--mark',(14+Math.min(72,pairs.length*4.5))+'%');this.status.textContent=pairs.length+' matching positions • '+(this.subsequence||'empty subsequence')''',
'readonly pairs:ReadonlyArray<readonly [number,number]>;readonly subsequence:string;','export interface Value {left:string;right:string}')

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
 connectedCallback(){if(this._abort)return;this._abort=new AbortController;this.bind();this.afterConnect?.();this.render()}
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
  data=(ROOT/'art/layers-i'/f"{s['slug']}-{kind}.webp").read_bytes();urls.append('data:image/webp;base64,'+base64.b64encode(data).decode())
 tmpl=f'<style>{CSS}{s["style"]}</style><article><div class="serial">{s["serial"]}</div><h2><slot name="label">{s["title"]}</slot></h2><div class="stage"><img class="base" alt="" src="{urls[0]}">{s["overlay"]}<img class="mechanism" alt="" src="{urls[1]}"></div><div class="fields">{s["fields"]}</div><output id="status" role="status" aria-live="polite"></output></article>'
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
 (folder/'demo.html').write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{s["title"]} — Threadwing</title><style>body{{margin:auto;max-width:58rem;padding:20px;background:#eee1ca;color:#443428;font-family:Georgia,serif}}form{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,19rem),1fr));gap:24px}}a{{color:#784830}}button{{padding:10px}}</style><a href="../../index.html">← Workshop folio I</a><h1>{s["title"]}</h1><p>{html.escape(s["description"])}</p><form><{s["tag"]} name="choice"></{s["tag"]}><{s["tag"]} name="companion"></{s["tag"]}><button type="reset">Reset form</button></form><script type="module" src="./index.js?v={ver}"></script></html>')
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

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio I contracts](../../docs/folio-i/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is an independently reconstructed source candidate following lost local drafts; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
''')
 (folder/'NOTICE.md').write_text('Original native code and independently generated transparent alpha artwork for Threadwing Folio I. Reconstructed after a workspace restart, not a recovered byte-identical draft. No third-party image, character, music or external data. No code or artwork license grant/public package asserted.\n')
 catalog.append({'slug':s['slug'],'tag':s['tag'],'title':s['title'],'serial':s['serial'],'description':s['description'],'keys':[s['slug']+'-frame',s['slug']+'-mechanism'],'example':f'<{s["tag"]} name="choice"></{s["tag"]}>','api':s['contract'],'versionKey':ver})
(ROOT/'catalog-expansion-i.json').write_text(json.dumps({'target':219,'priorLive':62,'expansionImplemented':8,'expansionLive':0,'components':catalog},indent=2,ensure_ascii=False)+'\n')
print('generated',len(catalog),'standalone native modules')
