"""Generate eight standalone native elements; no dependency imports at runtime."""
from pathlib import Path
import json,base64,html,re,hashlib
ROOT=Path(__file__).resolve().parents[1]
SPECS=[]
def add(slug,title,serial,description,contract,initial,fields,overlay,style,extra,normalize,bind,draw,props,typ):
 SPECS.append(dict(slug=slug,title=title,tag='tw-'+slug,serial=serial,description=description,contract=contract,initial=initial,fields=fields,overlay=overlay,style=style,extra=extra,normalize=normalize,bind=bind,draw=draw,props=props,typ=typ))
add('carry-rack','Carry Rack','NO.87 • DECIMAL COLUMN CARRY',
'Edit two whole local counts. The paper rack shows the real decimal addition columns and outgoing carries, with a brass pointer moving to the highest carried column.',
'Two whole integers 0–999; addition is exact. The columns are units, tens, hundreds and result-overflow thousands. Each column returns both input digits, incoming carry, result digit and outgoing carry. Educational integer arithmetic, not currency.',
{'a':178,'b':256},
'<div class="row"><label>First count<input id="a" type="number" min="0" max="999"></label><label>Second count<input id="b" type="number" min="0" max="999"></label></div>',
'',
'.plot .paper{fill:#e8d3a8;stroke:#866343}.plot .digit{fill:#3a2919;stroke:none;font-size:17px}.plot .carry{fill:#7a4528;stroke:none;font-size:12px}.plot .rule{stroke:#755234;stroke-width:1.5}',
'''get sum(){return this._s.a+this._s.b}get columns(){let carry=0;return Array.from({length:4},(_,i)=>{const a=Math.floor(this._s.a/10**i)%10,b=Math.floor(this._s.b/10**i)%10,incoming=carry,t=a+b+incoming;carry=Math.floor(t/10);return{a,b,incoming,digit:t%10,outgoing:carry}})}''',
'''return{a:integer(v?.a,0,999),b:integer(v?.b,0,999)}''',
'''for(const k of ['a','b'])this.on(k,'input',()=>this.commit({...this._s,[k]:this.el(k).value},k))''',
'''for(const k of ['a','b'])setInput(this.el(k),this._s[k]);this.clearMarks();const cols=this.columns;for(let i=0;i<4;i++){const x=73-i*14,c=cols[i];this.box(x-5.7,23,11.4,51,{class:'paper','data-column':i});this.label(x,29,c.incoming?'+1':'',{class:'carry'});this.label(x,40,c.a,{class:'digit'});this.label(x,50,c.b,{class:'digit'});this.line(x-4.8,56,x+4.8,56,{class:'rule'});this.label(x,65,c.digit,{class:'digit'});if(c.outgoing)this.label(x-7,19,'↖',{class:'carry','data-carry':i})}const hi=cols.map(c=>c.outgoing).lastIndexOf(1);this.placePivot(hi<0?83:73-hi*14,76,9,296/131,.96,.5,-90);this.status.textContent=this._s.a+' + '+this._s.b+' = '+this.sum+' • outgoing carries '+cols.slice(0,3).map(c=>c.outgoing).join(', ')''',
'readonly sum:number;readonly columns:ReadonlyArray<{a:number;b:number;incoming:number;digit:number;outgoing:number}>;','export interface Value {a:number;b:number}')
add('mirror-stencil','Mirror Stencil','NO.88 • REFLECTION SYMMETRY',
'Edit a sixteen-cell pattern and choose its reflection axis. Actual mismatched pairs glow on the slate; mirror repair copies the canonical half of the board to its reflected counterpart.',
'Mask 0–65535, row-first four-by-four; axis vertical left/right, horizontal top/bottom or main diagonal. Each unordered reflected pair is counted once; cells on the diagonal are invariant. Repair copies the lower-index cell to its partner, then symmetry is exact.',
{'mask':33,'axis':'vertical'},
'<label>Reflection axis<select id="axis"><option>vertical</option><option>horizontal</option><option>diagonal</option></select></label><div class="row" id="cells" aria-label="Stencil pattern"></div><div class="row"><button id="mirror" type="button">Mirror repair</button><button id="clear" type="button">Clear pattern</button></div>',
'',
'.plot .empty{fill:#705840;stroke:#a48458}.plot .ink{fill:#ddad67;stroke:#755333}.plot .mismatch{stroke:#f4be80;stroke-width:3}.plot .axis{stroke:#fff0b5;stroke-width:2.2;stroke-dasharray:4 3}.row#cells{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:3px}.row#cells button{padding:4px;min-height:36px}button[aria-pressed=true]{background:#704832;color:#fff1d6}',
'''partner(i){const r=Math.floor(i/4),c=i%4;return this._s.axis==='vertical'?r*4+3-c:this._s.axis==='horizontal'?(3-r)*4+c:c*4+r}get mismatch(){const a=[];for(let i=0;i<16;i++){const j=this.partner(i);if(i<j&&Boolean(this._s.mask&(1<<i))!==Boolean(this._s.mask&(1<<j)))a.push([i,j])}return a}get repaired(){let m=this._s.mask;for(let i=0;i<16;i++){const j=this.partner(i);if(i<j){if(m&(1<<i))m|=1<<j;else m&=~(1<<j)}}return m}''',
'''return{mask:integer(v?.mask,0,65535),axis:['vertical','horizontal','diagonal'].includes(v?.axis)?v.axis:'vertical'}''',
'''const wrap=this.el('cells');if(!wrap.children.length)for(let i=0;i<16;i++){const b=document.createElement('button');b.type='button';b.id='c'+i;b.textContent=(Math.floor(i/4)+1)+','+(i%4+1);b.setAttribute('aria-label','Pattern row '+(Math.floor(i/4)+1)+' column '+(i%4+1));wrap.append(b)}this.on('axis','change',()=>this.commit({...this._s,axis:this.el('axis').value},'axis'));for(let i=0;i<16;i++)this.on('c'+i,'click',()=>this.commit({...this._s,mask:this._s.mask^(1<<i)},'cell-'+i));this.on('mirror','click',()=>this.commit({...this._s,mask:this.repaired},'repair'));this.on('clear','click',()=>this.commit({...this._s,mask:0},'clear'))''',
'''setInput(this.el('axis'),this._s.axis);this.clearMarks();const bad=this.mismatch.flat();for(let i=0;i<16;i++){const on=Boolean(this._s.mask&(1<<i)),x=23+i%4*13.5,y=19+Math.floor(i/4)*15;this.box(x,y,12.5,14,{class:(on?'ink':'empty')+(bad.includes(i)?' mismatch':''),'data-cell':i});this.el('c'+i)?.setAttribute('aria-pressed',String(on))}if(this._s.axis==='vertical')this.line(49.5,16,49.5,79,{class:'axis','data-axis':'vertical'});else if(this._s.axis==='horizontal')this.line(20,48.5,80,48.5,{class:'axis','data-axis':'horizontal'});else this.line(23,19,77,79,{class:'axis','data-axis':'diagonal'});const first=bad[0],dock=first===undefined?(this._s.axis==='vertical'?[49.5,83]:this._s.axis==='horizontal'?[83,48.5]:[81,83]):[29.25+first%4*13.5,26+Math.floor(first/4)*15];this.placePivot(dock[0],dock[1],23,317/152,.23,.5,dock[0]>60?180:0);this.el('mirror').disabled=this.disabled||!bad.length;this.el('clear').disabled=this.disabled||!this._s.mask;const cell=i=>(Math.floor(i/4)+1)+','+(i%4+1);this.status.textContent=this.mismatch.length+' mismatched pairs • '+(bad.length?'not symmetric':'exact symmetry')+' on '+this._s.axis+' axis'+(bad.length?' • '+this.mismatch.map(([a,b])=>cell(a)+' ↔ '+cell(b)).join('; '):'') ''',
'readonly mismatch:number[][];readonly repaired:number;partner(index:number):number;','export interface Value {mask:number;axis:"vertical"|"horizontal"|"diagonal"}')
add('precedence-loom','Precedence Loom','NO.89 • DIRECTED DEPENDENCY ORDER',
'Toggle actual before/after dependencies between four workshop labels. The directed threads produce a real deterministic topological ordering; unresolved nodes are identified if dependencies cycle.',
'Twelve directed edges A→B, A→C, A→D, B→A…D→C in row-first order excluding self. Value mask 0–4095. Kahn removes the lowest available label first; the unresolved remainder includes cycle members and downstream blocked labels. Never claim unresolved nodes are all cycle members.',
19,
'<div class="row" id="edges" aria-label="Directed dependencies"></div><button id="clear" type="button">Clear dependencies</button>',
'',
'.plot .dependency{fill:none;stroke:#d8bb81;stroke-width:2.2}.plot .arrow{fill:#e8c98c;stroke:none}.plot .ordered{fill:#d6b580;stroke:#90653a;stroke-width:1.4}.plot .blocked{fill:#b9784c;stroke:#f2ca82;stroke-width:2}.plot .node-label{fill:#2e2317;stroke:none;font-size:15px}.row#edges{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px}button[aria-pressed=true]{background:#704832;color:#fff1d6}',
'''get links(){const all=[];for(let a=0;a<4;a++)for(let b=0;b<4;b++)if(a!==b)all.push([a,b]);return all.filter((_,i)=>this._s&(1<<i))}get ordering(){const rem=new Set([0,1,2,3]),order=[];while(rem.size){const next=[...rem].find(v=>!this.links.some(([a,b])=>b===v&&rem.has(a)));if(next===undefined)break;rem.delete(next);order.push('ABCD'[next])}return{order,unresolved:[...rem].map(x=>'ABCD'[x]),acyclic:rem.size===0}}''',
'''return integer(v,0,4095)''',
'''const wrap=this.el('edges');if(!wrap.children.length){let i=0;for(let a=0;a<4;a++)for(let b=0;b<4;b++)if(a!==b){const btn=document.createElement('button');btn.type='button';btn.id='e'+i++;btn.textContent='ABCD'[a]+'→'+'ABCD'[b];wrap.append(btn)}}for(let i=0;i<12;i++)this.on('e'+i,'click',()=>this.commit(this._s^(1<<i),'edge-'+i));this.on('clear','click',()=>this.commit(0,'clear'))''',
'''const result=this.ordering,links=this.links,positions=[[24,29],[76,29],[24,68],[76,68]].map(([x,y])=>this.point(x,y));this.clearMarks();for(const [a,b] of links){const p=positions[a],q=positions[b],dx=q[0]-p[0],dy=q[1]-p[1],length=Math.hypot(dx,dy),bend=links.some(([x,y])=>x===b&&y===a)?12:0,c=[(p[0]+q[0])/2-dy/length*bend,(p[1]+q[1])/2+dx/length*bend],vx=q[0]-c[0],vy=q[1]-c[1],n=Math.hypot(vx,vy),ux=vx/n,uy=vy/n,tip=[q[0]-ux*9,q[1]-uy*9],back=[tip[0]-ux*8,tip[1]-uy*8];this.node('path',{d:'M '+p.join(' ')+' Q '+c.join(' ')+' '+tip.join(' '),class:'dependency','data-edge':a+':'+b,'data-end':tip.join(',')});this.node('polygon',{points:[tip,[back[0]-uy*3,back[1]+ux*3],[back[0]+uy*3,back[1]-ux*3]].map(v=>v.join(',')).join(' '),class:'arrow'})}positions.forEach(([cx,cy],i)=>{this.node('circle',{cx,cy,r:9,class:result.unresolved.includes('ABCD'[i])?'blocked':'ordered','data-node':i});this.node('text',{x:cx,y:cy,class:'node-label'},'ABCD'[i])});for(let i=0;i<12;i++)this.el('e'+i)?.setAttribute('aria-pressed',String(Boolean(this._s&(1<<i))));this.place(16+result.order.length*16,85,18,15);this.el('clear').disabled=this.disabled||!this._s;this.status.textContent='Order '+(result.order.join(' → ')||'none')+' • '+(result.acyclic?'acyclic':'unresolved '+result.unresolved.join(', '))''',
'readonly links:number[][];readonly ordering:{order:string[];unresolved:string[];acyclic:boolean};','export type Value=number;')
add('huffman-tree','Huffman Tree','NO.90 • OPTIMAL PREFIX CODE',
'Set four local symbolic frequencies. The thread tree shows a deterministic minimum-weight merge; each actual prefix-free binary code and weighted code length updates.',
'Frequencies A–D from 0–9; zero excludes a symbol. Repeatedly merge lowest weights, ties by sorted lexical leaf keys; left edge 0 and right 1. Single symbol uses code 0; zero symbols yield empty codes and zero cost. Local educational prefix coding; no remote data.',
{'freq':[5,2,1,1]},
'<div class="row"><label>Weight A<input id="f0" type="number" min="0" max="9"></label><label>Weight B<input id="f1" type="number" min="0" max="9"></label><label>Weight C<input id="f2" type="number" min="0" max="9"></label><label>Weight D<input id="f3" type="number" min="0" max="9"></label></div>',
'',
'.plot .thread{stroke:#956738;stroke-width:2.4}.plot .branch{fill:#c69e65;stroke:#78542d}.plot .leaf{fill:#e5d0a5;stroke:#78542d}.plot .tree-text{fill:#33251a;stroke:none;font-size:14px}.plot .bit{fill:#573a20;stroke:none;font-size:13px}',
'''get tree(){const q=this._s.freq.flatMap((w,i)=>w?[{key:'ABCD'[i],weight:w,symbol:'ABCD'[i]}]:[]),sort=()=>q.sort((a,b)=>a.weight-b.weight||(a.key<b.key?-1:a.key>b.key?1:0));while(q.length>1){sort();const left=q.shift(),right=q.shift();q.push({key:[...left.key+right.key].sort().join(''),weight:left.weight+right.weight,left,right})}return q[0]??null}get codes(){const out={};const walk=(n,bits)=>{if(!n)return;if(n.symbol)out[n.symbol]=bits||'0';else{walk(n.left,bits+'0');walk(n.right,bits+'1')}};walk(this.tree,'');return Object.fromEntries(Object.entries(out).sort(([a],[b])=>a<b?-1:a>b?1:0))}get cost(){const codes=this.codes;return Object.entries(codes).reduce((s,[k,v])=>s+this._s.freq['ABCD'.indexOf(k)]*v.length,0)}''',
'''return{freq:Array.from({length:4},(_,i)=>integer(v?.freq?.[i]??0,0,9))}''',
'''for(let i=0;i<4;i++)this.on('f'+i,'input',()=>{const freq=this._s.freq.slice();freq[i]=this.el('f'+i).value;this.commit({freq},'weight-'+i)})''',
'''for(let i=0;i<4;i++)setInput(this.el('f'+i),this._s.freq[i]);this.clearMarks();const root=this.tree,coords=new Map;let leaf=0;const count=Object.keys(this.codes).length;const placeNode=(n,depth)=>{if(!n)return null;let x;if(n.symbol)x=count===1?50:19+leaf++*62/(count-1);else{x=(placeNode(n.left,depth+1)[0]+placeNode(n.right,depth+1)[0])/2}const p=[x,20+depth*18];coords.set(n,p);return p};if(root){placeNode(root,0);for(const [n,[x,y]] of coords){for(const [bit,c] of [['0',n.left],['1',n.right]])if(c){const q=coords.get(c);this.line(x,y,q[0],q[1],{class:'thread','data-branch':n.key+':'+bit});this.label((x+q[0])/2+(bit==='0'?-2:2),(y+q[1])/2,bit,{class:'bit'})}}for(const [n,[x,y]] of coords){const [cx,cy]=this.point(x,y);this.node('circle',{cx,cy,r:n.symbol?13:10,class:n.symbol?'leaf':'branch','data-weight':n.weight,'data-node-key':n.key});this.node('text',{x:cx,y:cy,class:'tree-text'},n.symbol?n.symbol+':'+n.weight:n.weight)}}else this.label(50,47,'No symbols');this.place(17+count*16,90,20,12);this.status.textContent='Codes '+(Object.entries(this.codes).map(([s,v])=>s+': '+v).join(' • ')||'none')+' • weighted bits '+this.cost''',
'readonly tree:unknown;readonly codes:Record<string,string>;readonly cost:number;','export interface Value {freq:number[]}')
add('affine-jig','Affine Jig','NO.91 • AFFINE COORDINATE TRANSFORM',
'Adjust two signed scales, shear and translation of an abstract unit square. The real transformed parallelogram and signed area are plotted, including collapsed and reflected shapes.',
'Scale X/Y, shear and translation X/Y each integer −2 to 2. For the fixed unit square vertices (0,0),(1,0),(1,1),(0,1), map (x,y) to (sx*x+shear*y+tx,sy*y+ty). Signed area equals sx*sy; zero is valid collapsed state, negative is reflection.',
{'sx':1,'sy':1,'shear':1,'tx':0,'ty':0},
'<div class="row"><label>Scale X<input id="sx" type="number" min="-2" max="2"></label><label>Scale Y<input id="sy" type="number" min="-2" max="2"></label><label>Shear<input id="shear" type="number" min="-2" max="2"></label><label>Translate X<input id="tx" type="number" min="-2" max="2"></label><label>Translate Y<input id="ty" type="number" min="-2" max="2"></label></div>',
'',
'.plot .axis{stroke:#8b755b;stroke-width:1.6}.plot .grid{stroke:#6e5a46;stroke-width:.7}.plot .shape{fill:#e0b35b66;stroke:#edc68a;stroke-width:2.7}.plot .vertex{fill:#f1d5a3;stroke:#956334;stroke-width:1.1}',
'''get vertices(){const {sx,sy,shear,tx,ty}=this._s;return[[0,0],[1,0],[1,1],[0,1]].map(([x,y])=>[sx*x+shear*y+tx,sy*y+ty])}get signedArea(){return (this._s.sx*this._s.sy)||0}''',
'''return Object.fromEntries(['sx','sy','shear','tx','ty'].map(k=>[k,integer(v?.[k],-2,2)]))''',
'''for(const k of ['sx','sy','shear','tx','ty'])this.on(k,'input',()=>this.commit({...this._s,[k]:this.el(k).value},k))''',
'''for(const k of ['sx','sy','shear','tx','ty'])setInput(this.el(k),this._s[k]);this.clearMarks();const scale=Math.min(this._w*.67/12,this._h*.64/8),center=this.point(50,48),map=([x,y])=>[center[0]+x*scale,center[1]-y*scale];for(let i=-6;i<=6;i++){const a=map([i,-4]),b=map([i,4]);this.node('line',{x1:a[0],y1:a[1],x2:b[0],y2:b[1],class:i?'grid':'axis'})}for(let i=-4;i<=4;i++){const a=map([-6,i]),b=map([6,i]);this.node('line',{x1:a[0],y1:a[1],x2:b[0],y2:b[1],class:i?'grid':'axis'})}const p=this.vertices.map(map);this.node('polygon',{class:'shape','data-shape':'',points:p.map(a=>a.join(',')).join(' ')});p.forEach(([cx,cy],i)=>this.node('circle',{cx,cy,r:3.8,class:'vertex','data-vertex':i}));this.placePivot(p[2][0]/this._w*100,p[2][1]/this._h*100,15,256/134,.96,.5);this.status.textContent='Vertices '+this.vertices.map(x=>'('+x.join(',')+')').join(' ')+' • signed area '+this.signedArea+(this.signedArea===0?' (collapsed)':this.signedArea<0?' (reflected)':'')''',
'readonly vertices:number[][];readonly signedArea:number;','export interface Value {sx:number;sy:number;shear:number;tx:number;ty:number}')
add('quartile-press','Quartile Press','NO.92 • SEVEN-POINT BOX PROOF',
'Edit seven actual values. A real box-and-whisker plot gives minimum, lower quartile, median, upper quartile and maximum; the brass slider follows the median.',
'Seven integers 0–20. Sort ascending. For seven samples, min is index0, lower quartile index1, median index3, upper quartile index5, max index6 (median excluded from each half). Ties retained; quartile method defined explicitly.',
[2,5,4,8,11,17,12],
'<div class="row" id="values" aria-label="Seven sample values"></div>',
'',
'.plot .axis{stroke:#be9b62;stroke-width:1.5}.plot .boxplot{fill:#9b7040;stroke:#f1ce8b;stroke-width:2}.plot .whisker{stroke:#ebc581;stroke-width:2.6}.plot .median{stroke:#fff0a3;stroke-width:3}.plot .tick{font-size:11px}.row#values{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px}.row#values label{min-width:0}',
'''get sorted(){return this._s.slice().sort((a,b)=>a-b)}get summary(){const s=this.sorted;return{min:s[0],q1:s[1],median:s[3],q3:s[5],max:s[6]}}''',
'''return Array.from({length:7},(_,i)=>integer(v?.[i]??0,0,20))''',
'''const wrap=this.el('values');if(!wrap.children.length)for(let i=0;i<7;i++){const l=document.createElement('label'),n=document.createElement('input');l.textContent='Value '+(i+1);n.type='number';n.min='0';n.max='20';n.id='v'+i;l.append(n);wrap.append(l)}for(let i=0;i<7;i++)this.on('v'+i,'input',()=>{const a=this._s.slice();a[i]=this.el('v'+i).value;this.commit(a,'value-'+i)})''',
'''for(let i=0;i<7;i++)setInput(this.el('v'+i),this._s[i]);this.clearMarks();const s=this.summary,x=v=>13+v*3.7;this.line(13,67,87,67,{class:'axis'});for(let i=0;i<=20;i+=5){this.line(x(i),65,x(i),69,{class:'axis'});this.label(x(i),75,i,{class:'tick'})}this.line(x(s.min),45,x(s.q1),45,{class:'whisker'});this.line(x(s.q3),45,x(s.max),45,{class:'whisker'});for(const v of [s.min,s.max])this.line(x(v),36,x(v),54,{class:'whisker'});if(s.q1===s.q3)this.line(x(s.q1),31,x(s.q1),59,{class:'boxplot','data-quartiles':s.q1+','+s.q3});else this.box(x(s.q1),31,x(s.q3)-x(s.q1),28,{class:'boxplot','data-quartiles':s.q1+','+s.q3});this.line(x(s.median),30,x(s.median),60,{class:'median','data-median':s.median});this.place(x(s.median),20,16,17);this.status.textContent='Minimum '+s.min+' • Q1 '+s.q1+' • median '+s.median+' • Q3 '+s.q3+' • maximum '+s.max''',
'readonly sorted:number[];readonly summary:{min:number;q1:number;median:number;q3:number;max:number};','export type Value=number[];')
add('latin-folio','Latin Folio','NO.93 • ROW AND COLUMN CONFLICTS',
'Fill a local four-by-four Latin pattern. The proof stamp follows the first conflicting row; duplicate symbols in any row or column are identified, and a complete conflict-free square is recognized.',
'Sixteen row-first values 0–4, with zero empty. Conflicts are all nonzero cells sharing the same symbol in a row or column. Complete means no zeros and no conflicts. Duplicate conflicts set native custom validity; a partial conflict-free square is a valid draft.',
[1,2,0,0,2,1,0,0,0,0,1,2,0,0,2,1],
'<div class="row" id="cells" aria-label="Latin pattern cells"></div><button id="clear" type="button">Clear folio</button>',
'',
'.plot .cell{fill:#d8c39c;stroke:#806343}.plot .conflict{fill:#b66f52;stroke:#842f23;stroke-width:2.1}.plot .number{fill:#302217;stroke:none;font-size:17px}.row#cells{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:4px}.row#cells label{min-width:0}',
'''get conflicts(){const out=new Set;for(let i=0;i<16;i++)for(let j=i+1;j<16;j++)if(this._s[i]&&this._s[i]===this._s[j]&&(Math.floor(i/4)===Math.floor(j/4)||i%4===j%4)){out.add(i);out.add(j)}return [...out].sort((a,b)=>a-b)}get complete(){return this._s.every(Boolean)&&this.conflicts.length===0}validate(){if(!this.conflicts.length)this.internals.setValidity({});else{const anchor=this.el('c'+this.conflicts[0]);if(anchor)this.internals.setValidity({customError:true},'A row or column contains a repeated symbol',anchor);else this.internals.setValidity({customError:true},'A row or column contains a repeated symbol')}}''',
'''return Array.from({length:16},(_,i)=>integer(v?.[i]??0,0,4))''',
'''const wrap=this.el('cells');if(!wrap.children.length)for(let i=0;i<16;i++){const l=document.createElement('label'),n=document.createElement('select');l.textContent='Cell '+(Math.floor(i/4)+1)+','+(i%4+1);n.id='c'+i;for(let j=0;j<5;j++){const o=document.createElement('option');o.value=String(j);o.textContent=j?String(j):'—';n.append(o)}l.append(n);wrap.append(l)}for(let i=0;i<16;i++)this.on('c'+i,'change',()=>{const a=this._s.slice();a[i]=this.el('c'+i).value;this.commit(a,'cell-'+i)});this.on('clear','click',()=>this.commit(Array(16).fill(0),'clear'))''',
'''this.clearMarks();const bad=this.conflicts;for(let i=0;i<16;i++){setInput(this.el('c'+i),this._s[i]);this.el('c'+i)?.setAttribute('aria-invalid',String(bad.includes(i)));const x=20+i%4*14,y=19+Math.floor(i/4)*15;this.box(x,y,13,14,{class:bad.includes(i)?'conflict':'cell','data-cell':i});this.label(x+6.5,y+7,this._s[i]||'·',{class:'number'})}this.place(84,bad.length?26+Math.floor(bad[0]/4)*15:84,15,16);this.el('clear').disabled=this.disabled||!this._s.some(Boolean);this.status.textContent=(this.complete?'Complete Latin square':bad.length?bad.length+' conflicting cells: '+bad.map(i=>(Math.floor(i/4)+1)+','+(i%4+1)).join('; '):'Conflict-free draft')+' • '+this._s.filter(Boolean).length+' of 16 filled' ''',
'readonly conflicts:number[];readonly complete:boolean;','export type Value=number[];')
add('cycle-spool','Cycle Spool','NO.94 • FOUR-SLOT CIRCULAR RETENTION',
'Write a numeric workshop tag into the rotating four-slot spool. Real bounded circular retention overwrites the oldest tag when full, and the winding arm points to the exact next slot.',
'Items are the oldest-to-newest last four integers 0–99, cursor is the next physical slot 0–3. Non-full normalization chooses cursor equal to size; full allows any cursor. Write appends the number, evicts oldest if necessary and advances cursor modulo four; clear resets empty state.',
{'items':[12,34,56],'cursor':3},
'<div class="row"><label>Tag to write<input id="tag" type="number" min="0" max="99" value="78"></label><button id="write" type="button">Write tag</button></div><button id="clear" type="button">Clear spool</button>',
'',
'.plot .slot{fill:#a27e52;stroke:#695031;stroke-width:1.6}.plot .occupied{fill:#e0bd83;stroke:#79532d}.plot .next{stroke:#f4d48a;stroke-width:3}.plot .tag{fill:#352414;stroke:none;font-size:15px}',
'''get slots(){const a=Array(4).fill(null),n=this._s.items.length;for(let i=0;i<n;i++)a[(this._s.cursor-n+i+4)%4]=this._s.items[i];return a}get nextSlot(){return this._s.cursor}''',
'''const items=(Array.isArray(v?.items)?v.items:[]).slice(-4).map(x=>integer(x,0,99));return{items,cursor:items.length<4?items.length:integer(v?.cursor,0,3)}''',
'''this.on('write','click',()=>this.commit({items:[...this._s.items,integer(this.el('tag').value,0,99)].slice(-4),cursor:(this._s.cursor+1)%4},'write'));this.on('clear','click',()=>this.commit({items:[],cursor:0},'clear'))''',
'''this.clearMarks();const s=this.slots,center=this.point(50,50),radius=Math.min(this._w,this._h)*.29;for(let i=0;i<4;i++){const angle=i*Math.PI/2-Math.PI/2,cx=center[0]+radius*Math.cos(angle),cy=center[1]+radius*Math.sin(angle);this.node('circle',{cx,cy,r:13,class:(s[i]===null?'slot':'occupied')+(i===this._s.cursor?' next':''),'data-slot':i});this.node('text',{x:cx,y:cy,class:'tag'},s[i]===null?'—':s[i])}const desired=this._s.cursor*90-90,current=this._turn??desired;this._turn=current+(((desired-current)%360+540)%360-180);this.placePivot(50,50,37*Math.min(this._w,this._h)/this._w,345/132,.18,.30,this._turn);this.el('clear').disabled=this.disabled||!this._s.items.length;this.status.textContent='Oldest to newest '+(this._s.items.join(', ')||'empty')+' • next slot '+(this._s.cursor+1)''',
'readonly slots:(number|null)[];readonly nextSlot:number;','export interface Value {items:number[];cursor:number}')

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
  data=(ROOT/'art/layers-l'/f"{s['slug']}-{kind}.webp").read_bytes();urls.append('data:image/webp;base64,'+base64.b64encode(data).decode())
 from PIL import Image
 width,height=Image.open(ROOT/'art/layers-l'/f"{s['slug']}-frame.webp").size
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
 (folder/'demo.html').write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{s["title"]} — Threadwing</title><style>body{{margin:auto;max-width:58rem;padding:20px;background:#eee1ca;color:#443428;font-family:Georgia,serif}}form{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,19rem),1fr));gap:24px}}a{{color:#784830}}button{{padding:10px}}</style><a href="../../index.html">← Workshop folio L</a><h1>{s["title"]}</h1><p>{html.escape(s["description"])}</p><form><{s["tag"]} name="choice"></{s["tag"]}><{s["tag"]} name="companion"></{s["tag"]}><button type="reset">Reset form</button></form><script type="module" src="./index.js?v={ver}"></script></html>')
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

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio L contracts](../../docs/folio-l/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
''')
 (folder/'NOTICE.md').write_text('Original native code and independently generated transparent alpha artwork for Threadwing Folio L. New original Folio L source. No third-party image, character, music or external data. No code or artwork license grant/public package asserted.\n')
 catalog.append({'slug':s['slug'],'tag':s['tag'],'title':s['title'],'serial':s['serial'],'description':s['description'],'keys':[s['slug']+'-frame',s['slug']+'-mechanism'],'example':f'<{s["tag"]} name="choice"></{s["tag"]}>','api':s['contract'],'versionKey':ver})
(ROOT/'catalog-expansion-l.json').write_text(json.dumps({'target':219,'priorLive':86,'expansionImplemented':8,'expansionLive':0,'components':catalog},indent=2,ensure_ascii=False)+'\n')
print('generated',len(catalog),'standalone native modules')
