"""Generate eight standalone native elements; no dependency imports at runtime."""
from pathlib import Path
import json,base64,html,re,hashlib
ROOT=Path(__file__).resolve().parents[1]
SPECS=[]
def add(slug,title,serial,description,contract,initial,fields,overlay,style,extra,normalize,bind,draw,props,typ):
 SPECS.append(dict(slug=slug,title=title,tag='tw-'+slug,serial=serial,description=description,contract=contract,initial=initial,fields=fields,overlay=overlay,style=style,extra=extra,normalize=normalize,bind=bind,draw=draw,props=props,typ=typ))
add('horner-rack','Horner Rack','NO.127 • NESTED POLYNOMIAL EVALUATION',
'Evaluate a bounded cubic with its real Horner intermediate accumulators; a brass nib tracks the final accumulator on a signed scale.',
'Four integer coefficients, descending powers, −2..2; integer x −3..3. Intermediate accumulator starts at leading coefficient then multiplies by x and adds the next coefficient. Result equals actual cubic evaluation; bounds −80..80. Educational local arithmetic.',
{'coefficients':[1,-2,1,0],'x':2},
'<div class="row" id="coeffs"></div><label>Evaluation x<input id="x" type="number" min="-3" max="3"></label>',
'','.plot .cell{fill:#ddc08d;stroke:#8e6942}.plot .rule{stroke:#8e6942;stroke-width:2}.plot .ink{fill:#3c2a1c;stroke:none;font-size:14px}.plot .target{fill:#b97d46;stroke:#684b30}',
'''get trace(){const a=this._s.coefficients,out=[a[0]];for(let i=1;i<a.length;i++)out.push(out.at(-1)*this._s.x+a[i]);return out}get result(){return this.trace.at(-1)}''',
'''return{coefficients:Array.from({length:4},(_,i)=>integer(v?.coefficients?.[i]??0,-2,2)),x:integer(v?.x??0,-3,3)}''',
'''const wrap=this.el('coeffs');if(!wrap.children.length)for(let i=0;i<4;i++){const l=document.createElement('label'),n=document.createElement('input');l.textContent='Coefficient '+(3-i);n.type='number';n.min='-2';n.max='2';n.id='c'+i;l.append(n);wrap.append(l)}for(let i=0;i<4;i++)this.on('c'+i,'input',()=>{const a=this._s.coefficients.slice();a[i]=this.el('c'+i).value;this.commit({...this._s,coefficients:a},'coefficient')});this.on('x','input',()=>this.commit({...this._s,x:this.el('x').value},'evaluation'))''',
'''setInput(this.el('x'),this._s.x);this._s.coefficients.forEach((v,i)=>setInput(this.el('c'+i),v));this.clearMarks();const t=this.trace;t.forEach((v,i)=>{const x=12+i*19;this.box(x,39,17,19,{class:'cell'});this.label(x+8.5,48,String(v),{class:'ink'})});this.line(13,70,87,70,{class:'rule'});this.label(13,78,'−80',{class:'ink'});this.label(87,78,'80',{class:'ink'});const x=50+37*this.result/80;const [a,b]=this.point(x,70);this.node('circle',{cx:a,cy:b,r:3,class:'target','data-result':''});this.placePivot(x,70,5,50/262,.48,.96);this.status.textContent='Accumulators '+t.join(' → ')+' · result '+this.result''',
'readonly trace:number[];readonly result:number;','export interface Value {coefficients:number[];x:number}')
add('window-sum-slate','Window Sum Slate','NO.128 • RECTANGULAR MATRIX QUERY',
'Move a rectangular inspection window through a four-by-four matrix; exact selected sum, count and actual illuminated cells follow its bounds.',
'Fixed matrix [[3,-1,2,4],[0,5,-2,1],[2,3,4,-1],[1,0,2,6]]. Row and column bounds inclusive, zero-based 0..3 and normalized to noncrossing. Sum and count computed from the real selected rectangle. Local sample data only.',
{'top':0,'bottom':1,'left':0,'right':1},
'<div class="row"><label>Top row<input id="top" type="number" min="0" max="3"></label><label>Bottom row<input id="bottom" type="number" min="0" max="3"></label><label>Left column<input id="left" type="number" min="0" max="3"></label><label>Right column<input id="right" type="number" min="0" max="3"></label></div>',
'','.plot .cell{fill:#827862;stroke:#4b473c}.plot .selected{fill:#dfbd83;stroke:#876039}.plot .ink{fill:#312519;stroke:none;font-size:15px}.plot .window{stroke:#d6a35c;stroke-width:2;fill:none}',
'''get matrix(){return[[3,-1,2,4],[0,5,-2,1],[2,3,4,-1],[1,0,2,6]]}get selection(){const{top,bottom,left,right}=this._s;const cells=[];for(let r=top;r<=bottom;r++)for(let c=left;c<=right;c++)cells.push({row:r,column:c,value:this.matrix[r][c]});return cells}get result(){return this.selection.reduce((a,b)=>a+b.value,0)}''',
'''const t=integer(v?.top??0,0,3),b=integer(v?.bottom??0,0,3),l=integer(v?.left??0,0,3),r=integer(v?.right??0,0,3);return{top:Math.min(t,b),bottom:Math.max(t,b),left:Math.min(l,r),right:Math.max(l,r)}''',
'''for(const k of ['top','bottom','left','right'])this.on(k,'input',()=>this.commit({...this._s,[k]:this.el(k).value},k))''',
'''const{top,bottom,left,right}=this._s;for(const k of Object.keys(this._s))setInput(this.el(k),this._s[k]);this.clearMarks();const cell=(r,c)=>[29+c*14,29+r*15];this.matrix.forEach((row,r)=>row.forEach((v,c)=>{const[x,y]=cell(r,c),sel=r>=top&&r<=bottom&&c>=left&&c<=right;this.box(x-6,y-7,12,14,{class:sel?'selected':'cell','data-cell':r*4+c});this.label(x,y,String(v),{class:'ink'})}));const [x1,y1]=cell(top,left),[x2,y2]=cell(bottom,right);this.box(x1-6.5,y1-7.5,x2-x1+13,y2-y1+15,{class:'window','data-window':''});this.placePivot((x1+x2)/2,(y1+y2)/2,19,256/169,.53,.58);this.status.textContent=this.selection.length+' selected cells · sum '+this.result''',
'readonly matrix:number[][];readonly selection:{row:number;column:number;value:number}[];readonly result:number;','export interface Value {top:number;bottom:number;left:number;right:number}')
add('partition-tower','Partition Tower','NO.129 • INTEGER PARTITIONS',
'Select a small integer and a largest permitted part; the actual number of unordered positive partitions appears and a fabric carriage slides to that count.',
'Integer n 0..12, largest permitted part 1..12. Count unordered multisets of positive integers summing to n with each part at most cap. Empty partition counts once for n=0. Dynamic program uses increasing part sizes; examples return first four descending partitions.',
{'n':5,'cap':5},
'<div class="row"><label>Integer<input id="n" type="number" min="0" max="12"></label><label>Largest part<input id="cap" type="number" min="1" max="12"></label></div>',
'','.plot .bar{fill:#ccb182;stroke:#7d5c36}.plot .rule{stroke:#967447;stroke-width:2}.plot .ink{fill:#3b291a;stroke:none;font-size:14px}.plot .pin{fill:#a26843;stroke:#70492a}',
'''get count(){const a=Array(this._s.n+1).fill(0);a[0]=1;for(let k=1;k<=this._s.cap;k++)for(let i=k;i<=this._s.n;i++)a[i]+=a[i-k];return a[this._s.n]}get examples(){const out=[];const walk=(n,max,p)=>{if(out.length===4)return;if(!n){out.push(p);return}for(let k=Math.min(n,max);k>=1;k--)walk(n-k,k,[...p,k])};walk(this._s.n,this._s.cap,[]);return out}''',
'''return{n:integer(v?.n??0,0,12),cap:integer(v?.cap??1,1,12)}''',
'''for(const k of ['n','cap'])this.on(k,'input',()=>this.commit({...this._s,[k]:this.el(k).value},k))''',
'''for(const k of ['n','cap'])setInput(this.el(k),this._s[k]);this.clearMarks();this.examples.slice(0,3).forEach((p,i)=>{const y=51;this.label(20+i*30,y,p.length?p.join(' + '):'∅',{class:'ink'});});this.line(13,78,87,78,{class:'rule'});this.label(13,85,'0',{class:'ink'});this.label(87,85,'77',{class:'ink'});const x=13+74*this.count/77,[a,b]=this.point(x,78);this.node('circle',{cx:a,cy:b,r:3,class:'pin','data-count-mark':''});this.place(x,78,19,20);this.status.textContent=this.count+' unordered partitions · examples '+this.examples.map(p=>p.join('+')||'empty').join('; ')''',
'readonly count:number;readonly examples:number[][];','export interface Value {n:number;cap:number}')
add('line-crossing','Line Crossing','NO.130 • LINE INTERSECTION',
'Set slopes and intercepts of two local lines; a brass crosshair physically tracks their exact intersection, or parks for parallel and coincident lines.',
'Two lines y=m·x+b with integer m,b −3..3. Distinct slopes yield x=(b₂−b₁)/(m₁−m₂) and y=m₁·x+b₁. Equal slopes classify parallel or coincident. Plot covers x −6..6 and y −6..6; off-window points park with actual coordinates still visible.',
{'m1':1,'b1':0,'m2':-1,'b2':2},
'<div class="row"><label>Slope A<input id="m1" type="number" min="-3" max="3"></label><label>Intercept A<input id="b1" type="number" min="-3" max="3"></label><label>Slope B<input id="m2" type="number" min="-3" max="3"></label><label>Intercept B<input id="b2" type="number" min="-3" max="3"></label></div>',
'','.plot .axis{stroke:#ad956c;stroke-width:1.5}.plot .a{stroke:#f1bd74;stroke-width:2.5}.plot .b{stroke:#c98f77;stroke-width:2.5}.plot .pin{fill:#e9c88d;stroke:#82572e}',
'''get intersection(){const{m1,b1,m2,b2}=this._s;if(m1===m2)return{kind:b1===b2?'coincident':'parallel',point:null};const x=(b2-b1)/(m1-m2),y=m1*x+b1;return{kind:'point',point:[x===0?0:x,y===0?0:y]}}''',
'''return Object.fromEntries(['m1','b1','m2','b2'].map(k=>[k,integer(v?.[k]??0,-3,3)]))''',
'''for(const k of ['m1','b1','m2','b2'])this.on(k,'input',()=>this.commit({...this._s,[k]:this.el(k).value},k))''',
'''for(const k of Object.keys(this._s))setInput(this.el(k),this._s[k]);this.clearMarks();const scale=Math.min(this._w*.65,this._h*.67)/12,o=[this._w/2,this._h/2],map=(x,y)=>[o[0]+x*scale,o[1]-y*scale];this.node('line',{x1:map(-6,0)[0],y1:o[1],x2:map(6,0)[0],y2:o[1],class:'axis'});this.node('line',{x1:o[0],y1:map(0,-6)[1],x2:o[0],y2:map(0,6)[1],class:'axis'});for(const i of [1,2]){const m=this._s['m'+i],b=this._s['b'+i];let lo=-6,hi=6;if(m){const ends=[(-6-b)/m,(6-b)/m].sort((a,b)=>a-b);lo=Math.max(lo,ends[0]);hi=Math.min(hi,ends[1])}const a=map(lo,m*lo+b),z=map(hi,m*hi+b);this.node('line',{x1:a[0],y1:a[1],x2:z[0],y2:z[1],class:i===1?'a':'b'})}const r=this.intersection;if(r.point&&r.point.every(x=>Math.abs(x)<=6)){const[a,b]=map(...r.point);this.node('circle',{cx:a,cy:b,r:3,class:'pin','data-intersection':''});this.placePivot(a/this._w*100,b/this._h*100,13,224/232,.50,.49)}else this.placePivot(82,80,13,224/232,.50,.49);this.status.textContent=r.kind+(r.point?' · ('+r.point.map(v=>Number(v.toFixed(3))).join(', ')+')':'')''',
'readonly intersection:{kind:"point"|"parallel"|"coincident";point:number[]|null};','export interface Value {m1:number;b1:number;m2:number;b2:number}')
add('gray-code-rail','Gray Code Rail','NO.131 • REFLECTED GRAY REPRESENTATION',
'Edit an unsigned byte or its reflected Gray code; both actual bit rows update and a ruby slider locates the Gray numeric value.',
'Unsigned 0..255 binary input. Reflected Gray encoding n XOR (n shifted right one). Gray edits decoded by cumulative XOR of shifted words. Neighboring binary values differ in exactly one Gray bit. Display is local educational binary representation.',
6,
'<div class="row"><label>Binary number<input id="binary" type="number" min="0" max="255"></label><label>Gray number<input id="gray" type="number" min="0" max="255"></label></div>',
'','.plot .one{fill:#dcc088;stroke:#946b3b}.plot .zero{fill:#9d8967;stroke:#796344}.plot .ink{fill:#39281b;stroke:none;font-size:14px}.plot .rule{stroke:#9d7645;stroke-width:2}.plot .pin{fill:#b76b4a;stroke:#785231}',
'''get gray(){return this._s^(this._s>>>1)}decodeGray(n){let v=integer(n,0,255),r=0;while(v){r^=v;v>>>=1}return r}''',
'''return integer(v??0,0,255)''',
'''this.on('binary','input',()=>this.commit(this.el('binary').value,'binary'));this.on('gray','input',()=>this.commit(this.decodeGray(this.el('gray').value),'gray'))''',
'''setInput(this.el('binary'),this._s);setInput(this.el('gray'),this.gray);this.clearMarks();for(const [j,n] of [this._s,this.gray].entries())for(let i=0;i<8;i++){const x=14+i*9.1,y=37+j*29,b=(n>>>(7-i))&1;this.box(x,y,8,14,{class:b?'one':'zero','data-bit':j*8+i});this.label(x+4,y+7,String(b),{class:'ink'})}const x=14+72*this.gray/255,[a,b]=this.point(x,63);this.node('circle',{cx:a,cy:b,r:3,class:'pin','data-gray-mark':''});this.placePivot(x,63,16,236/112,.49,.62);this.status.textContent='Binary '+this._s.toString(2).padStart(8,'0')+' · Gray '+this.gray.toString(2).padStart(8,'0')+' ('+this.gray+')' ''',
'readonly gray:number;decodeGray(n:number):number;','export type Value=number;')
add('circle-chord','Circle Chord','NO.132 • DISTANCE AND CHORD LENGTH',
'Set a circle radius and a signed horizontal chord height. The physical brass pointer tracks the real chord midpoint while the slate shows its calculated length.',
'Integer radius 1..10; signed integer height −10..10. Valid chord when |height| ≤ radius, length 2√(radius²−height²), tangencies have length zero. Outside circle is a valid no-chord local state. No physical or safety measurement.',
{'radius':8,'height':3},
'<div class="row"><label>Radius<input id="radius" type="number" min="1" max="10"></label><label>Chord height<input id="height" type="number" min="-10" max="10"></label></div>',
'','.plot .ring{fill:#372e26;stroke:#e6bc7d;stroke-width:2}.plot .chord{stroke:#f5d596;stroke-width:3}.plot .axis{stroke:#a48d64;stroke-width:1.2;stroke-dasharray:3 3}.plot .pin{fill:#b67945;stroke:#f3d099}',
'''get length(){const{radius:r,height:h}=this._s;return Math.abs(h)>r?null:2*Math.sqrt(r*r-h*h)}''',
'''return{radius:integer(v?.radius??1,1,10),height:integer(v?.height??0,-10,10)}''',
'''for(const k of ['radius','height'])this.on(k,'input',()=>this.commit({...this._s,[k]:this.el(k).value},k))''',
'''for(const k of Object.keys(this._s))setInput(this.el(k),this._s[k]);this.clearMarks();const r=this._s.radius,h=this._s.height,s=Math.min(this._w,this._h)*.033,cx=this._w/2,cy=this._h/2;this.node('circle',{cx,cy,r:r*s,class:'ring'});this.node('line',{x1:cx,y1:cy-10*s,x2:cx,y2:cy+10*s,class:'axis'});if(this.length!==null){const y=cy-h*s,d=this.length*s/2;this.node('line',{x1:cx-d,y1:y,x2:cx+d,y2:y,class:'chord'});this.node('circle',{cx,cy:y,r:3,class:'pin','data-midpoint':''});this.placePivot(50,y/this._h*100,16,264/78,.95,.50)}else this.placePivot(83,80,16,264/78,.95,.50);this.status.textContent=this.length===null?'No chord at this height':'Chord length '+Number(this.length.toFixed(4))+(this.length===0?' · tangent':'')''',
'readonly length:number|null;','export interface Value {radius:number;height:number}')
add('roman-tablet','Roman Tablet','NO.133 • CANONICAL ROMAN NUMERALS',
'Edit a local integer and a physical stamp marks the scale while the tablet presents its canonical Roman numeral and actual subtractive tokens.',
'Integer 1..3999. Canonical modern Roman convention, descending values M,CM,D,CD,C,XC,L,XL,X,IX,V,IV,I; greedy subtractive encoding. Readonly tokens retain their numeric contributions. No historical date or archival claim.',
944,
'<label>Integer<input id="number" type="number" min="1" max="3999"></label>',
'','.plot .tile{fill:#bda077;stroke:#805c37}.plot .ink{fill:#3a281a;stroke:none;font-size:16px}.plot .rule{stroke:#8f6940;stroke-width:2}.plot .pin{fill:#aa7148;stroke:#795130}',
'''get tokens(){let n=this._s,out=[];for(const [v,s] of [[1000,'M'],[900,'CM'],[500,'D'],[400,'CD'],[100,'C'],[90,'XC'],[50,'L'],[40,'XL'],[10,'X'],[9,'IX'],[5,'V'],[4,'IV'],[1,'I']])while(n>=v){n-=v;out.push({symbol:s,value:v})}return out}get roman(){return this.tokens.map(t=>t.symbol).join('')}''',
'''return integer(v??1,1,3999)''',
'''this.on('number','input',()=>this.commit(this.el('number').value,'number'))''',
'''setInput(this.el('number'),this._s);this.clearMarks();const tokens=this.tokens;for(let i=0;i<tokens.length;i++){const row=Math.floor(i/6),col=i%6,x=14+col*12,y=34+row*15;this.box(x,y,11,15,{class:'tile','data-token':i});this.label(x+5.5,y+7.5,tokens[i].symbol,{class:'ink'})}this.line(14,80,86,80,{class:'rule'});const x=14+72*(this._s-1)/3998,[a,b]=this.point(x,80);this.node('circle',{cx:a,cy:b,r:3,class:'pin','data-roman-mark':''});this.placePivot(x,80,7,116/200,.50,.90);this.status.textContent=this.roman+' · '+tokens.map(t=>t.value).join(' + ')+' = '+this._s''',
'readonly tokens:{symbol:string;value:number}[];readonly roman:string;','export type Value=number;')
add('sequence-period','Sequence Period','NO.134 • EXACT REPEATING SEQUENCE',
'Edit a bounded alphabetic local sequence; a woven shuttle moves to the end of its true smallest repeating block and repeated groups appear distinctly.',
'Uppercase A–F, maximum 12 characters. Exact period is smallest positive divisor of length whose repeated initial block equals the whole sequence; aperiodic sequence has its own length, empty period 0. No network or external text.',
'ABABAB',
'<label>Sequence A–F<input id="sequence" type="text" spellcheck="false" autocomplete="off"></label>',
'','.plot .first{fill:#e1bc79;stroke:#916737}.plot .repeat{fill:#aa9069;stroke:#765838}.plot .ink{fill:#39291c;stroke:none;font-size:14px}.plot .pin{fill:#b9784d;stroke:#78512f}',
'''get period(){const s=this._s;for(let p=1;p<=s.length;p++)if(s.length%p===0&&s.slice(0,p).repeat(s.length/p)===s)return p;return 0}get block(){return this._s.slice(0,this.period)}''',
'''return String(v??'').toUpperCase().replace(/[^A-F]/g,'').slice(0,12)''',
'''this.on('sequence','input',()=>this.commit(this.el('sequence').value,'sequence'))''',
'''setInput(this.el('sequence'),this._s);this.clearMarks();const p=this.period;for(let i=0;i<12;i++){const x=24+(i%6)*9,y=28+Math.floor(i/6)*24;this.box(x,y,8,19,{class:i<p?'first':'repeat','data-slot':i});this.label(x+4,y+9.5,this._s[i]??'·',{class:'ink'})}if(p){const i=p-1,x=28+(i%6)*9,y=37.5+Math.floor(i/6)*24;this.place(x,y,13,19)}else this.place(82,80,13,19);this.status.textContent=p?'Period '+p+' · block '+this.block+' · '+this._s.length/p+' repetitions':'Empty sequence · period 0' ''',
'readonly period:number;readonly block:string;','export type Value=string;')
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
  data=(ROOT/'art/layers-q'/f"{s['slug']}-{kind}.webp").read_bytes();urls.append('data:image/webp;base64,'+base64.b64encode(data).decode())
 from PIL import Image
 width,height=Image.open(ROOT/'art/layers-q'/f"{s['slug']}-frame.webp").size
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
 (folder/'demo.html').write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{s["title"]} — Threadwing</title><style>body{{margin:auto;max-width:58rem;padding:20px;background:#eee1ca;color:#443428;font-family:Georgia,serif}}form{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,19rem),1fr));gap:24px}}a{{color:#784830}}button{{padding:10px}}</style><a href="../../index.html">← Workshop folio P</a><h1>{s["title"]}</h1><p>{html.escape(s["description"])}</p><form><{s["tag"]} name="choice"></{s["tag"]}><{s["tag"]} name="companion"></{s["tag"]}><button type="reset">Reset form</button></form><script type="module" src="./index.js?v={ver}"></script></html>')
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

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio Q contracts](../../docs/folio-q/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
''')
 (folder/'NOTICE.md').write_text('Original native code and independently generated transparent alpha artwork for Threadwing Folio Q. New original Folio Q source. No third-party image, character, music or external data. No code or artwork license grant/public package asserted.\n')
 catalog.append({'slug':s['slug'],'tag':s['tag'],'title':s['title'],'serial':s['serial'],'description':s['description'],'keys':[s['slug']+'-frame',s['slug']+'-mechanism'],'example':f'<{s["tag"]} name="choice"></{s["tag"]}>','api':s['contract'],'versionKey':ver})
(ROOT/'catalog-expansion-q.json').write_text(json.dumps({'target':219,'priorLive':126,'expansionImplemented':8,'expansionLive':0,'components':catalog},indent=2,ensure_ascii=False)+'\n')
print('generated',len(catalog),'standalone native modules')
