"""Generate eight standalone native elements; no dependency imports at runtime."""
from pathlib import Path
import json,base64,html,re,hashlib
ROOT=Path(__file__).resolve().parents[1]
SPECS=[]
def add(slug,title,serial,description,contract,initial,fields,overlay,style,extra,normalize,bind,draw,props,typ):
 SPECS.append(dict(slug=slug,title=title,tag='tw-'+slug,serial=serial,description=description,contract=contract,initial=initial,fields=fields,overlay=overlay,style=style,extra=extra,normalize=normalize,bind=bind,draw=draw,props=props,typ=typ))
add('hull-frame','Hull Frame','NO.111 • CONVEX HULL GEOMETRY',
'Edit five paired local coordinates. The wood frame computes the actual convex hull of the unique points and its area; a separate brass nib follows the final hull vertex.',
'Five integer coordinate pairs 0–10. Andrew monotone chain, sorted lexicographic unique points, discard collinear interior points. Hull is counterclockwise beginning at lexicographic minimum; degenerate cases return one point or segment with zero area. Educational geometry.',
[[1,1],[8,2],[6,8],[3,5],[1,7]],
'<div class="row" id="points" aria-label="Five point coordinates"></div>',
'',
'.plot .grid{stroke:#74664f;stroke-width:.8}.plot .axis{stroke:#b79969;stroke-width:1.6}.plot .hull{fill:#c9a16a55;stroke:#f0c982;stroke-width:2.4}.plot .h-point{fill:#e5c188;stroke:#8c6032;stroke-width:1.3}.plot .point-label{font-size:12px}.row#points{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:3px}.row#points label{min-width:0}',
'''get hull(){const unique=[...new Map(this._s.map(p=>[p.join(','),p.slice()])).values()].sort((a,b)=>a[0]-b[0]||a[1]-b[1]);if(unique.length<=2)return unique;const cross=(a,b,c)=>(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);const half=pts=>{const s=[];for(const p of pts){while(s.length>=2&&cross(s.at(-2),s.at(-1),p)<=0)s.pop();s.push(p)}return s};return[...half(unique).slice(0,-1),...half(unique.slice().reverse()).slice(0,-1)]}get area(){const p=this.hull;if(p.length<3)return 0;return Math.abs(p.reduce((s,[x,y],i)=>s+x*p[(i+1)%p.length][1]-y*p[(i+1)%p.length][0],0))/2}''',
'''return Array.from({length:5},(_,i)=>[integer(v?.[i]?.[0]??0,0,10),integer(v?.[i]?.[1]??0,0,10)])''',
'''const wrap=this.el('points');if(!wrap.children.length)for(let i=0;i<5;i++)for(let k=0;k<2;k++){const l=document.createElement('label'),n=document.createElement('input');l.textContent='Point '+(i+1)+' '+(k?'Y':'X');n.type='number';n.min='0';n.max='10';n.id='p'+i+k;l.append(n);wrap.append(l)}for(let i=0;i<5;i++)for(let k=0;k<2;k++)this.on('p'+i+k,'input',()=>{const a=this.value;a[i][k]=this.el('p'+i+k).value;this.commit(a,'point-'+i+'-'+k)})''',
'''this.clearMarks();const scale=Math.min(this._w*.64,this._h*.64)/10,origin=[(this._w-10*scale)/2,(this._h+10*scale)/2],map=([x,y])=>[origin[0]+x*scale,origin[1]-y*scale];for(let i=0;i<=10;i+=2){let p=map([i,0]),q=map([i,10]);this.node('line',{x1:p[0],y1:p[1],x2:q[0],y2:q[1],class:i?'grid':'axis'});p=map([0,i]);q=map([10,i]);this.node('line',{x1:p[0],y1:p[1],x2:q[0],y2:q[1],class:i?'grid':'axis'})}const h=this.hull.map(map);if(h.length>=3)this.node('polygon',{points:h.map(p=>p.join(',')).join(' '),class:'hull','data-hull':''});else if(h.length===2)this.node('line',{x1:h[0][0],y1:h[0][1],x2:h[1][0],y2:h[1][1],class:'hull','data-hull':''});h.forEach(([cx,cy],i)=>this.node('circle',{cx,cy,r:4.5,class:'h-point','data-vertex':i}));for(let i=0;i<5;i++){for(let k=0;k<2;k++)setInput(this.el('p'+i+k),this._s[i][k]);const [cx,cy]=map(this._s[i]);this.node('circle',{cx,cy,r:2.5,fill:'#f0d5a0','data-point':i});this.node('text',{x:cx+7,y:cy-6,class:'point-label'},i+1)}const p=h.at(-1);this.placePivot(p[0]/this._w*100,p[1]/this._h*100,13,313/88,.97,.5);this.status.textContent='Hull '+this.hull.map(p=>'('+p.join(',')+')').join(' ')+' • area '+this.area''',
'readonly hull:number[][];readonly area:number;','export type Value=number[][];')
add('packing-choice','Packing Choice','NO.112 • EXACT CONSTRAINED PROP SELECTION',
'Choose eligible fictional props and capacity. The tray highlights the real highest-score subset under the weight constraint, with a brass tray marker following its selected count.',
'Six fixed props A–F have (weight,score) [(3,5),(4,6),(5,9),(2,3),(6,11),(1,1)]. Eligibility mask 0–63, capacity 0–18. Enumerate subsets; choose max score, then lower weight, then lexical label sequence. Abstract fictional units, not currency.',
{'capacity':9,'mask':63},
'<label>Capacity<input id="capacity" type="range" min="0" max="18"></label><div class="row" id="props" aria-label="Eligible props"></div>',
'',
'.plot .prop{fill:#a68c64;stroke:#795830;stroke-width:1.2}.plot .chosen{fill:#e5c789;stroke:#966b31;stroke-width:2.2}.plot .off{fill:#6d6350;stroke:#97764c}.plot .p-label{fill:#38281b;stroke:none;font-size:13px}.row#props{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px}button[aria-pressed=true]{background:#704832;color:#fff1d6}',
'''get props(){return[[3,5],[4,6],[5,9],[2,3],[6,11],[1,1]]}get optimum(){let best={items:[],weight:0,score:0};for(let mask=0;mask<64;mask++){if(mask&~this._s.mask)continue;const items=[],chosen=this.props.filter((_,i)=>mask&(1<<i)),weight=chosen.reduce((s,x)=>s+x[0],0),score=chosen.reduce((s,x)=>s+x[1],0);if(weight>this._s.capacity)continue;for(let i=0;i<6;i++)if(mask&(1<<i))items.push('ABCDEF'[i]);if(score>best.score||score===best.score&&(weight<best.weight||weight===best.weight&&items.join('')<best.items.join('')))best={items,weight,score}}return best}''',
'''return{capacity:integer(v?.capacity,0,18),mask:integer(v?.mask,0,63)}''',
'''const wrap=this.el('props');if(!wrap.children.length)for(let i=0;i<6;i++){const b=document.createElement('button');b.id='p'+i;b.type='button';b.textContent='ABCDEF'[i]+' ('+this.props[i].join('/')+')';b.setAttribute('aria-label','Prop '+'ABCDEF'[i]);wrap.append(b)}this.on('capacity','input',()=>this.commit({...this._s,capacity:this.el('capacity').value},'capacity'));for(let i=0;i<6;i++)this.on('p'+i,'click',()=>this.commit({...this._s,mask:this._s.mask^(1<<i)},'prop-'+i))''',
'''setInput(this.el('capacity'),this._s.capacity);this.clearMarks();const best=this.optimum;for(let i=0;i<6;i++){const x=14+i*12,y=29,label='ABCDEF'[i],on=Boolean(this._s.mask&(1<<i)),selected=best.items.includes(label);this.box(x,y,11,35,{class:!on?'off':selected?'chosen':'prop','data-prop':label});this.label(x+5.5,37,label,{class:'p-label'});this.label(x+5.5,52,this.props[i].join('/'),{class:'p-label'});this.el('p'+i)?.setAttribute('aria-pressed',String(on))}this.line(16,80,84,80,{class:'rail'});this.place(16+best.items.length*68/6,80,18,15);this.status.textContent='Capacity '+this._s.capacity+' • chosen '+(best.items.join(', ')||'none')+' • weight '+best.weight+' • score '+best.score''',
'readonly props:number[][];readonly optimum:{items:string[];weight:number;score:number};','export interface Value {capacity:number;mask:number}')
add('probability-shuttle','Probability Shuttle','NO.113 • FINITE-STATE MASS TRANSITIONS',
'Choose a fictional three-state transition pattern, initial state and finite step count. The loom shows mathematically conserved exact distribution fractions, and the red-thread shuttle moves toward the most occupied state.',
'States A,B,C. Scenarios steady [[8,1,1],[1,8,1],[1,1,8]], circulate [[2,8,0],[0,2,8],[8,0,2]], settle [[2,4,4],[0,5,5],[0,0,10]], rows sum to ten. Initial mass is one state, 0–8 steps, exact integer numerator vector over denominator 10^steps. Leader ties A,B,C. Educational probability, no prediction or real risk.',
{'scenario':'circulate','start':'A','steps':1},
'<div class="row"><label>Transition pattern<select id="scenario"><option>steady</option><option>circulate</option><option>settle</option></select></label><label>Initial state<select id="start"><option>A</option><option>B</option><option>C</option></select></label></div><label>Step count<input id="steps" type="range" min="0" max="8"></label>',
'',
'.plot .track{fill:#8e7658;stroke:#685032}.plot .mass{fill:#b57a53;stroke:#795232}.plot .mass-label{fill:#38261a;stroke:none;font-size:13px}',
'''get matrix(){return{steady:[[8,1,1],[1,8,1],[1,1,8]],circulate:[[2,8,0],[0,2,8],[8,0,2]],settle:[[2,4,4],[0,5,5],[0,0,10]]}[this._s.scenario]}get distribution(){let n=[0,0,0];n['ABC'.indexOf(this._s.start)]=1;let denominator=1;for(let k=0;k<this._s.steps;k++){const next=[0,0,0],m=this.matrix;for(let a=0;a<3;a++)for(let b=0;b<3;b++)next[b]+=n[a]*m[a][b];n=next;denominator*=10}return{numerators:n,denominator}}get leader(){const n=this.distribution.numerators;return'ABC'[n.indexOf(Math.max(...n))]}''',
'''return{scenario:['steady','circulate','settle'].includes(v?.scenario)?v.scenario:'steady',start:['A','B','C'].includes(v?.start)?v.start:'A',steps:integer(v?.steps,0,8)}''',
'''for(const k of ['scenario','start'])this.on(k,'change',()=>this.commit({...this._s,[k]:this.el(k).value},k));this.on('steps','input',()=>this.commit({...this._s,steps:this.el('steps').value},'steps'))''',
'''for(const k of ['scenario','start','steps'])setInput(this.el(k),this._s[k]);this.clearMarks();const d=this.distribution;for(let i=0;i<3;i++){const y=23+i*17,f=d.numerators[i]/d.denominator;this.label(10,y+5,'ABC'[i],{class:'mass-label'});this.box(16,y,60,11,{class:'track'});if(f>0)this.box(16,y,60*f,11,{class:'mass','data-state':i});this.label(84,y+5,(f*100).toFixed(1)+'%',{class:'mass-label'})}const row='ABC'.indexOf(this.leader);this.place(25+row*25,82,20,15);this.status.textContent='Step '+this._s.steps+' • '+d.numerators.map((n,i)=>'ABC'[i]+' '+n+'/'+d.denominator).join(' • ')+' • leader '+this.leader''',
'readonly matrix:number[][];readonly distribution:{numerators:number[];denominator:number};readonly leader:string;','export interface Value {scenario:"steady"|"circulate"|"settle";start:"A"|"B"|"C";steps:number}')
add('hanoi-stand','Hanoi Stand','NO.114 • LEGAL DISC TRANSFER',
'Choose an origin and destination peg and move the top disc. Four actual wood-and-brass discs occupy their true stack positions; only a smaller disc may sit on a larger one.',
'Three peg arrays in bottom-to-top order, exactly unique discs 1–4, descending each stack. Invalid host assignment resets to [[4,3,2,1],[],[]]. Source and destination are local draft choices; a legal move moves one top disc to an empty peg or larger top. Complete when all discs occupy peg C. Reset restores initial state.',
[[4,3,2,1],[],[]],
'<div class="row"><label>Source peg<select id="from"><option value="0">A</option><option value="1">B</option><option value="2">C</option></select></label><label>Destination peg<select id="to"><option value="0">A</option><option value="1">B</option><option value="2">C</option></select></label></div><button id="move" type="button">Move top disc</button>',
'',
'.plot .peg{stroke:#b9925f;stroke-width:4;stroke-linecap:round}.plot .peg-base{stroke:#d4b481;stroke-width:2.3}.plot .disc{pointer-events:none;transform-box:view-box;transform-origin:0 0;transition:transform .22s ease;filter:drop-shadow(0 2px 2px #0008)}.plot .peg-label{font-size:14px}',
'''_from=0;_to=1;get canMove(){const a=this._s[this._from],b=this._s[this._to];return this._from!==this._to&&a.length>0&&(!b.length||a.at(-1)<b.at(-1))}get complete(){return this._s[2].length===4}resetValue(){this._from=0;this._to=1;this.value=[[4,3,2,1],[],[]]}''',
'''if(!Array.isArray(v)||v.length!==3||v.some(x=>!Array.isArray(x)))return[[4,3,2,1],[],[]];const a=v.map(x=>x.slice()),all=a.flat();if(all.length!==4||all.some(x=>!Number.isInteger(x)||x<1||x>4)||new Set(all).size!==4||a.some(p=>p.some((d,i)=>i>0&&d>=p[i-1])))return[[4,3,2,1],[],[]];return a''',
'''for(const [k,key] of [['from','_from'],['to','_to']])this.on(k,'change',()=>{this[key]=Number(this.el(k).value);this.render()});this.on('move','click',()=>{if(!this.canMove)return;const a=this.value;a[this._to].push(a[this._from].pop());this.commit(a,'transfer')})''',
'''setInput(this.el('from'),this._from);setInput(this.el('to'),this._to);this.clearMarks();for(let i=0;i<3;i++){const x=24+i*26;this.line(x,25,x,70,{class:'peg','data-peg':i});this.line(x-12,71,x+12,71,{class:'peg-base'});this.label(x,83,'ABC'[i],{class:'peg-label'})}const svg=this.el('plot'),one=this.el('mechanism');one.setAttribute('data-disc','1');one.setAttribute('preserveAspectRatio','none');let layer=this.el('other-discs');if(!layer){layer=document.createElementNS('http://www.w3.org/2000/svg','g');layer.id='other-discs';svg.insertBefore(layer,one);for(let i=4;i>=2;i--){const img=document.createElementNS('http://www.w3.org/2000/svg','image');img.setAttribute('data-disc',String(i));img.setAttribute('class','disc');img.setAttribute('preserveAspectRatio','none');img.setAttribute('href',one.getAttribute('href'));layer.append(img)}}for(let peg=0;peg<3;peg++)for(let level=0;level<this._s[peg].length;level++){const d=this._s[peg][level],x=24+peg*26,y=66-level*10,w=8+d*4;const node=d===1?one:layer.querySelector('[data-disc="'+d+'"]'),xy=this.point(x,y),wh=[this._w*w/100,Math.min(this._h*.14,this._w*w/100/(337/131))];for(const [k,v] of Object.entries({x:-wh[0]/2,y:-wh[1]/2,width:wh[0],height:wh[1]}))node.setAttribute(k,String(v));node.style.transform='translate('+xy[0]+'px,'+xy[1]+'px)';node.dataset.center=xy.join(',');node.dataset.peg=String(peg);node.dataset.level=String(level)}this.el('move').disabled=this.disabled||!this.canMove;this.status.textContent=this._s.map((x,i)=>'ABC'[i]+': '+(x.join(', ')||'empty')).join(' • ')+(this.complete?' • complete':this.canMove?' • move allowed':' • move blocked')''',
'readonly canMove:boolean;readonly complete:boolean;','export type Value=number[][];')
add('nonogram-strip','Nonogram Strip','NO.115 • ROW RUN CLUE VALIDATION',
'Choose a fictional row clue and toggle its eight actual squares. The strip evaluates contiguous filled runs; the engraving punch follows the first mismatched run.',
'Eight-bit mask 0–255; fixed clue patterns 2,1 / 3 / 1,1,1 / 4,2. Computed runs are contiguous lengths of set bits from left to right. Exact matching required for native form validity. A mismatch identifies its first run, or a missing run if none remains.',
{'mask':22,'clue':'2,1'},
'<label>Target clue<select id="clue"><option>2,1</option><option>3</option><option>1,1,1</option><option>4,2</option></select></label><div class="row" id="cells" aria-label="Eight row squares"></div><button id="clear" type="button">Clear row</button>',
'',
'.plot .ink{fill:#b78a52;stroke:#78522d}.plot .blank{fill:#d8c49b;stroke:#907b58}.plot .row-mark{stroke:#b8412e;stroke-width:3}.plot .clue-text{fill:#382a1b;stroke:none;font-size:14px}.row#cells{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:4px}button[aria-pressed=true]{background:#704832;color:#fff1d6}',
'''get scans(){const a=[];let start=-1;for(let i=0;i<=8;i++){const on=i<8&&Boolean(this._s.mask&(1<<i));if(on&&start<0)start=i;if(!on&&start>=0){a.push({start,length:i-start});start=-1}}return a}get runs(){return this.scans.map(x=>x.length)}get valid(){return this.runs.join(',')===this._s.clue}get mismatchIndex(){const target=this._s.clue.split(',').map(Number),r=this.runs;for(let i=0;i<Math.max(r.length,target.length);i++)if(r[i]!==target[i])return i;return null}validate(){if(this.valid)this.internals.setValidity({});else{const anchor=this.el('c0');if(anchor)this.internals.setValidity({customError:true},'Filled runs do not match the clue',anchor);else this.internals.setValidity({customError:true},'Filled runs do not match the clue')}}''',
'''return{mask:integer(v?.mask,0,255),clue:['2,1','3','1,1,1','4,2'].includes(v?.clue)?v.clue:'2,1'}''',
'''const wrap=this.el('cells');if(!wrap.children.length)for(let i=0;i<8;i++){const b=document.createElement('button');b.id='c'+i;b.type='button';b.textContent='Cell '+(i+1);wrap.append(b)}this.on('clue','change',()=>this.commit({...this._s,clue:this.el('clue').value},'clue'));for(let i=0;i<8;i++)this.on('c'+i,'click',()=>this.commit({...this._s,mask:this._s.mask^(1<<i)},'cell-'+i));this.on('clear','click',()=>this.commit({...this._s,mask:0},'clear'))''',
'''setInput(this.el('clue'),this._s.clue);this.clearMarks();const bad=this.mismatchIndex,scan=this.scans,selected=bad===null?null:scan[bad];for(let i=0;i<8;i++){const x=13+i*9.3,on=Boolean(this._s.mask&(1<<i));this.box(x,32,8.7,31,{class:on?'ink':'blank','data-cell':i});this.el('c'+i)?.setAttribute('aria-pressed',String(on))}for(const [i,r] of scan.entries())this.label(13+(r.start+(r.length-1)/2)*9.3+4.35,24,r.length,{class:'clue-text'});if(selected)this.line(13+selected.start*9.3,67,13+(selected.start+selected.length-1)*9.3+8.7,67,{class:'row-mark','data-mismatch':''});this.placePivot(selected?13+selected.start*9.3+4.35:83,selected?67:80,15,367/97,.97,.5);this.el('clear').disabled=this.disabled||!this._s.mask;this.status.textContent='Runs '+(this.runs.join(', ')||'none')+' • target '+this._s.clue+' • '+(this.valid?'exact match':'mismatch at run '+(bad+1))''',
'readonly scans:ReadonlyArray<{start:number;length:number}>;readonly runs:number[];readonly valid:boolean;readonly mismatchIndex:number|null;','export interface Value {mask:number;clue:"2,1"|"3"|"1,1,1"|"4,2"}')
add('product-slate','Product Slate','NO.116 • EXACT TWO-BY-TWO MATRIX PRODUCT',
'Edit two actual two-by-two integer matrices. The slate shows their exact product and the separate brass nib highlights the output cell with largest absolute value.',
'Two row-major four-entry arrays a,b, integers −3..3. Product is ordinary A×B, each cell an actual row-column dot product. Largest absolute magnitude chooses first row-major cell on tie. Educational local arithmetic.',
{'a':[1,2,0,1],'b':[3,0,1,2]},
'<div class="row" id="matrices" aria-label="Two matrix inputs"></div>',
'',
'.plot .result-cell{fill:#ad9065;stroke:#7f5d34}.plot .lead{fill:#e4c387;stroke:#a2713d;stroke-width:2}.plot .result-value{fill:#332419;stroke:none;font-size:18px}.plot .formula{font-size:12px}.row#matrices{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px}.row#matrices label{min-width:0}',
'''get product(){const {a,b}=this._s;return Array.from({length:4},(_,i)=>{const r=Math.floor(i/2),c=i%2;return(a[r*2]*b[c]+a[r*2+1]*b[2+c])||0})}get leader(){const p=this.product;let best=0;for(let i=1;i<4;i++)if(Math.abs(p[i])>Math.abs(p[best]))best=i;return best}''',
'''return{a:Array.from({length:4},(_,i)=>integer(v?.a?.[i]??0,-3,3)),b:Array.from({length:4},(_,i)=>integer(v?.b?.[i]??0,-3,3))}''',
'''const wrap=this.el('matrices');if(!wrap.children.length)for(const k of ['a','b'])for(let i=0;i<4;i++){const l=document.createElement('label'),n=document.createElement('input');l.textContent=k.toUpperCase()+' '+(Math.floor(i/2)+1)+','+(i%2+1);n.id=k+i;n.type='number';n.min='-3';n.max='3';l.append(n);wrap.append(l)}for(const k of ['a','b'])for(let i=0;i<4;i++)this.on(k+i,'input',()=>{const v=this.value;v[k][i]=this.el(k+i).value;this.commit(v,k+'-'+i)})''',
'''for(const k of ['a','b'])for(let i=0;i<4;i++)setInput(this.el(k+i),this._s[k][i]);this.clearMarks();const p=this.product;for(let i=0;i<4;i++){const x=25+i%2*26,y=22+Math.floor(i/2)*25;this.box(x,y,24,22,{class:i===this.leader?'lead':'result-cell','data-result':i});this.label(x+12,y+10,p[i],{class:'result-value'})}this.placePivot(37+this.leader%2*26,44+Math.floor(this.leader/2)*25,14,375/101,.97,.5);this.status.textContent='Product ['+p.slice(0,2).join(', ')+']; ['+p.slice(2).join(', ')+'] • largest absolute cell '+(Math.floor(this.leader/2)+1)+','+(this.leader%2+1)''',
'readonly product:number[];readonly leader:number;','export interface Value {a:number[];b:number[]}')
add('key-rack','Key Rack','NO.117 • LOCAL KEY MAPPING AND CONFLICTS',
'Assign single letters to four fictional local actions and try one key in the dedicated focused field. Real duplicate assignments are identified, and an ivory key marker follows the uniquely matched action.',
'Four keys A–Z or empty for Next, Previous, Inspect, Reset labels. Duplicate nonempty keys invalidate form; empty unused keys are valid. Typing a letter or choosing it in the dedicated local try selector previews a unique mapping, ambiguous duplicate or unassigned, without triggering any global shortcut or real operation. No modifier shortcuts or external listeners.',
['N','P','I','R'],
'<div class="row" id="keys" aria-label="Local action keys"></div><label>Try a local key<select id="try" aria-description="Choose or press an unmodified A to Z letter"></select></label>',
'',
'.plot .key{fill:#d6c29b;stroke:#7a5b38}.plot .conflict{fill:#b87858;stroke:#963e2e;stroke-width:2}.plot .matched{fill:#e4ce91;stroke:#a67d34;stroke-width:2}.plot .key-text{fill:#34261a;stroke:none;font-size:15px}.plot .act-text{fill:#34261a;stroke:none;font-size:12px}.row#keys{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:5px}.row#keys label{min-width:0}',
'''get actions(){return['Next','Previous','Inspect','Reset']}get conflicts(){return this._s.flatMap((x,i)=>x&&this._s.some((k,j)=>j!==i&&k===x)?[i]:[])}get preview(){return this._preview?clone(this._preview):null}previewKey(key){if(this.disabled)return;if(key===''){this._preview=null;this.render();return}if(! /^[A-Z]$/.test(key))return;const matches=this._s.flatMap((x,i)=>x===key?[i]:[]);this._preview={key,matches};this.render();this.dispatchEvent(new CustomEvent('threadwing-preview',{bubbles:true,composed:true,detail:clone(this._preview)}))}validate(){const c=this.conflicts;if(!c.length)this.internals.setValidity({});else{const anchor=this.el('k'+c[0]);if(anchor)this.internals.setValidity({customError:true},'Duplicate local action key',anchor);else this.internals.setValidity({customError:true},'Duplicate local action key')}}''',
'''return Array.from({length:4},(_,i)=>String(v?.[i]??'').toUpperCase().replace(/[^A-Z]/g,'').slice(0,1))''',
'''const wrap=this.el('keys');if(!wrap.children.length)for(let i=0;i<4;i++){const l=document.createElement('label'),n=document.createElement('input');l.textContent=this.actions[i]+' key';n.id='k'+i;n.type='text';n.maxLength=1;n.autocomplete='off';l.append(n);wrap.append(l)}for(let i=0;i<4;i++)this.on('k'+i,'input',()=>{const a=this._s.slice();a[i]=this.el('k'+i).value;this.commit(a,'key-'+i)});const tryField=this.el('try');if(!tryField.options.length)for(const k of ['',...'ABCDEFGHIJKLMNOPQRSTUVWXYZ']){const o=document.createElement('option');o.value=k;o.textContent=k||'Choose key';tryField.append(o)}this.on('try','change',()=>this.previewKey(tryField.value));this.on('try','keydown',e=>{if(e.altKey||e.ctrlKey||e.metaKey||! /^[a-zA-Z]$/.test(e.key))return;e.preventDefault();this.previewKey(e.key.toUpperCase())})''',
'''this.clearMarks();const matches=this.preview?.matches??[],bad=this.conflicts;for(let i=0;i<4;i++){setInput(this.el('k'+i),this._s[i]);this.el('k'+i)?.setAttribute('aria-invalid',String(bad.includes(i)));const x=13+i*19;this.box(x,27,17,38,{class:bad.includes(i)?'conflict':matches.length===1&&matches[0]===i?'matched':'key','data-action':i});this.label(x+8.5,36,this.actions[i],{class:'act-text'});this.label(x+8.5,53,this._s[i]||'—',{class:'key-text'})}const p=this.preview,chosen=matches.length===1?matches[0]:bad[0];this.place(chosen===undefined?83:21.5+chosen*19,80,17,16);setInput(this.el('try'),p?.key??'');this.status.textContent=(bad.length?'Duplicate: '+bad.map(i=>this.actions[i]).join(', '):'Unique assigned keys')+(p?' • '+p.key+': '+(matches.length===1?this.actions[matches[0]]:matches.length?'ambiguous':'unassigned'):' • no preview')''',
'readonly actions:string[];readonly conflicts:number[];readonly preview:{key:string;matches:number[]}|null;previewKey(key:string):void;','export type Value=string[];')
add('byte-rail','Byte Rail','NO.118 • EDITABLE TWO-BYTE ORDER',
'Edit one canonical sixteen-bit whole number or either displayed byte. Switching byte order changes only the actual byte layout, and the separate brass slider follows the selected order.',
'Canonical unsigned integer 0–65535 and order big/little. Big displays high byte then low; little displays low then high. Byte edits 0–255 update the canonical number based on displayed significance. No network or security operation.',
{'number':4660,'order':'big'},
'<label>Canonical number<input id="number" type="number" min="0" max="65535"></label><label>Byte order<select id="order"><option>big</option><option>little</option></select></label><div class="row"><label>First byte<input id="b0" type="number" min="0" max="255"></label><label>Second byte<input id="b1" type="number" min="0" max="255"></label></div>',
'',
'.plot .byte{fill:#dcc29a;stroke:#896540;stroke-width:1.5}.plot .hex{fill:#342418;stroke:none;font-size:20px}.plot .significance{fill:#342419;stroke:none;font-size:13px}.plot .rail{stroke:#997843;stroke-width:1.7}',
'''get bytes(){const hi=Math.floor(this._s.number/256),lo=this._s.number%256;return this._s.order==='big'?[hi,lo]:[lo,hi]}get hex(){return this._s.number.toString(16).toUpperCase().padStart(4,'0')}''',
'''return{number:integer(v?.number,0,65535),order:v?.order==='little'?'little':'big'}''',
'''this.on('number','input',()=>this.commit({...this._s,number:this.el('number').value},'number'));this.on('order','change',()=>this.commit({...this._s,order:this.el('order').value},'order'));for(let i=0;i<2;i++)this.on('b'+i,'input',()=>{const bytes=this.bytes;bytes[i]=integer(this.el('b'+i).value,0,255);const [hi,lo]=this._s.order==='big'?bytes:bytes.slice().reverse();this.commit({...this._s,number:hi*256+lo},'byte-'+i)})''',
'''setInput(this.el('number'),this._s.number);setInput(this.el('order'),this._s.order);this.clearMarks();const bytes=this.bytes;for(let i=0;i<2;i++){setInput(this.el('b'+i),bytes[i]);const x=18+i*36;this.box(x,26,28,40,{class:'byte','data-byte':i});this.label(x+14,35,(this._s.order==='big'?i===0:i===1)?'HIGH':'LOW',{class:'significance'});this.label(x+14,52,bytes[i].toString(16).toUpperCase().padStart(2,'0'),{class:'hex'})}this.line(32,79,68,79,{class:'rail'});this.placePivot(this._s.order==='big'?32:68,79,23,321/100,.66,.49);this.status.textContent=this._s.number+' • 0x'+this.hex+' • '+this._s.order+' endian bytes '+bytes.map(x=>x.toString(16).toUpperCase().padStart(2,'0')).join(' ')''',
'readonly bytes:number[];readonly hex:string;','export interface Value {number:number;order:"big"|"little"}')

