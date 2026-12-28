"""Generate eight standalone native elements; no dependency imports at runtime."""
from pathlib import Path
import json,base64,html,re,hashlib
ROOT=Path(__file__).resolve().parents[1]
SPECS=[]
def add(slug,title,serial,description,contract,initial,fields,overlay,style,extra,normalize,bind,draw,props,typ):
 SPECS.append(dict(slug=slug,title=title,tag='tw-'+slug,serial=serial,description=description,contract=contract,initial=initial,fields=fields,overlay=overlay,style=style,extra=extra,normalize=normalize,bind=bind,draw=draw,props=props,typ=typ))
add('route-stage','Route Stage','NO.95 • WEIGHTED SHORTEST PATH',
'Set local connection costs between five prop labels and select endpoints. The brass carriage moves along the route-length rail as the actual cheapest route is highlighted; separate cords register to the real graph nodes.',
'Five labels A–E; seven undirected links AB, AC, BD, CD, BC, CE, DE; cost 0 disables edge, 1–9 enables weight. Dijkstra chooses minimum cost and lexical path on equal totals. Source=destination costs zero, disconnected returns null. Not real navigation.',
{'weights':[2,4,3,2,1,6,1],'from':'A','to':'E'},
'<div class="row"><label>Origin<select id="from"><option>A</option><option>B</option><option>C</option><option>D</option><option>E</option></select></label><label>Destination<select id="to"><option>A</option><option>B</option><option>C</option><option>D</option><option>E</option></select></label></div><div class="row" id="weights" aria-label="Connection costs"></div>',
'',
'.plot .route{stroke:#f5cc80;stroke-width:3.4}.plot .edge{stroke:#937a58;stroke-width:1.5}.plot .node{fill:#c7a477;stroke:#705030}.plot .selected{fill:#f2c986;stroke:#754822;stroke-width:2}.plot .node-text{fill:#2a251b;stroke:none;font-size:13px}.plot .cost{fill:#ffedbf;stroke:#49321f;font-size:12px}.plot .route-rail{stroke:#c09a63;stroke-width:1.8}.plot .rail-tick{fill:#ba985f;stroke:#6c4e2e}.row#weights{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px}.row#weights label{min-width:0}',
'''get edges(){return [[0,1],[0,2],[1,3],[2,3],[1,2],[2,4],[3,4]]}get outcome(){const start='ABCDE'.indexOf(this._s.from),end='ABCDE'.indexOf(this._s.to),dist=Array(5).fill(Infinity),paths=Array(5).fill(''),used=new Set;dist[start]=0;paths[start]=this._s.from;while(used.size<5){const q=[0,1,2,3,4].filter(i=>!used.has(i)&&Number.isFinite(dist[i])).sort((a,b)=>dist[a]-dist[b]||(paths[a]<paths[b]?-1:paths[a]>paths[b]?1:0));if(!q.length)break;const a=q[0];used.add(a);if(a===end)break;this.edges.forEach(([x,y],i)=>{const v=x===a?y:y===a?x:-1,w=this._s.weights[i];if(v<0||!w||used.has(v))return;const cost=dist[a]+w,path=paths[a]+'ABCDE'[v];if(cost<dist[v]||cost===dist[v]&&path<paths[v]){dist[v]=cost;paths[v]=path}})}return Number.isFinite(dist[end])?{cost:dist[end],path:[...paths[end]]}:null}''',
'''return{weights:Array.from({length:7},(_,i)=>integer(v?.weights?.[i]??0,0,9)),from:['A','B','C','D','E'].includes(v?.from)?v.from:'A',to:['A','B','C','D','E'].includes(v?.to)?v.to:'E'}''',
'''const wrap=this.el('weights');if(!wrap.children.length)this.edges.forEach(([a,b],i)=>{const l=document.createElement('label'),n=document.createElement('input');l.textContent='Cost '+'ABCDE'[a]+'–'+'ABCDE'[b];n.type='number';n.min='0';n.max='9';n.id='w'+i;l.append(n);wrap.append(l)});for(let i=0;i<7;i++)this.on('w'+i,'input',()=>{const weights=this._s.weights.slice();weights[i]=this.el('w'+i).value;this.commit({...this._s,weights},'cost-'+i)});for(const k of ['from','to'])this.on(k,'change',()=>this.commit({...this._s,[k]:this.el(k).value},k))''',
'''for(let i=0;i<7;i++)setInput(this.el('w'+i),this._s.weights[i]);for(const k of ['from','to'])setInput(this.el(k),this._s[k]);this.clearMarks();const result=this.outcome,coords=[[15,46],[37,24],[40,68],[64,25],[83,48]],chosen=(a,b)=>result?.path.some((x,i)=>i>0&&([x,result.path[i-1]].sort().join('')===['ABCDE'[a],'ABCDE'[b]].sort().join('')));this.edges.forEach(([a,b],i)=>{const val=this._s.weights[i];if(!val)return;const p=coords[a],q=coords[b];this.line(...p,...q,{class:chosen(a,b)?'route':'edge','data-edge':i});this.label((p[0]+q[0])/2,(p[1]+q[1])/2-4,val,{class:'cost'})});coords.forEach(([x,y],i)=>{const [cx,cy]=this.point(x,y),n='ABCDE'[i];this.node('circle',{cx,cy,r:10,class:result?.path.includes(n)?'node selected':'node','data-node':i});this.label(x,y,n,{class:'node-text'})});const count=result?.path.length??0;this.line(16,86,81,86,{class:'route-rail'});for(let i=0;i<=5;i++){const [cx,cy]=this.point(16+i*13,86);this.node('circle',{cx,cy,r:2.3,class:'rail-tick','data-route-count':i})}this.place(16+count*13,86,19,13);this.status.textContent=result?'Route '+result.path.join(' → ')+' • cost '+result.cost+' • '+count+' labels':'No connected route' ''',
'readonly edges:number[][];readonly outcome:{cost:number;path:string[]}|null;','export interface Value {weights:number[];from:"A"|"B"|"C"|"D"|"E";to:"A"|"B"|"C"|"D"|"E"}')
add('life-stencil','Life Stencil','NO.96 • LOCAL CELL EVOLUTION',
'Edit a sixteen-cell stencil and advance one actual cellular generation. The separately painted dibber follows the first predicted birth (or first removal if no birth); each living cell is derived from the rule, not a visual preset.',
'Four-by-four finite nonwrapping board, row-first mask 0–65535, generation 0–999. Moore neighborhood (eight neighbors): birth exactly three, survive two or three, otherwise empty. Step computes next mask and increments generation; editing or clearing resets generation.',
{'mask':112,'generation':0},
'<div class="row" id="cells" aria-label="Cell pattern"></div><div class="row"><button id="step" type="button">Next generation</button><button id="clear" type="button">Clear stencil</button></div>',
'',
'.plot .alive{fill:#b9b77a;stroke:#63714a}.plot .dead{fill:#5b5141;stroke:#858065}.plot .pending{stroke:#f1c886;stroke-width:2.8}.row#cells{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:3px}.row#cells button{padding:4px;min-height:36px}button[aria-pressed=true]{background:#5b6440;color:#fff1d6}',
'''get next(){let out=0;for(let i=0;i<16;i++){const r=Math.floor(i/4),c=i%4;let n=0;for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++){if(!dx&&!dy)continue;const y=r+dy,x=c+dx;if(y>=0&&y<4&&x>=0&&x<4&&(this._s.mask&(1<<(4*y+x))))n++}const alive=Boolean(this._s.mask&(1<<i));if(n===3||alive&&n===2)out|=1<<i}return out}get changes(){return Array.from({length:16},(_,i)=>i).filter(i=>(this._s.mask^this.next)&(1<<i))}''',
'''return{mask:integer(v?.mask,0,65535),generation:integer(v?.generation,0,999)}''',
'''const wrap=this.el('cells');if(!wrap.children.length)for(let i=0;i<16;i++){const b=document.createElement('button');b.type='button';b.id='c'+i;b.textContent=(Math.floor(i/4)+1)+','+(i%4+1);b.setAttribute('aria-label','Cell row '+(Math.floor(i/4)+1)+' column '+(i%4+1));wrap.append(b)}for(let i=0;i<16;i++)this.on('c'+i,'click',()=>this.commit({mask:this._s.mask^(1<<i),generation:0},'cell-'+i));this.on('step','click',()=>{if(this._s.generation<999)this.commit({mask:this.next,generation:this._s.generation+1},'step')});this.on('clear','click',()=>this.commit({mask:0,generation:0},'clear'))''',
'''this.clearMarks();const changed=this.changes;for(let i=0;i<16;i++){const alive=Boolean(this._s.mask&(1<<i)),x=22+i%4*14,y=19+Math.floor(i/4)*15;this.box(x,y,13,14,{class:(alive?'alive':'dead')+(changed.includes(i)?' pending':''),'data-cell':i});this.el('c'+i)?.setAttribute('aria-pressed',String(alive))}const first=changed.find(i=>!(this._s.mask&(1<<i)))??changed[0];this.placePivot(first===undefined?82:28.5+first%4*14,first===undefined?85:26+Math.floor(first/4)*15,15,202/265,.50,.96);this.el('step').disabled=this.disabled||this._s.generation===999;this.el('clear').disabled=this.disabled||!(this._s.mask||this._s.generation);const count=Array.from({length:16},(_,i)=>Boolean(this._s.mask&(1<<i))).filter(Boolean).length;this.status.textContent='Generation '+this._s.generation+' • '+count+' live cells • '+changed.length+' next changes'+(changed.length?' ('+changed.map(i=>(Math.floor(i/4)+1)+','+(i%4+1)).join('; ')+')':' (stable)')''',
'readonly next:number;readonly changes:number[];','export interface Value {mask:number;generation:number}')
add('prime-plate','Prime Plate','NO.97 • PRIME SIEVE AND INSPECTION',
'Set a bounded local integer limit and inspect one number. The plate marks actual primes and composites; the separate brass punch moves along a lower numeric inspection rail and reports the selected number’s smallest prime divisor.',
'Limit 2–30, inspection 2–limit. Eratosthenes sieve marks primes; the least prime divisor of each inspected number is returned, equal to the number itself for prime. Educational number analysis only.',
{'limit':24,'inspect':15},
'<div class="row"><label>Sieve limit<input id="limit" type="number" min="2" max="30"></label><label>Inspect number<input id="inspect" type="number" min="2" max="30"></label></div>',
'',
'.plot .prime{fill:#e6bf83;stroke:#8f6138}.plot .composite{fill:#997a57;stroke:#65492f}.plot .inspected{stroke:#f9ecc6;stroke-width:3}.plot .n{fill:#302318;stroke:none;font-size:15px}.plot .inspect-rail{stroke:#947044;stroke-width:1.6}.plot .inspect-mark{fill:#f2c783;stroke:#7d5430;stroke-width:1.2}',
'''get primes(){const n=this._s.limit,a=Array(n+1).fill(true);a[0]=a[1]=false;for(let i=2;i*i<=n;i++)if(a[i])for(let j=i*i;j<=n;j+=i)a[j]=false;return a.flatMap((v,i)=>v?[i]:[])}get factor(){return this.primes.find(p=>this._s.inspect%p===0)??this._s.inspect}''',
'''const limit=integer(v?.limit,2,30);return{limit,inspect:integer(v?.inspect,2,limit)}''',
'''this.on('limit','input',()=>this.commit({...this._s,limit:this.el('limit').value},'limit'));this.on('inspect','input',()=>this.commit({...this._s,inspect:this.el('inspect').value},'inspect'))''',
'''setInput(this.el('limit'),this._s.limit);this.el('inspect').max=String(this._s.limit);setInput(this.el('inspect'),this._s.inspect);this.clearMarks();const p=this.primes;for(let n=2;n<=this._s.limit;n++){const i=n-2,x=13+i%10*7.4,y=18+Math.floor(i/10)*18;this.box(x,y,6.8,13,{class:(p.includes(n)?'prime':'composite')+(n===this._s.inspect?' inspected':''),'data-number':n});this.label(x+3.4,y+6.5,n,{class:'n'})}const ix=13+(this._s.inspect-2)*74/28;this.line(13,82,87,82,{class:'inspect-rail'});const [cx,cy]=this.point(ix,82);this.node('circle',{cx,cy,r:3.5,class:'inspect-mark','data-inspection':''});this.placePivot(ix,82,7,298/92,.035,.52,-90);this.status.textContent=p.length+' primes: '+p.join(', ')+' • '+this._s.inspect+(p.includes(this._s.inspect)?' is prime':' is composite')+' • smallest prime divisor '+this.factor''',
'readonly primes:number[];readonly factor:number;','export interface Value {limit:number;inspect:number}')
add('interleave-rail','Interleave Rail','NO.98 • EXPLICIT TWO-SOURCE WEAVE',
'Edit two bounded symbolic strings and an A/B pull pattern. Each pull consumes the next actual source character; the shuttle moves across the produced output and identifies an overrun.',
'Two source strings at most 10 Unicode code points each; pattern at most 20 uppercase A/B characters. Each pull consumes the next source code point, in order. Stop at first exhausted-source overrun with zero-based index; show remaining source suffixes. Incomplete pattern is a valid draft, overrun sets native custom validity.',
{'left':'MAP','right':'CORD','pattern':'ABAB'},
'<label>Source A<input id="left" type="text" spellcheck="false"></label><label>Source B<input id="right" type="text" spellcheck="false"></label><label>Pull pattern A/B<input id="pattern" type="text" spellcheck="false"></label><div class="row"><button id="finish" type="button">Complete remaining</button><button id="alternate" type="button">Alternate pulls</button></div>',
'',
'.plot .weft{fill:#d8bd87;stroke:#7a5d38}.plot .unused{fill:#9a805e;stroke:#6b5032}.plot .letter{fill:#35291d;stroke:none;font-size:14px}.plot .lane{fill:#3b2a1a;stroke:none;font-size:12px}',
'''get weave(){const a=[...this._s.left],b=[...this._s.right];let ai=0,bi=0,out='',error=null;for(let i=0;i<this._s.pattern.length;i++){const k=this._s.pattern[i];if(k==='A'){if(ai>=a.length){error=i;break}out+=a[ai++]}else{if(bi>=b.length){error=i;break}out+=b[bi++]}}return{output:out,usedA:ai,usedB:bi,remainingA:a.slice(ai).join(''),remainingB:b.slice(bi).join(''),error,complete:error===null&&ai===a.length&&bi===b.length}}validate(){const w=this.weave;if(w.error===null)this.internals.setValidity({});else this.internals.setValidity({customError:true},'Pull pattern exceeds a source',this.el('pattern'))}''',
'''return{left:[...String(v?.left??'')].slice(0,10).join(''),right:[...String(v?.right??'')].slice(0,10).join(''),pattern:String(v?.pattern??'').toUpperCase().replace(/[^AB]/g,'').slice(0,20)}''',
'''for(const k of ['left','right','pattern'])this.on(k,'input',()=>this.commit({...this._s,[k]:this.el(k).value},k));this.on('finish','click',()=>{const w=this.weave;if(w.error===null)this.commit({...this._s,pattern:this._s.pattern+'A'.repeat([...w.remainingA].length)+'B'.repeat([...w.remainingB].length)},'finish')});this.on('alternate','click',()=>{let a=[...this._s.left].length,b=[...this._s.right].length,p='';while(a||b){if(a){p+='A';a--}if(b){p+='B';b--}}this.commit({...this._s,pattern:p},'alternate')})''',
'''for(const k of ['left','right','pattern'])setInput(this.el(k),this._s[k]);this.clearMarks();const w=this.weave,all=[[...this._s.left],[...this._s.right]];for(let row=0;row<2;row++){this.label(11,21.5+row*16,row?'B':'A',{class:'lane'});all[row].forEach((c,i)=>{const x=17+i*7.4,y=14+row*16;this.box(x,y,6.8,15,{class:i<(row?w.usedB:w.usedA)?'weft':'unused'});this.label(x+3.4,y+7.5,c===' '?'␠':c,{class:'letter'})})}const out=[...w.output];out.forEach((c,i)=>{const x=12+i%10*7.4,y=47+Math.floor(i/10)*15;this.box(x,y,6.8,13,{class:'weft','data-output':i});this.label(x+3.4,y+6.5,c===' '?'␠':c,{class:'letter'})});this.place(15+Math.min(20,out.length)*3.5,87,17,11);this.el('finish').disabled=this.disabled||w.error!==null||w.complete;this.status.textContent='Output '+(w.output||'empty')+' • left '+(w.remainingA||'none')+', '+(w.remainingB||'none')+' • '+(w.error===null?w.complete?'complete':'draft':'overrun at pull '+(w.error+1))''',
'readonly weave:{output:string;usedA:number;usedB:number;remainingA:string;remainingB:string;error:number|null;complete:boolean};','export interface Value {left:string;right:string;pattern:string}')
add('best-span','Best Span','NO.99 • MAXIMUM CONTIGUOUS SCORE',
'Edit six signed local rehearsal scores. The actual highest-sum contiguous nonempty span is highlighted on the dark tray; a brass slider moves to that span’s midpoint.',
'Six integers −9 through 9; choose a nonempty contiguous interval with maximum sum. Ties choose earliest start, then earliest end. All-negative inputs still select one cell. This is abstract local scores, not money.',
[2,-4,5,3,-2,1],
'<div class="row" id="values" aria-label="Signed scores"></div>',
'',
'.plot .score{fill:#806347;stroke:#b38c5c}.plot .best{fill:#dec088;stroke:#f0d49e;stroke-width:2.2}.plot .value{fill:#332315;stroke:none;font-size:17px}.plot .span{stroke:#f5d792;stroke-width:3}.row#values{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px}.row#values label{min-width:0}',
'''get best(){let best={start:0,end:0,sum:-Infinity};for(let i=0;i<6;i++){let sum=0;for(let j=i;j<6;j++){sum+=this._s[j];if(sum>best.sum)best={start:i,end:j,sum}}}return best}''',
'''return Array.from({length:6},(_,i)=>integer(v?.[i]??0,-9,9))''',
'''const wrap=this.el('values');if(!wrap.children.length)for(let i=0;i<6;i++){const l=document.createElement('label'),n=document.createElement('input');l.textContent='Score '+(i+1);n.type='number';n.min='-9';n.max='9';n.id='v'+i;l.append(n);wrap.append(l)}for(let i=0;i<6;i++)this.on('v'+i,'input',()=>{const a=this._s.slice();a[i]=this.el('v'+i).value;this.commit(a,'score-'+i)})''',
'''for(let i=0;i<6;i++)setInput(this.el('v'+i),this._s[i]);this.clearMarks();const b=this.best,x=i=>15+i*12.5;for(let i=0;i<6;i++){this.box(x(i),35,11.5,29,{class:i>=b.start&&i<=b.end?'best':'score','data-score':i});this.label(x(i)+5.75,49.5,this._s[i],{class:'value'})}this.line(x(b.start),69,x(b.end)+11.5,69,{class:'span','data-span':b.start+','+b.end});this.place((x(b.start)+x(b.end)+11.5)/2,81,20,15);this.status.textContent='Best contiguous positions '+(b.start+1)+'–'+(b.end+1)+' • sum '+b.sum''',
'readonly best:{start:number;end:number;sum:number};','export type Value=number[];')
add('path-count-loom','Path Count Loom','NO.100 • MONOTONIC GRID ROUTE COUNT',
'Toggle obstacles in a four-by-four local board. Every cell displays the actually computed count of routes from the first square using only right and down moves; the brass tag follows the destination count.',
'Sixteen row-first obstacle bits, mask 0–65535. Paths start at cell0 and end cell15; only right or down, blocked tile contributes zero. Each open tile receives sum of routes from left and above, with open origin initialized to one. The maximum unobstructed destination count is twenty.',
0,
'<div class="row" id="cells" aria-label="Route obstacles"></div><button id="clear" type="button">Clear obstacles</button>',
'',
'.plot .reachable{fill:#d3b17c;stroke:#806137}.plot .blocked{fill:#4b4539;stroke:#a58359}.plot .zero{fill:#957b58;stroke:#785b3b}.plot .number{fill:#292015;stroke:none;font-size:14px}.plot .count-rail{stroke:#cfaa6f;stroke-width:1.6}.plot .count-mark{fill:#e9c482;stroke:#79542f}.row#cells{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:3px}.row#cells button{padding:4px;min-height:36px}button[aria-pressed=true]{background:#704832;color:#fff1d6}',
'''get counts(){const a=Array(16).fill(0);for(let i=0;i<16;i++){if(this._s&(1<<i))continue;if(i===0)a[i]=1;else a[i]=(i%4?a[i-1]:0)+(i>=4?a[i-4]:0)}return a}get total(){return this.counts[15]}''',
'''return integer(v,0,65535)''',
'''const wrap=this.el('cells');if(!wrap.children.length)for(let i=0;i<16;i++){const b=document.createElement('button');b.type='button';b.id='c'+i;b.textContent=(Math.floor(i/4)+1)+','+(i%4+1);b.setAttribute('aria-label','Obstacle row '+(Math.floor(i/4)+1)+' column '+(i%4+1));wrap.append(b)}for(let i=0;i<16;i++)this.on('c'+i,'click',()=>this.commit(this._s^(1<<i),'obstacle-'+i));this.on('clear','click',()=>this.commit(0,'clear'))''',
'''this.clearMarks();const a=this.counts;for(let i=0;i<16;i++){const blocked=Boolean(this._s&(1<<i)),x=23+i%4*13.5,y=18+Math.floor(i/4)*15;this.box(x,y,12.5,14,{class:blocked?'blocked':a[i]?'reachable':'zero','data-cell':i});this.label(x+6.25,y+7,blocked?'×':a[i],{class:'number'});this.el('c'+i)?.setAttribute('aria-pressed',String(blocked))}this.line(18,86,80,86,{class:'count-rail'});const [cx,cy]=this.point(18+this.total*3.1,86);this.node('circle',{cx,cy,r:2.5,class:'count-mark','data-path-total':''});this.place(18+this.total*3.1,86,17,14);this.el('clear').disabled=this.disabled||!this._s;this.status.textContent=this.total+' complete routes • cell counts '+a.join(', ')''',
'readonly counts:number[];readonly total:number;','export type Value=number;')
add('scatter-frame','Scatter Frame','NO.101 • PAIRED-POINT CORRELATION',
'Edit four actual paired coordinates. The original frame plots each point at its true coordinate and the separate brass dot follows their computed centroid; the Pearson correlation is shown when defined.',
'Four [x,y] pairs, each integer 0–10. Mean centroid is arithmetic average of each axis. Pearson r is signed centered-product sum divided by the square root of both centered-square sums; null if either axis has zero variation. Local descriptive mathematics, not prediction.',
[[1,2],[3,4],[7,6],[9,8]],
'<div class="row" id="points" aria-label="Paired coordinates"></div>',
'',
'.plot .grid{stroke:#6d5d4a;stroke-width:.8}.plot .axis{stroke:#b29468;stroke-width:2}.plot .point{fill:#edc58a;stroke:#8b6133;stroke-width:1.4}.plot .point-label{fill:#f4d9a6;font-size:12px}.row#points{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px}.row#points label{min-width:0}',
'''get centroid(){return[this._s.reduce((s,p)=>s+p[0],0)/4,this._s.reduce((s,p)=>s+p[1],0)/4]}get correlation(){const [x,y]=this.centroid;let xy=0,xx=0,yy=0;for(const [a,b] of this._s){xy+=(a-x)*(b-y);xx+=(a-x)**2;yy+=(b-y)**2}return xx&&yy?Math.max(-1,Math.min(1,xy/Math.sqrt(xx*yy))):null}''',
'''return Array.from({length:4},(_,i)=>[integer(v?.[i]?.[0]??0,0,10),integer(v?.[i]?.[1]??0,0,10)])''',
'''const wrap=this.el('points');if(!wrap.children.length)for(let i=0;i<4;i++)for(let k=0;k<2;k++){const l=document.createElement('label'),n=document.createElement('input');l.textContent='Point '+(i+1)+' '+(k?'Y':'X');n.type='number';n.min='0';n.max='10';n.id='p'+i+k;l.append(n);wrap.append(l)}for(let i=0;i<4;i++)for(let k=0;k<2;k++)this.on('p'+i+k,'input',()=>{const a=this.value;a[i][k]=this.el('p'+i+k).value;this.commit(a,'point-'+i+'-'+k)})''',
'''this.clearMarks();const scale=Math.min(this._w*.65,this._h*.65)/10,base=[(this._w-10*scale)/2,(this._h+10*scale)/2],map=([x,y])=>[base[0]+x*scale,base[1]-y*scale];for(let i=0;i<=10;i+=2){let p=map([i,0]),q=map([i,10]);this.node('line',{x1:p[0],y1:p[1],x2:q[0],y2:q[1],class:i?'grid':'axis'});p=map([0,i]);q=map([10,i]);this.node('line',{x1:p[0],y1:p[1],x2:q[0],y2:q[1],class:i?'grid':'axis'})}for(let i=0;i<4;i++){for(let k=0;k<2;k++)setInput(this.el('p'+i+k),this._s[i][k]);const [cx,cy]=map(this._s[i]);this.node('circle',{cx,cy,r:4.5,class:'point','data-point':i});this.node('text',{x:cx+8,y:cy-6,class:'point-label'},i+1)}const c=map(this.centroid);this.node('circle',{cx:c[0],cy:c[1],r:2,fill:'#f3d18e','data-centroid':''});this.placePivot(c[0]/this._w*100,c[1]/this._h*100,8.5,144/269,.5,.96);this.status.textContent='Centroid '+this.centroid.map(x=>x.toFixed(2)).join(', ')+' • correlation '+(this.correlation===null?'undefined (constant axis)':this.correlation.toFixed(3))''',
'readonly centroid:number[];readonly correlation:number|null;','export type Value=number[][];')
add('elimination-carousel','Elimination Carousel','NO.102 • DETERMINISTIC CIRCULAR ORDER',
'Select a ring size and count step, then advance the circular rehearsal sequence. Actual counted-out labels disappear from the ring; the brass pointer identifies the next label and final remaining label.',
'Ring size 3–8, step 1–8, turn 0–size−1. Josephus-style counting from index0; remove each step-th label, resume from following index. The order includes final remaining label as last entry. Next/previous traverse the deterministic prefix; changing size/step resets turn. Fictional labels only.',
{'size':6,'step':3,'turn':0},
'<div class="row"><label>Ring size<input id="size" type="number" min="3" max="8"></label><label>Count step<input id="step" type="number" min="1" max="8"></label></div><div class="row"><button id="prev" type="button">Previous turn</button><button id="next" type="button">Next turn</button><button id="clear" type="button">Restart ring</button></div>',
'',
'.plot .slot{fill:#d9b782;stroke:#775632;stroke-width:1.4}.plot .removed{fill:#54472e;stroke:#886f47}.plot .next{stroke:#f6db92;stroke-width:3}.plot .label{fill:#332318;stroke:none;font-size:15px}.plot .removed-label{fill:#e3cba4;font-size:13px}',
'''get order(){const a=Array.from({length:this._s.size},(_,i)=>i+1),out=[];let i=0;while(a.length){i=(i+this._s.step-1)%a.length;out.push(a.splice(i,1)[0])}return out}get remaining(){const gone=new Set(this.order.slice(0,this._s.turn));return Array.from({length:this._s.size},(_,i)=>i+1).filter(x=>!gone.has(x))}get survivor(){return this.order.at(-1)}get nextLabel(){return this.order[this._s.turn]}''',
'''const size=integer(v?.size,3,8);return{size,step:integer(v?.step,1,8),turn:integer(v?.turn,0,size-1)}''',
'''for(const k of ['size','step'])this.on(k,'input',()=>this.commit({...this._s,[k]:this.el(k).value,turn:0},k));this.on('prev','click',()=>this.commit({...this._s,turn:this._s.turn-1},'previous'));this.on('next','click',()=>this.commit({...this._s,turn:this._s.turn+1},'next'));this.on('clear','click',()=>this.commit({...this._s,turn:0},'restart'))''',
'''for(const k of ['size','step'])setInput(this.el(k),this._s[k]);this.clearMarks();const n=this._s.size,remain=this.remaining,center=this.point(50,50),rad=Math.min(this._w,this._h)*.30;for(let i=0;i<n;i++){const angle=i*2*Math.PI/n-Math.PI/2,cx=center[0]+rad*Math.cos(angle),cy=center[1]+rad*Math.sin(angle),alive=remain.includes(i+1);this.node('circle',{cx,cy,r:10,class:(alive?'slot':'removed')+(i+1===this.nextLabel?' next':''),'data-label':i+1});this.node('text',{x:cx,y:cy,class:alive?'label':'removed-label'},i+1)}const desired=(this.nextLabel-1)*360/n-90,current=this._turn??desired;this._turn=current+(((desired-current)%360+540)%360-180);this.placePivot(50,50,35*Math.min(this._w,this._h)/this._w,407/95,.103,.49,this._turn);this.el('prev').disabled=this.disabled||!this._s.turn;this.el('next').disabled=this.disabled||this._s.turn===n-1;this.el('clear').disabled=this.disabled||!this._s.turn;this.status.textContent='Remaining '+remain.join(', ')+' • '+(this._s.turn===n-1?'final label '+this.survivor:'next label '+this.nextLabel)+' • order '+this.order.slice(0,this._s.turn).join(', ')''',
'readonly order:number[];readonly remaining:number[];readonly survivor:number;readonly nextLabel:number;','export interface Value {size:number;step:number;turn:number}')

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
  data=(ROOT/'art/layers-m'/f"{s['slug']}-{kind}.webp").read_bytes();urls.append('data:image/webp;base64,'+base64.b64encode(data).decode())
 from PIL import Image
 width,height=Image.open(ROOT/'art/layers-m'/f"{s['slug']}-frame.webp").size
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
 (folder/'demo.html').write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{s["title"]} — Threadwing</title><style>body{{margin:auto;max-width:58rem;padding:20px;background:#eee1ca;color:#443428;font-family:Georgia,serif}}form{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,19rem),1fr));gap:24px}}a{{color:#784830}}button{{padding:10px}}</style><a href="../../index.html">← Workshop folio M</a><h1>{s["title"]}</h1><p>{html.escape(s["description"])}</p><form><{s["tag"]} name="choice"></{s["tag"]}><{s["tag"]} name="companion"></{s["tag"]}><button type="reset">Reset form</button></form><script type="module" src="./index.js?v={ver}"></script></html>')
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

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio M contracts](../../docs/folio-m/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
''')
 (folder/'NOTICE.md').write_text('Original native code and independently generated transparent alpha artwork for Threadwing Folio M. New original Folio M source. No third-party image, character, music or external data. No code or artwork license grant/public package asserted.\n')
 catalog.append({'slug':s['slug'],'tag':s['tag'],'title':s['title'],'serial':s['serial'],'description':s['description'],'keys':[s['slug']+'-frame',s['slug']+'-mechanism'],'example':f'<{s["tag"]} name="choice"></{s["tag"]}>','api':s['contract'],'versionKey':ver})
(ROOT/'catalog-expansion-m.json').write_text(json.dumps({'target':219,'priorLive':94,'expansionImplemented':8,'expansionLive':0,'components':catalog},indent=2,ensure_ascii=False)+'\n')
print('generated',len(catalog),'standalone native modules')
