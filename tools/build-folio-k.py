"""Generate eight standalone native elements; no dependency imports at runtime."""
from pathlib import Path
import json,base64,html,re,hashlib
ROOT=Path(__file__).resolve().parents[1]
SPECS=[]
def add(slug,title,serial,description,contract,initial,fields,overlay,style,extra,normalize,bind,draw,props,typ):
 SPECS.append(dict(slug=slug,title=title,tag='tw-'+slug,serial=serial,description=description,contract=contract,initial=initial,fields=fields,overlay=overlay,style=style,extra=extra,normalize=normalize,bind=bind,draw=draw,props=props,typ=typ))
add('bracket-nest','Bracket Nest','NO.79 • NESTED EXPRESSION PROOF',
'Enter a local symbolic bracket expression; an actual stack checks nesting and the brass clip seats at the first mismatch or end.',
'Up to 24 characters, only ()[]{} are retained. Returns first mismatch zero-based, expected closer or null, maximum nesting depth and validity. An unfinished opening sequence reports index equal to length. Empty is valid. The parser never evaluates code. Unbalanced or mismatched expressions set native custom validity; balanced restores it.',
'([{}])',
'<label>Bracket symbols<input id="symbols" type="text" spellcheck="false" autocomplete="off"></label><div class="row"><button id="complete" type="button">Complete open brackets</button><button id="clear" type="button">Clear</button></div>',
'',
'.plot .symbol{font-size:19px}.plot .bad{fill:#ffae83}.plot rect.tray{fill:#382c22;stroke:#a07b48}',
'''validate(){const p=this.proof;if(p.valid)this.internals.setValidity({});else this.internals.setValidity({customError:true},'Complete or correct the bracket sequence',this.el('symbols'))}get proof(){const stack=[],close={'(':')','[':']','{':'}'},opens=Object.keys(close);let maxDepth=0;for(let i=0;i<this._s.length;i++){const c=this._s[i];if(opens.includes(c)){stack.push(close[c]);maxDepth=Math.max(maxDepth,stack.length)}else if(stack.at(-1)!==c)return{valid:false,index:i,expected:stack.at(-1)??null,maxDepth,completion:null};else stack.pop()}return{valid:stack.length===0,index:stack.length?this._s.length:null,expected:stack.at(-1)??null,maxDepth,completion:stack.slice().reverse().join('')}}''',
r'''return String(v??'').replace(/[^()[\]{}]/g,'').slice(0,24)''',
'''this.on('symbols','input',()=>this.commit(this.el('symbols').value,'edit'));this.on('complete','click',()=>{const p=this.proof;if(p.completion&&this._s.length+p.completion.length<=24)this.commit(this._s+p.completion,'complete')});this.on('clear','click',()=>this.commit('','clear'))''',
'''setInput(this.el('symbols'),this._s);const p=this.proof;this.clearMarks();const cols=12;for(let i=0;i<24;i++){const x=13+(i%cols)*6.2,y=32+Math.floor(i/cols)*29;this.box(x-2.8,y-10,5.6,20,{class:'tray','data-position':i});if(this._s[i])this.label(x,y,this._s[i],{class:'symbol'+(p.index===i?' bad':'')})}const pos=Math.min(23,p.index??this._s.length);this.place(13+(pos%cols)*6.2,43+Math.floor(pos/cols)*29,12,13);this.el('complete').disabled=this.disabled||!p.completion||this._s.length+p.completion.length>24;this.el('clear').disabled=this.disabled||!this._s;this.status.textContent=(p.valid?'Balanced':p.completion===null?'Mismatch at '+(p.index+1):'Unclosed at end')+' • depth '+p.maxDepth+(p.expected?' • expected '+p.expected:'')''',
'readonly proof:{valid:boolean;index:number|null;expected:string|null;maxDepth:number;completion:string|null};','export type Value=string;')
add('triangle-brace','Triangle Brace','NO.80 • THREE-SIDE CONSTRUCTION',
'Set three actual abstract side lengths. A triangle is constructed from their exact proportions only when the triangle inequality holds; a brass jaw tracks the apex.',
'Three integer sides 1–12. Valid only when every two sum to greater than the third. Heron area, perimeter and true geometric vertices are computed for valid sides. Impossible sides set native custom validity. The local illustration is educational, not structural or engineering advice.',
{ 'a':8,'b':7,'c':6 },
'<div class="row"><label>Side A<input id="a" type="number" min="1" max="12"></label><label>Side B<input id="b" type="number" min="1" max="12"></label><label>Side C<input id="c" type="number" min="1" max="12"></label></div>',
'',
'.plot .triangle{fill:#bd96564a;stroke:#e9bd72;stroke-width:2.5}.plot .dim{font-size:14px}.plot .point{fill:#f2d69e;stroke:#956b38;stroke-width:1.1}',
'''validate(){if(this.valid)this.internals.setValidity({});else this.internals.setValidity({customError:true},'Side lengths must obey the triangle inequality',this.el('a'))}get perimeter(){const {a,b,c}=this._s;return a+b+c}get valid(){const {a,b,c}=this._s;return a+b>c&&a+c>b&&b+c>a}get area(){if(!this.valid)return null;const {a,b,c}=this._s,s=this.perimeter/2;return Math.sqrt(s*(s-a)*(s-b)*(s-c))}get vertices(){if(!this.valid)return null;const {a,b,c}=this._s,x=(b*b+c*c-a*a)/(2*c),y=Math.sqrt(Math.max(0,b*b-x*x));return[[0,0],[c,0],[x,y]]}''',
'''return{a:integer(v?.a,1,12),b:integer(v?.b,1,12),c:integer(v?.c,1,12)}''',
'''for(const k of ['a','b','c'])this.on(k,'input',()=>this.commit({...this._s,[k]:this.el(k).value},k))''',
'''for(const k of ['a','b','c'])setInput(this.el(k),this._s[k]);this.clearMarks();const points=this.vertices;if(points){const xs=points.map(p=>p[0]),ys=points.map(p=>p[1]),min=Math.min(...xs),max=Math.max(...xs),peak=Math.max(...ys),scale=Math.min(this._w*.61/(max-min),this._h*.48/peak),x0=(this._w-(max-min)*scale)/2-min*scale,y0=this._h*.69,actual=points.map(([x,y])=>[x0+x*scale,y0-y*scale]);this.node('polygon',{class:'triangle','data-triangle':'',points:actual.map(x=>x.join(',')).join(' ')});actual.forEach(([cx,cy],i)=>this.node('circle',{cx,cy,r:3.5,class:'point','data-vertex':i}));const apex=actual[2];this.placePivot(apex[0]/this._w*100,apex[1]/this._h*100,20,315/203,.035,.91);this.label(50,81,'Area '+this.area.toFixed(2),{class:'dim'})}else{this.label(50,48,'No triangle');this.place(83,79,13,17)}this.status.textContent=(this.valid?'Area '+this.area.toFixed(3):'The side lengths do not form a triangle')+' • perimeter '+this.perimeter''',
'readonly valid:boolean;readonly perimeter:number;readonly area:number|null;readonly vertices:number[][]|null;','export interface Value {a:number;b:number;c:number}')
add('stencil-fill','Stencil Fill','NO.81 • ORTHOGONAL REGION FILL',
'Toggle actual barriers and choose a seed on a four-by-four stencil. The paintbrush follows the seed and only reachable four-neighbor cells receive pigment.',
'Sixteen cells indexed row-first 0–15; mask encodes barriers, seed 0–15. Flood traversal excludes blocked and diagonal cells. The filled region is a sorted list derived from state. Native select and labeled barrier buttons.',
{'mask':1056,'seed':0},
'<label>Paint seed<select id="seed"></select></label><div class="row" id="barriers" aria-label="Barrier cells"></div><button id="clear" type="button">Clear barriers</button>',
'',
'.plot .region{fill:#d8a66b;stroke:#6c4828}.plot .barrier{fill:#332a25;stroke:#b28854}.plot .empty{fill:#725b46;stroke:#af8a5b}.plot .seed{stroke:#fff2bb;stroke-width:2.5}.row#barriers{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:3px}.row#barriers button{padding:4px;min-height:36px}button[aria-pressed=true]{background:#704832;color:#fff1d6}',
'''get region(){const {mask,seed}=this._s;if(mask&(1<<seed))return[];const seen=new Set([seed]),q=[seed];while(q.length){const i=q.shift(),r=Math.floor(i/4),c=i%4;for(const [y,x] of [[r-1,c],[r+1,c],[r,c-1],[r,c+1]]){if(y<0||y>3||x<0||x>3)continue;const n=y*4+x;if(!(mask&(1<<n))&&!seen.has(n)){seen.add(n);q.push(n)}}}return [...seen].sort((a,b)=>a-b)}''',
'''return{mask:integer(v?.mask,0,65535),seed:integer(v?.seed,0,15)}''',
'''const select=this.el('seed'),wrap=this.el('barriers');if(!select.options.length)for(let i=0;i<16;i++){const name=(Math.floor(i/4)+1)+','+(i%4+1),o=document.createElement('option');o.value=String(i);o.textContent='Cell '+name;select.append(o);const b=document.createElement('button');b.type='button';b.id='b'+i;b.textContent=name;b.setAttribute('aria-label','Barrier row '+(Math.floor(i/4)+1)+' column '+(i%4+1));wrap.append(b)}this.on('seed','change',()=>this.commit({...this._s,seed:select.value},'seed'));for(let i=0;i<16;i++)this.on('b'+i,'click',()=>this.commit({...this._s,mask:this._s.mask^(1<<i)},'barrier-'+i));this.on('clear','click',()=>this.commit({...this._s,mask:0},'clear'))''',
'''setInput(this.el('seed'),this._s.seed);const region=this.region;this.clearMarks();for(let i=0;i<16;i++){const blocked=Boolean(this._s.mask&(1<<i)),x=23+i%4*13.5,y=20+Math.floor(i/4)*15;this.box(x,y,12.5,14,{class:(blocked?'barrier':region.includes(i)?'region':'empty')+(i===this._s.seed?' seed':''),'data-cell':i});this.el('b'+i)?.setAttribute('aria-pressed',String(blocked))}this.placePivot(29.25+this._s.seed%4*13.5,27+Math.floor(this._s.seed/4)*15,29,341/98,.06,.5,this._s.seed%4<2?(this._s.seed<8?25:-25):(this._s.seed<8?155:205));this.el('clear').disabled=this.disabled||!this._s.mask;this.status.textContent=region.length+' of 16 cells reached • '+(this._s.mask&(1<<this._s.seed)?'seed blocked':'seed '+(Math.floor(this._s.seed/4)+1)+','+(this._s.seed%4+1))''',
'readonly region:number[];','export interface Value {mask:number;seed:number}')
add('pairing-shuttle','Pairing Shuttle','NO.82 • MAXIMUM BIPARTITE MATCHING',
'Permit or forbid actual pairings between three left and three right workshop labels. The shuttle traces a deterministic maximum one-to-one matching.',
'Nine edges in row-first left A/B/C to right X/Y/Z; bitmask 0–511. Exhaustive bounded search chooses the maximum cardinality and lexicographically smallest ordered pair list on ties. Matches are one-to-one; unused permitted edges are faint, chosen edges are solid.',
273,
'<div class="row" id="edges" aria-label="Permitted pairings"></div><button type="button" id="clear">Clear permits</button>',
'',
'.plot line.permitted{stroke:#8b7458;stroke-dasharray:3 3;stroke-width:1.4}.plot line.chosen{stroke:#d5a767;stroke-width:3.3}.plot .peg{fill:#e4cb99;stroke:#775738}.plot .row-label{font-size:15px}.row#edges{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px}button[aria-pressed=true]{background:#704832;color:#fff1d6}',
'''get matching(){let best=[];const visit=(i,used,cur)=>{if(i===3){if(cur.length>best.length||cur.length===best.length&&JSON.stringify(cur)<JSON.stringify(best))best=cur.map(p=>p.slice());return}for(let j=0;j<3;j++)if(!(used&(1<<j))&&(this._s&(1<<(i*3+j))))visit(i+1,used|(1<<j),[...cur,[i,j]]);visit(i+1,used,cur)};visit(0,0,[]);return best}''',
'''return integer(v,0,511)''',
'''const wrap=this.el('edges');if(!wrap.children.length)for(let i=0;i<9;i++){const b=document.createElement('button');b.type='button';b.id='e'+i;b.textContent='ABC'[Math.floor(i/3)]+'–'+'XYZ'[i%3];wrap.append(b)}for(let i=0;i<9;i++)this.on('e'+i,'click',()=>this.commit(this._s^(1<<i),'permit-'+i));this.on('clear','click',()=>this.commit(0,'clear'))''',
'''const m=this.matching;this.clearMarks();for(let i=0;i<9;i++){const a=Math.floor(i/3),b=i%3,on=Boolean(this._s&(1<<i));if(on)this.line(22,29+a*21,78,29+b*21,{class:m.some(([x,y])=>x===a&&y===b)?'chosen':'permitted','data-pair':i});this.el('e'+i)?.setAttribute('aria-pressed',String(on))}for(let i=0;i<3;i++){for(const [side,x,string] of [[0,22,'ABC'],[1,78,'XYZ']]){const [cx,cy]=this.point(x,29+i*21);this.node('circle',{cx,cy,r:5.3,class:'peg','data-anchor':side+':'+i});this.label(x+(side?9:-9),29+i*21,string[i],{class:'row-label'})}}this.place(17+m.length*22,85,24,11);this.el('clear').disabled=this.disabled||!this._s;this.status.textContent=m.length+' matches'+(m.length?': '+m.map(([a,b])=>'ABC'[a]+'–'+'XYZ'[b]).join(', '):'')''',
'readonly matching:number[][];','export type Value=number;')
add('prefix-ledger','Prefix Ledger','NO.83 • PREFIX-SUM RANGE PROOF',
'Edit five signed amounts and select an inclusive range. The actual cumulative totals and exact range sum appear in the original paper ledger, with the slider moving over the end column.',
'Five signed integers -9 through 9; start/end zero-based 0–4, normalize orders them. Prefix includes initial zero; sum is prefix[end+1]-prefix[start]. Endpoint edits reconcile the opposite end if crossed.',
{'values':[3,-2,4,1,-1],'start':1,'end':3},
'<div class="row"><label>Entry 1<input id="v0" type="number" min="-9" max="9"></label><label>Entry 2<input id="v1" type="number" min="-9" max="9"></label><label>Entry 3<input id="v2" type="number" min="-9" max="9"></label><label>Entry 4<input id="v3" type="number" min="-9" max="9"></label><label>Entry 5<input id="v4" type="number" min="-9" max="9"></label></div><div class="row"><label>Range start<input id="start" type="number" min="1" max="5"></label><label>Range end<input id="end" type="number" min="1" max="5"></label></div>',
'',
'.plot .record{fill:#e4d1a8;stroke:#88704d}.plot .included{fill:#bd8e4e;stroke:#78502d}.plot .ledger{fill:#352619;stroke:none;font-size:17px}.plot .total{fill:#2c2118;stroke:none;font-size:12px}',
'''get prefix(){const p=[0];for(const x of this._s.values)p.push(p.at(-1)+x);return p}get sum(){const p=this.prefix;return p[this._s.end+1]-p[this._s.start]}''',
'''const values=Array.from({length:5},(_,i)=>integer(v?.values?.[i]??0,-9,9)),a=integer(v?.start,0,4),b=integer(v?.end,0,4);return{values,start:Math.min(a,b),end:Math.max(a,b)}''',
'''for(let i=0;i<5;i++)this.on('v'+i,'input',()=>{const values=this._s.values.slice();values[i]=this.el('v'+i).value;this.commit({...this._s,values},'entry-'+i)});this.on('start','input',()=>{const a=integer(Number(this.el('start').value)-1,0,4);this.commit({...this._s,start:a,end:Math.max(a,this._s.end)},'start')});this.on('end','input',()=>{const b=integer(Number(this.el('end').value)-1,0,4);this.commit({...this._s,end:b,start:Math.min(b,this._s.start)},'end')})''',
'''this.clearMarks();const p=this.prefix;for(let i=0;i<5;i++){setInput(this.el('v'+i),this._s.values[i]);const x=15+i*14;this.box(x,25,13,40,{class:i>=this._s.start&&i<=this._s.end?'included':'record','data-index':i});this.label(x+6.5,37,this._s.values[i],{class:'ledger'});this.label(x+6.5,54,p[i+1],{class:'total'})}setInput(this.el('start'),this._s.start+1);setInput(this.el('end'),this._s.end+1);this.placePivot(21.5+this._s.end*14,77,26,344/129,.33,.55);this.status.textContent='Prefix '+p.join(', ')+' • inclusive sum '+this.sum''',
'readonly prefix:number[];readonly sum:number;','export interface Value {values:number[];start:number;end:number}')
add('remainder-wheel','Remainder Wheel','NO.84 • LINEAR CONGRUENCE',
'Choose coefficient, remainder and modulus. The dark wood wheel marks every exact local solution of a·x ≡ b mod m; the brass pointer turns toward the first solution.',
'Coefficient 0–24, remainder 0–24, modulus 2–12. Returns all x from 0 through m−1 satisfying (a*x)%m===b%m. The zero coefficient and impossible cases are handled. Educational arithmetic only, not authentication or cryptography.',
{'a':4,'b':2,'m':6},
'<div class="row"><label>Coefficient A<input id="a" type="number" min="0" max="24"></label><label>Remainder B<input id="b" type="number" min="0" max="24"></label><label>Modulus M<input id="m" type="number" min="2" max="12"></label></div>',
'',
'.plot .mark{font-size:13px}.plot .sol{fill:#f7d59a;stroke:#674723;stroke-width:1.2}.plot .unsol{fill:#5d4937;stroke:#a27c4f;stroke-width:1}.plot .center{fill:#f8d8a3;font-size:14px}',
'''get solutions(){const {a,b,m}=this._s;return Array.from({length:m},(_,i)=>i).filter(x=>(a*x)%m===b%m)}''',
'''return{a:integer(v?.a,0,24),b:integer(v?.b,0,24),m:integer(v?.m,2,12)}''',
'''for(const k of ['a','b','m'])this.on(k,'input',()=>this.commit({...this._s,[k]:this.el(k).value},k))''',
'''for(const k of ['a','b','m'])setInput(this.el(k),this._s[k]);this.clearMarks();const sol=this.solutions,m=this._s.m,center=this.point(50,50),r=Math.min(this._w,this._h)*.32;for(let i=0;i<m;i++){const t=i*2*Math.PI/m-Math.PI/2,cx=center[0]+r*Math.cos(t),cy=center[1]+r*Math.sin(t);this.node('circle',{cx,cy,r:8,class:sol.includes(i)?'sol':'unsol','data-residue':i});this.node('text',{x:cx,y:cy,class:'mark',fill:sol.includes(i)?'#372413':'#fff1d5'},i)}const i=sol[0]??0,turn=i*360/m-90;this.placePivot(50,50,39*Math.min(this._w,this._h)/this._w,360/70,.15,.49,turn);this.el('mechanism').style.opacity=sol.length?'1':'.25';this.status.textContent=this._s.a+'·x ≡ '+this._s.b+' (mod '+m+') • '+(sol.length?'solutions '+sol.join(', '):'no solution')''',
'readonly solutions:number[];','export interface Value {a:number;b:number;m:number}')
add('search-caliper','Search Caliper','NO.85 • BINARY LOWER BOUND',
'Choose a lookup value; the sliding brass loupe follows the final insertion boundary of a real binary search over a fixed sorted collection, with the probe trace visible.',
'Target integer 0–30. Fixed sorted set [2,5,5,9,14,18,24,24]. Standard half-open binary lower bound returns first index with item ≥ target or 8 if absent, with actual visited midpoints. Exact match is separate from insertion index.',
12,
'<label>Lookup value<input id="target" type="number" min="0" max="30"></label><div class="row"><button id="minus" type="button">Previous target</button><button id="plus" type="button">Next target</button></div>',
'',
'.plot .search-item{fill:#c5a475;stroke:#75532d}.plot .probe{fill:#eed09a;stroke:#825b35}.plot .value{fill:#382616;stroke:none;font-size:19px}.plot .boundary{stroke:#f9cf80;stroke-width:4}.plot .trace{font-size:14px}',
'''get items(){return[2,5,5,9,14,18,24,24]}get search(){const a=this.items,trace=[];let lo=0,hi=a.length;while(lo<hi){const mid=Math.floor((lo+hi)/2);trace.push(mid);if(a[mid]<this._s)lo=mid+1;else hi=mid}return{index:lo,found:a[lo]===this._s,trace}}''',
'''return integer(v,0,30)''',
'''this.on('target','input',()=>this.commit(this.el('target').value,'target'));this.on('minus','click',()=>this.commit(this._s-1,'previous'));this.on('plus','click',()=>this.commit(this._s+1,'next'))''',
'''setInput(this.el('target'),this._s);const r=this.search;this.clearMarks();for(let i=0;i<8;i++){const x=12+i*9.5;this.box(x,34,9,25,{class:r.trace.includes(i)?'probe':'search-item','data-item':i});this.label(x+4.5,46.5,this.items[i],{class:'value'})}const boundary=11.75+r.index*9.5;this.line(boundary,30,boundary,63,{class:'boundary','data-boundary':r.index});this.placePivot(boundary,70,25,325/107,.16,.5,r.index>=5?180:0);this.label(50,21,'Trace '+r.trace.join(' → '),{class:'trace'});this.el('minus').disabled=this.disabled||!this._s;this.el('plus').disabled=this.disabled||this._s===30;this.status.textContent='Insertion index '+r.index+' • '+(r.found?'exact match':'no exact match')+' • probes '+r.trace.join(', ')''',
'readonly items:number[];readonly search:{index:number;found:boolean;trace:number[]};','export type Value=number;')
add('kernel-press','Kernel Press','NO.86 • WEIGHTED STENCIL SUM',
'Edit nine actual small values and choose a fixed three-by-three coefficient stencil. The brass press tracks the signed weighted sum, and the signed weighted sum is computed locally.',
'Nine integers −3 through 3 in row-major order; kernel identity(center), cross (center plus four neighbors), horizontal edge (left−1/right+1), or sharpen (center5, orthogonal −1). Output is the exact dot product of nine values with weights, no external image processing.',
{'cells':[1,0,2,-1,3,1,0,-2,2],'kernel':'cross'},
'<label>Weight stencil<select id="kernel"><option>identity</option><option>cross</option><option>horizontal edge</option><option>sharpen</option></select></label><div class="row" id="cells" aria-label="Stencil values"></div>',
'',
'.plot .cell{fill:#957249;stroke:#ad9569}.plot .nonzero{fill:#deb57b;stroke:#6a4628}.plot .value{fill:#2b1c11;stroke:none;font-size:15px}.plot .weight{font-size:10px}.row#cells{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:3px}.row#cells label{min-width:0}',
'''get weights(){return{identity:[0,0,0,0,1,0,0,0,0],cross:[0,1,0,1,1,1,0,1,0],'horizontal edge':[-1,0,1,-1,0,1,-1,0,1],sharpen:[0,-1,0,-1,5,-1,0,-1,0]}[this._s.kernel]}get result(){return this._s.cells.reduce((n,x,i)=>n+x*this.weights[i],0)}''',
'''return{cells:Array.from({length:9},(_,i)=>integer(v?.cells?.[i]??0,-3,3)),kernel:['identity','cross','horizontal edge','sharpen'].includes(v?.kernel)?v.kernel:'identity'}''',
'''const wrap=this.el('cells');if(!wrap.children.length)for(let i=0;i<9;i++){const l=document.createElement('label'),n=document.createElement('input');l.textContent='Cell '+(Math.floor(i/3)+1)+','+(i%3+1);n.type='number';n.min='-3';n.max='3';n.id='c'+i;l.append(n);wrap.append(l)}this.on('kernel','change',()=>this.commit({...this._s,kernel:this.el('kernel').value},'kernel'));for(let i=0;i<9;i++)this.on('c'+i,'input',()=>{const cells=this._s.cells.slice();cells[i]=this.el('c'+i).value;this.commit({...this._s,cells},'cell-'+i)})''',
'''setInput(this.el('kernel'),this._s.kernel);this.clearMarks();const w=this.weights;for(let i=0;i<9;i++){setInput(this.el('c'+i),this._s.cells[i]);const x=25+i%3*16,y=19+Math.floor(i/3)*18;this.box(x,y,15,17,{class:w[i]?'nonzero':'cell','data-cell':i});this.label(x+7.5,y+6,this._s.cells[i],{class:'value'});this.label(x+7.5,y+13,'×'+w[i],{class:'weight'})}this.place(50,82-this.result/27*6,24,16);this.status.textContent='Weighted sum '+this.result+' • '+this._s.kernel+' stencil' ''',
'readonly weights:number[];readonly result:number;','export interface Value {cells:number[];kernel:"identity"|"cross"|"horizontal edge"|"sharpen"}')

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
  data=(ROOT/'art/layers-k'/f"{s['slug']}-{kind}.webp").read_bytes();urls.append('data:image/webp;base64,'+base64.b64encode(data).decode())
 from PIL import Image
 width,height=Image.open(ROOT/'art/layers-k'/f"{s['slug']}-frame.webp").size
 svg=f'<svg class="plot overlay" id="plot" viewBox="0 0 {width} {height}" preserveAspectRatio="xMidYMid meet" aria-hidden="true"><g id="marks"></g><image class="mechanism" part="mechanism" id="mechanism" href="{urls[1]}" /></svg>'
 tmpl=f'<style>{CSS}{s["style"]}</style><article part="control"><div class="serial">{s["serial"]}</div><h2><slot name="label">{s["title"]}</slot></h2><div class="stage" part="stage"><img class="base" alt="" src="{urls[0]}">{svg}</div><div class="fields" part="fields">{s["fields"]}</div><output id="status" part="status" role="status" aria-live="polite"></output></article>'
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
 (folder/'demo.html').write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{s["title"]} — Threadwing</title><style>body{{margin:auto;max-width:58rem;padding:20px;background:#eee1ca;color:#443428;font-family:Georgia,serif}}form{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,19rem),1fr));gap:24px}}a{{color:#784830}}button{{padding:10px}}</style><a href="../../index.html">← Workshop folio K</a><h1>{s["title"]}</h1><p>{html.escape(s["description"])}</p><form><{s["tag"]} name="choice"></{s["tag"]}><{s["tag"]} name="companion"></{s["tag"]}><button type="reset">Reset form</button></form><script type="module" src="./index.js?v={ver}"></script></html>')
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

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio K contracts](../../docs/folio-k/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
''')
 (folder/'NOTICE.md').write_text('Original native code and independently generated transparent alpha artwork for Threadwing Folio K. New original Folio K source. No third-party image, character, music or external data. No code or artwork license grant/public package asserted.\n')
 catalog.append({'slug':s['slug'],'tag':s['tag'],'title':s['title'],'serial':s['serial'],'description':s['description'],'keys':[s['slug']+'-frame',s['slug']+'-mechanism'],'example':f'<{s["tag"]} name="choice"></{s["tag"]}>','api':s['contract'],'versionKey':ver})
(ROOT/'catalog-expansion-k.json').write_text(json.dumps({'target':219,'priorLive':78,'expansionImplemented':8,'expansionLive':0,'components':catalog},indent=2,ensure_ascii=False)+'\n')
print('generated',len(catalog),'standalone native modules')