CSS=''' :host{display:block;min-width:0;max-width:100%;color:#372715;font-family:Georgia,serif;--line:#c9ab79}*{box-sizing:border-box}article{min-width:0;padding:clamp(10px,3vw,18px);border:1px solid #bba17a;border-radius:15px;background:linear-gradient(125deg,#f9efd8,#eee0c6);box-shadow:0 5px 15px #5c3d221b}h2{font-size:clamp(1.05rem,3vw,1.35rem);margin:0 0 .28rem}.serial{font:700 .63rem system-ui;letter-spacing:.14em;color:#875e35}.stage{width:100%;height:clamp(178px,48vw,258px);position:relative;isolation:isolate;overflow:hidden;border-radius:10px;background:radial-gradient(ellipse at 50% 36%,#705139,#34251c 75%);border:1px solid #573b27;box-shadow:inset 0 2px 7px #000a;margin:9px 0 12px}.base{position:absolute;z-index:1;width:96%;height:92%;left:2%;top:4%;object-fit:contain;pointer-events:none;filter:drop-shadow(0 5px 6px #000a)}.overlay{position:absolute;z-index:4}.plot{left:2%;top:4%;width:96%;height:92%;overflow:hidden}.plot text{fill:#f7dfb6;stroke:#3a2619;stroke-width:1;paint-order:stroke;font:700 13px system-ui;text-anchor:middle;dominant-baseline:middle}.plot line{stroke:#d7b47a;stroke-width:2.3;stroke-linecap:round}.plot rect{fill:#c9a775;stroke:#563e26;stroke-width:1.1}.plot .mechanism{position:static;pointer-events:none;transform-origin:0 0;transform-box:view-box;transition:transform .22s ease;filter:drop-shadow(0 2px 2px #0008)}.mechanism{position:absolute;z-index:6;object-fit:contain;pointer-events:none;transition:transform .22s ease,left .22s ease,top .22s ease}.fields{display:grid;gap:7px;min-width:0}.row{display:flex;align-items:end;flex-wrap:wrap;gap:8px;min-width:0}.row label{flex:1;min-width:90px}.row button{flex:1}label{display:grid;gap:4px;font:700 .76rem system-ui;color:#503b25;min-width:0}button,input,select,textarea{font:inherit;color:#302417;min-width:0;max-width:100%;font-family:system-ui}input,select,textarea{background:#fcf5e4;border:1px solid #bfa67d;border-radius:6px;min-height:34px;padding:5px 8px;font-size:.85rem;width:100%}textarea{resize:vertical}input[type=range]{padding:0;min-height:30px;accent-color:#996c36}button{min-height:40px;padding:6px 10px;border-radius:6px;border:1px solid #927044;background:linear-gradient(#ead7ad,#ccaf78);font-size:.77rem;font-weight:700;box-shadow:inset 0 1px #fff8;color:#332614;cursor:pointer}button:active{transform:translateY(1px)}button:disabled,input:disabled,select:disabled,textarea:disabled{opacity:.55;cursor:not-allowed}button:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible{outline:3px solid #873f2e;outline-offset:2px}#status{display:block;min-height:1.3rem;padding-top:8px;color:#66431d;font:700 .78rem system-ui;overflow-wrap:anywhere}[aria-invalid=true]{border-color:#a82119}@media(prefers-reduced-motion:reduce){*,*::before,*::after{transition-duration:0.001ms!important;animation-duration:0.001ms!important}}'''
BASE='''const clone=v=>structuredClone(v);
const integer=(v,min,max)=>Math.max(min,Math.min(max,Number.isFinite(Number(v))?Math.trunc(Number(v)):min));
const setInput=(el,v)=>{if(el&&el.value!==String(v))el.value=String(v)};
const INITIAL=__INITIAL__;
const template=__TEMPLATE__;
export class __CLASS__ extends HTMLElement{
 static formAssociated=true;static observedAttributes=['disabled','value'];
 constructor(){super();this.internals=this.attachInternals();this.attachShadow({mode:'open'}).innerHTML=template;this._s=clone(INITIAL);this._disabled=false;this._abort=null;this.stage=this.shadowRoot.querySelector('.stage');this.status=this.el('status');this._w=Number(this.el('plot').getAttribute('viewBox').split(' ')[2]);this._h=Number(this.el('plot').getAttribute('viewBox').split(' ')[3]);}
 el(id){return this.shadowRoot.getElementById(id)}
 get geometry(){return{width:this._w,height:this._h}}
 node(tag,attrs={},text){const n=document.createElementNS('http://www.w3.org/2000/svg',tag);for(const [k,v] of Object.entries(attrs))n.setAttribute(k,String(v));if(text!==undefined)n.textContent=String(text);this.el('marks').append(n);return n}
 clearMarks(){this.el('marks').replaceChildren()}
 point(x,y){return[x*this._w/100,y*this._h/100]}
 line(x1,y1,x2,y2,attrs={}){const a=this.point(x1,y1),b=this.point(x2,y2);return this.node('line',{x1:a[0],y1:a[1],x2:b[0],y2:b[1],...attrs})}
 box(x,y,w,h,attrs={}){const a=this.point(x,y),b=this.point(w,h);return this.node('rect',{x:a[0],y:a[1],width:b[0],height:b[1],rx:3,...attrs})}
 label(x,y,text,attrs={}){const a=this.point(x,y);return this.node('text',{x:a[0],y:a[1],...attrs},text)}
 place(x,y,w,h,turn=0){const n=this.el('mechanism'),a=this.point(x,y),b=this.point(w,h);for(const [k,v] of Object.entries({x:-b[0]/2,y:-b[1]/2,width:b[0],height:b[1]}))n.setAttribute(k,String(v));n.style.transform='translate('+a[0]+'px,'+a[1]+'px) rotate('+turn+'deg)';n.dataset.center=a.join(',')}
 placePivot(x,y,w,aspect,px,py,turn=0){const n=this.el('mechanism'),a=this.point(x,y),width=this._w*w/100,height=width/aspect;for(const [k,v] of Object.entries({x:-width*px,y:-height*py,width,height}))n.setAttribute(k,String(v));n.style.transform='translate('+a[0]+'px,'+a[1]+'px) rotate('+turn+'deg)';n.dataset.center=a.join(',')}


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
 render(){if(!this.internals||!this.stage)return;for(const e of this.shadowRoot.querySelectorAll('button,input,textarea,select'))e.disabled=this.disabled;__DRAW__;this.validate?.();this.internals.setFormValue(this.disabled?null:JSON.stringify(this.value))}
 __EXTRA__
}
customElements.define(__TAG__,__CLASS__);
'''
catalog=[]
for s in SPECS:
 folder=ROOT/'controls'/s['slug'];folder.mkdir(parents=True,exist_ok=True)
 urls=[]
 for kind in ['frame','mechanism']:
  data=(ROOT/'art/layers-o'/f"{s['slug']}-{kind}.webp").read_bytes();urls.append('data:image/webp;base64,'+base64.b64encode(data).decode())
 from PIL import Image
 width,height=Image.open(ROOT/'art/layers-o'/f"{s['slug']}-frame.webp").size
 svg=f'<svg class="plot overlay" id="plot" viewBox="0 0 {width} {height}" preserveAspectRatio="xMidYMid meet" aria-hidden="true"><g id="marks"></g><image class="mechanism" part="mechanism" id="mechanism" href="{urls[1]}" /></svg>'
 tmpl=f'<style>{CSS}{s["style"]}</style><article part="control"><div class="serial">{s["serial"]}</div><h2><slot name="label">{s["title"]}</slot></h2><div class="stage" part="stage"><img class="base" alt="" src="{urls[0]}">{svg}</div><div class="fields" part="fields">{s["fields"]}</div><output id="status" part="status" role="status" aria-live="polite"></output></article>'
 cls='Tw'+''.join(x.capitalize() for x in s['slug'].split('-'))
 value='' if s['slug']=='lap-spool' else '''get value(){return clone(this._s)}set value(v){this._s=this.normalize(v);this.render()}'''
 # draft fields are reset when programmatically assigned, but retain draft during invalid reverse input
 if s['slug']=='run-ribbon':value='''get value(){return clone(this._s)}set value(v){this._s=this.normalize(v);this._draft=null;this.render()}'''
 if s['slug']=='priority-dispenser':value='''get value(){return clone(this._s)}set value(v){this._s=this.normalize(v);this.render()}'''
 if s['slug']=='key-rack':value='''get value(){return clone(this._s)}set value(v){this._s=this.normalize(v);this._preview=null;this.render()}'''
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
 (folder/'demo.html').write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{s["title"]} — Threadwing</title><style>body{{margin:auto;max-width:58rem;padding:20px;background:#eee1ca;color:#443428;font-family:Georgia,serif}}form{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,19rem),1fr));gap:24px}}a{{color:#784830}}button{{padding:10px}}</style><a href="../../index.html">← Workshop folio O</a><h1>{s["title"]}</h1><p>{html.escape(s["description"])}</p><form><{s["tag"]} name="choice"></{s["tag"]}><{s["tag"]} name="companion"></{s["tag"]}><button type="reset">Reset form</button></form><script type="module" src="./index.js?v={ver}"></script></html>')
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

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio O contracts](../../docs/folio-o/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
''')
 (folder/'NOTICE.md').write_text('Original native code and independently generated transparent alpha artwork for Threadwing Folio O. New original Folio O source. No third-party image, character, music or external data. No code or artwork license grant/public package asserted.\n')
 catalog.append({'slug':s['slug'],'tag':s['tag'],'title':s['title'],'serial':s['serial'],'description':s['description'],'keys':[s['slug']+'-frame',s['slug']+'-mechanism'],'example':f'<{s["tag"]} name="choice"></{s["tag"]}>','api':s['contract'],'versionKey':ver})
(ROOT/'catalog-expansion-o.json').write_text(json.dumps({'target':219,'priorLive':110,'expansionImplemented':8,'expansionLive':0,'components':catalog},indent=2,ensure_ascii=False)+'\n')
print('generated',len(catalog),'standalone native modules')
