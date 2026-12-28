"""Generate eight standalone native elements; no dependency imports at runtime."""
from pathlib import Path
import json,base64,html,re,hashlib
ROOT=Path(__file__).resolve().parents[1]
SPECS=[]
def add(slug,title,serial,description,contract,initial,fields,overlay,style,extra,normalize,bind,draw,props,typ):
 SPECS.append(dict(slug=slug,title=title,tag='tw-'+slug,serial=serial,description=description,contract=contract,initial=initial,fields=fields,overlay=overlay,style=style,extra=extra,normalize=normalize,bind=bind,draw=draw,props=props,typ=typ))
add('layer-laminate','Layer Laminate','NO.103 • ORDERED ALPHA COMPOSITING',
'Adjust two actual glaze opacities and their stacking order. The ivory paper panel displays a true source-over composite, with the separate glass clip marking the front layer.',
'Fixed opaque base RGB (236,220,183), amber source (178,65,45), blue source (46,92,120), alpha integers 0–100. Source-over RGB channels computed in stacking order, rounded only at final output. No real pigment or optical measurement.',
{'amber':60,'blue':45,'front':'amber'},
'<div class="row"><label>Amber opacity<input id="amber" type="range" min="0" max="100"></label><label>Blue opacity<input id="blue" type="range" min="0" max="100"></label></div><label>Front glaze<select id="front"><option>amber</option><option>blue</option></select></label>',
'',
'.plot .swatch{stroke:#856742;stroke-width:1.5}.plot .s-label{fill:#37291c;stroke:none;font-size:13px}.plot .result-label{fill:#33291b;stroke:none;font-size:14px}',
'''get rgb(){const colors={amber:[178,65,45],blue:[46,92,120]},front=this._s.front,back=front==='amber'?'blue':'amber',a=this._s[front],b=this._s[back];return [236,220,183].map((v,i)=>Math.round((v*(100-a)*(100-b)+colors[back][i]*b*(100-a)+colors[front][i]*a*100)/10000))}get hex(){return'#'+this.rgb.map(n=>n.toString(16).padStart(2,'0')).join('')}''',
'''return{amber:integer(v?.amber,0,100),blue:integer(v?.blue,0,100),front:v?.front==='blue'?'blue':'amber'}''',
'''for(const k of ['amber','blue'])this.on(k,'input',()=>this.commit({...this._s,[k]:this.el(k).value},k));this.on('front','change',()=>this.commit({...this._s,front:this.el('front').value},'front'))''',
'''for(const k of ['amber','blue','front'])setInput(this.el(k),this._s[k]);this.clearMarks();this.box(13,20,47,54,{style:'fill:#ecdcb7',class:'swatch','data-base':''});const order=this._s.front==='amber'?['blue','amber']:['amber','blue'];for(const k of order)this.box(k==='amber'?15:27,k==='amber'?25:35,31,30,{style:'fill:'+(k==='amber'?'rgb(178,65,45)':'rgb(46,92,120)')+';fill-opacity:'+this._s[k]/100,class:'swatch','data-glaze':k});this.box(67,26,21,39,{style:'fill:'+this.hex,class:'swatch','data-result':''});this.label(77.5,72,this.hex,{class:'result-label'});this.place(this._s.front==='amber'?29:42,79,18,14);this.status.textContent='Front '+this._s.front+' • amber '+this._s.amber+'%, blue '+this._s.blue+'% • RGB '+this.rgb.join(', ')+' '+this.hex''',
'readonly rgb:number[];readonly hex:string;','export interface Value {amber:number;blue:number;front:"amber"|"blue"}')
add('token-segmentation','Token Segmentation','NO.104 • DICTIONARY WORD BREAK',
'Enter a bounded local label string and choose permitted dictionary tokens. The paper strip shows a real minimum-token segmentation when possible; the separate cutter aligns with the first actual break.',
'Source lower-case a–z only, maximum 24 characters. Dictionary [cord,co,rd,map,pin,maple,leaf,le,af] selected by nine-bit mask; dynamic programming chooses fewest tokens, ties lexical joined sequence. Empty string succeeds as empty; impossible nonempty source sets native custom validity.',
{'source':'cordmaple','mask':511},
'<label>Local label<input id="source" type="text" spellcheck="false" autocomplete="off"></label><div class="row" id="tokens" aria-label="Permitted dictionary tokens"></div>',
'',
'.plot .token{fill:#dcbb80;stroke:#8d6837}.plot .token-text{fill:#34271c;stroke:none;font-size:14px}.plot .fail{fill:#8a6950;stroke:#c39966}.plot .break{stroke:#734b29;stroke-width:2.2}.row#tokens{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px}button[aria-pressed=true]{background:#704832;color:#fff1d6}',
'''get dictionary(){return['cord','co','rd','map','pin','maple','leaf','le','af']}get segmentation(){const s=this._s.source,words=this.dictionary.filter((_,i)=>this._s.mask&(1<<i)),dp=Array(s.length+1).fill(null);dp[s.length]=[];for(let i=s.length-1;i>=0;i--)for(const w of words){const rest=dp[i+w.length];if(s.startsWith(w,i)&&rest){const next=[w,...rest],best=dp[i];if(!best||next.length<best.length||next.length===best.length&&next.join('|')<best.join('|'))dp[i]=next}}return dp[0]}validate(){if(this.segmentation!==null)this.internals.setValidity({});else this.internals.setValidity({customError:true},'The source cannot be segmented with the selected tokens',this.el('source'))}''',
'''return{source:String(v?.source??'').toLowerCase().replace(/[^a-z]/g,'').slice(0,24),mask:integer(v?.mask,0,511)}''',
'''const wrap=this.el('tokens');if(!wrap.children.length)this.dictionary.forEach((w,i)=>{const b=document.createElement('button');b.id='t'+i;b.type='button';b.textContent=w;wrap.append(b)});this.on('source','input',()=>this.commit({...this._s,source:this.el('source').value},'source'));for(let i=0;i<9;i++)this.on('t'+i,'click',()=>this.commit({...this._s,mask:this._s.mask^(1<<i)},'token-'+i))''',
'''setInput(this.el('source'),this._s.source);this.clearMarks();const s=this.segmentation,n=Math.max(1,this._s.source.length);for(let i=0;i<9;i++)this.el('t'+i)?.setAttribute('aria-pressed',String(Boolean(this._s.mask&(1<<i))));let used=0;if(s===null){this.box(14,31,72,34,{class:'fail'});this.label(50,48,this._s.source,{class:'token-text'})}else for(const [i,word] of s.entries()){const x=14+used*72/n,w=word.length*72/n;this.box(x,31,w,34,{class:'token','data-token':i});this.label(x+w/2,48,word,{class:'token-text'});used+=word.length;if(i<s.length-1)this.line(14+used*72/n,27,14+used*72/n,69,{class:'break','data-break':i})}const cut=s&&s.length>1?14+s[0].length*72/n:83;this.placePivot(cut,s&&s.length>1?69:80,16,391/137,.97,.5);this.status.textContent=s===null?'No segmentation':s.length?s.length+' tokens: '+s.join(' | '):'Empty label • zero tokens' ''',
'readonly dictionary:string[];readonly segmentation:string[]|null;','export interface Value {source:string;mask:number}')
add('group-ledger','Group Ledger','NO.105 • CATEGORY COUNTS AND TOTALS',
'Edit four local material records and their signed units. The slate ledger computes actual counts and signed totals by category, with a brass marker moving to the most populated group.',
'Four records with group oak, linen or brass and whole units −9 to 9. Summary keeps all three fixed categories, including empty groups. Marker chooses highest record count, ties in order oak, linen, brass. Local abstract units, not currency.',
[{'group':'oak','units':3},{'group':'linen','units':-2},{'group':'oak','units':5},{'group':'brass','units':4}],
'<div class="row" id="records" aria-label="Material records"></div>',
'',
'.plot .ledger{fill:#b3976c;stroke:#735438}.plot .lead{fill:#e1c18b;stroke:#e6ca94;stroke-width:2}.plot .amount{fill:#342217;stroke:none;font-size:16px}.plot .name{fill:#38281a;stroke:none;font-size:13px}.row#records{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:5px}.row#records label{min-width:0}',
'''get summary(){return['oak','linen','brass'].map(group=>({group,count:this._s.filter(x=>x.group===group).length,total:this._s.filter(x=>x.group===group).reduce((s,x)=>s+x.units,0)}))}get leader(){return this.summary.slice().sort((a,b)=>b.count-a.count)[0].group}''',
'''return Array.from({length:4},(_,i)=>({group:['oak','linen','brass'].includes(v?.[i]?.group)?v[i].group:'oak',units:integer(v?.[i]?.units??0,-9,9)}))''',
'''const wrap=this.el('records');if(!wrap.children.length)for(let i=0;i<4;i++){const l=document.createElement('label'),s=document.createElement('select');l.textContent='Record '+(i+1)+' group';s.id='g'+i;for(const v of ['oak','linen','brass']){const o=document.createElement('option');o.value=v;o.textContent=v;s.append(o)}l.append(s);wrap.append(l);const u=document.createElement('label'),n=document.createElement('input');u.textContent='Record '+(i+1)+' units';n.id='u'+i;n.type='number';n.min='-9';n.max='9';u.append(n);wrap.append(u)}for(let i=0;i<4;i++){this.on('g'+i,'change',()=>{const a=this.value;a[i].group=this.el('g'+i).value;this.commit(a,'group-'+i)});this.on('u'+i,'input',()=>{const a=this.value;a[i].units=this.el('u'+i).value;this.commit(a,'units-'+i)})}''',
'''for(let i=0;i<4;i++){setInput(this.el('g'+i),this._s[i].group);setInput(this.el('u'+i),this._s[i].units)}this.clearMarks();const sums=this.summary;for(let i=0;i<3;i++){const g=sums[i],x=15+i*24;this.box(x,24,22,42,{class:g.group===this.leader?'lead':'ledger','data-group':g.group});this.label(x+11,32,g.group,{class:'name'});this.label(x+11,45,g.count+' items',{class:'amount'});this.label(x+11,57,g.total,{class:'amount'})}this.place(26+['oak','linen','brass'].indexOf(this.leader)*24,79,20,14);this.status.textContent=sums.map(x=>x.group+' '+x.count+' records, total '+x.total).join(' • ')''',
'readonly summary:ReadonlyArray<{group:string;count:number;total:number}>;readonly leader:string;','export interface RecordValue {group:"oak"|"linen"|"brass";units:number} export type Value=RecordValue[];')
add('track-allocator','Track Allocator','NO.106 • MINIMUM INTERVAL LANES',
'Set four actual rehearsal intervals. The green rail assigns each to the first available non-overlapping lane; the minimum number of lanes and true interval placement update.',
'Four nonempty half-open integer ranges [start,end) inside 0–12; start 0–11, end 1–12. Normalization raises end to at least start+1. Sort by start then source order, reuse the first lane whose last end ≤ start, otherwise allocate a new lane. Touching endpoints share a lane.',
[[0,4],[2,6],[4,8],[8,12]],
'<div class="row" id="intervals" aria-label="Four cue intervals"></div>',
'',
'.plot .lane{stroke:#9d8b64;stroke-width:1.2}.plot .bar{fill:#d1af73;stroke:#815a32;stroke-width:1.3}.plot .bar-label{fill:#2c261b;stroke:none;font-size:13px}.plot .tick{font-size:11px}.row#intervals{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px}.row#intervals label{min-width:0}',
'''get allocation(){const order=[0,1,2,3].sort((a,b)=>this._s[a][0]-this._s[b][0]||a-b),last=[],lanes=Array(4);for(const i of order){const [s,e]=this._s[i];let lane=last.findIndex(x=>x<=s);if(lane<0)lane=last.length;last[lane]=e;lanes[i]=lane}return lanes}get laneCount(){return Math.max(...this.allocation)+1}''',
'''return Array.from({length:4},(_,i)=>{const start=integer(v?.[i]?.[0]??0,0,11),end=integer(v?.[i]?.[1]??1,start+1,12);return[start,end]})''',
'''const wrap=this.el('intervals');if(!wrap.children.length)for(let i=0;i<4;i++)for(let k=0;k<2;k++){const l=document.createElement('label'),n=document.createElement('input');l.textContent='Cue '+(i+1)+(k?' end':' start');n.type='number';n.min=k?'1':'0';n.max=k?'12':'11';n.id='r'+i+k;l.append(n);wrap.append(l)}for(let i=0;i<4;i++)for(let k=0;k<2;k++)this.on('r'+i+k,'input',()=>{const a=this.value;a[i][k]=this.el('r'+i+k).value;this.commit(a,'range-'+i+'-'+k)})''',
'''this.clearMarks();const a=this.allocation,x=v=>13+v*74/12;for(let i=0;i<4;i++)this.line(13,26+i*13,87,26+i*13,{class:'lane'});for(let i=0;i<4;i++){for(let k=0;k<2;k++)setInput(this.el('r'+i+k),this._s[i][k]);const [s,e]=this._s[i],y=20+a[i]*13;this.box(x(s),y,x(e)-x(s),11.5,{class:'bar','data-cue':i,'data-lane':a[i]});this.label((x(s)+x(e))/2,y+5.75,i+1,{class:'bar-label'})}for(let i=0;i<=12;i+=3)this.label(x(i),76,i,{class:'tick'});this.place(17+this.laneCount*16,86,17,13);this.status.textContent=this.laneCount+' minimum lanes • '+a.map((v,i)=>'cue '+(i+1)+' lane '+(v+1)).join(', ')''',
'readonly allocation:number[];readonly laneCount:number;','export type Value=number[][];')
add('scene-choice','Scene Choice','NO.107 • RANKED FICTIONAL SCENE CHOICE',
'Rank three fictional stage scenes on five local rehearsal cards. The tally panel computes an actual transfer round and identifies the remaining chosen scene; the stamp moves to its column.',
'Five complete rankings of M moon, F forest, H harbor. Count highest active preference; majority is more than half (3 of 5). Otherwise remove least-count scene; ties remove the last in fixed order M,F,H. Transfer preferences until a winner. Fictional local selection, not a real election.',
['MFH','MHF','FMH','FHM','HFM'],
'<div class="row" id="rankings" aria-label="Five scene cards"></div>',
'',
'.plot .tally{fill:#c6a674;stroke:#846239}.plot .winner{fill:#ecd096;stroke:#966d3e;stroke-width:2}.plot .bar{fill:#79532f;stroke:none}.plot .scene{font-size:13px;fill:#33261a;stroke:none}.row#rankings{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:5px}.row#rankings label{min-width:0}',
'''get rounds(){const active=['M','F','H'],out=[];while(active.length){let counts={M:0,F:0,H:0};for(const card of this._s){const k=[...card].find(x=>active.includes(x));if(k)counts[k]++}const winner=active.find(k=>counts[k]>=3)??(active.length===1?active[0]:null);if(winner){out.push({counts,eliminated:null,winner});break}let loss=active[0];for(const x of active)if(counts[x]<=counts[loss])loss=x;out.push({counts,eliminated:loss,winner:null});active.splice(active.indexOf(loss),1)}return out}get winner(){return this.rounds.at(-1).winner}''',
'''const allowed=['MFH','MHF','FMH','FHM','HMF','HFM'];return Array.from({length:5},(_,i)=>allowed.includes(v?.[i])?v[i]:'MFH')''',
'''const wrap=this.el('rankings');if(!wrap.children.length)for(let i=0;i<5;i++){const l=document.createElement('label'),n=document.createElement('select');l.textContent='Scene card '+(i+1);n.id='v'+i;for(const v of ['MFH','MHF','FMH','FHM','HMF','HFM']){const o=document.createElement('option');o.value=v;o.textContent=[...v].map(x=>({M:'Moon',F:'Forest',H:'Harbor'})[x]).join(' / ');n.append(o)}l.append(n);wrap.append(l)}for(let i=0;i<5;i++)this.on('v'+i,'change',()=>{const a=this._s.slice();a[i]=this.el('v'+i).value;this.commit(a,'card-'+i)})''',
'''for(let i=0;i<5;i++)setInput(this.el('v'+i),this._s[i]);this.clearMarks();const first=this.rounds[0].counts,last=this.rounds.at(-1).counts,names={M:'Moon',F:'Forest',H:'Harbor'};for(let i=0;i<3;i++){const k='MFH'[i],x=15+i*24;this.box(x,22,22,49,{class:k===this.winner?'winner':'tally','data-scene':k});this.label(x+11,30,names[k],{class:'scene'});this.label(x+11,42,'First '+first[k],{class:'scene'});this.label(x+11,56,'Final '+last[k],{class:'scene'});this.box(x+3,62,last[k]*3.2,3,{class:'bar'})}this.place(26+'MFH'.indexOf(this.winner)*24,82,17,15);this.status.textContent=this.rounds.map((r,i)=>'Round '+(i+1)+': '+Object.entries(r.counts).map(([k,v])=>names[k]+' '+v).join(', ')+(r.eliminated?' • remove '+names[r.eliminated]:' • chosen '+names[r.winner])).join(' | ')''',
'readonly rounds:ReadonlyArray<{counts:Record<string,number>;eliminated:string|null;winner:string|null}>;readonly winner:string;','export type Value=string[];')
add('dot-cell','Dot Cell','NO.108 • SIX-DOT LETTER PATTERN',
'Choose a basic uncontracted English Braille letter or edit six actual dot positions. The embossed paper cell shows the real Unicode pattern and its matching basic letter, with the separate punch following the highest active dot.',
'Mask 0–63; dot numbers 1–3 left column top-down and 4–6 right column top-down. Basic English A–Z uncontracted letter patterns only. Unknown/multimarker patterns remain custom; no translation or accessibility-device claim.',
1,
'<label>Basic letter<select id="letter"></select></label><div class="row" id="dots" aria-label="Six dot positions"></div><button id="clear" type="button">Clear dots</button>',
'',
'.plot .raised{fill:#e7c894;stroke:#7d5732;stroke-width:2.1;filter:drop-shadow(0 2px 1px #0007)}.plot .flat{fill:#b7a182;stroke:#967d59;stroke-width:1.2}.plot .dot-number{fill:#37271a;stroke:none;font-size:14px}.row#dots{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px}button[aria-pressed=true]{background:#704832;color:#fff1d6}',
'''get patterns(){return[1,3,9,25,17,11,27,19,10,26,5,7,13,29,21,15,31,23,14,30,37,39,58,45,61,53]}get letter(){const i=this.patterns.indexOf(this._s);return i<0?null:'ABCDEFGHIJKLMNOPQRSTUVWXYZ'[i]}get glyph(){return String.fromCodePoint(0x2800+this._s)}get raised(){return Array.from({length:6},(_,i)=>i+1).filter(i=>this._s&(1<<(i-1)))}''',
'''return integer(v,0,63)''',
'''const select=this.el('letter'),wrap=this.el('dots');if(!select.options.length){const blank=document.createElement('option');blank.value='0';blank.textContent='Blank / custom';select.append(blank);this.patterns.forEach((v,i)=>{const o=document.createElement('option');o.value=String(v);o.textContent='ABCDEFGHIJKLMNOPQRSTUVWXYZ'[i];select.append(o)});for(let i=1;i<=6;i++){const b=document.createElement('button');b.id='d'+i;b.type='button';b.textContent='Dot '+i;wrap.append(b)}}this.on('letter','change',()=>this.commit(select.value,'letter'));for(let i=1;i<=6;i++)this.on('d'+i,'click',()=>this.commit(this._s^(1<<(i-1)),'dot-'+i));this.on('clear','click',()=>this.commit(0,'clear'))''',
'''setInput(this.el('letter'),this.letter?this._s:0);this.clearMarks();const r=this.raised;for(let i=1;i<=6;i++){const col=i<=3?0:1,row=(i-1)%3,x=35+col*30,y=25+row*23,[cx,cy]=this.point(x,y);this.node('circle',{cx,cy,r:12,class:r.includes(i)?'raised':'flat','data-dot':i});this.label(x,y+11,i,{class:'dot-number'});this.el('d'+i)?.setAttribute('aria-pressed',String(r.includes(i)))}const last=r.at(-1);this.placePivot(last?(last<=3?35:65):83,last?25+((last-1)%3)*23:83,11,169/262,.5,.85);this.el('clear').disabled=this.disabled||!this._s;this.status.textContent='Pattern '+this.glyph+' • '+(this.letter?'Basic letter '+this.letter:'Custom or blank')+' • dots '+(r.join(', ')||'none')''',
'readonly patterns:number[];readonly letter:string|null;readonly glyph:string;readonly raised:number[];','export type Value=number;')
add('determinant-slate','Determinant Slate','NO.109 • EXACT THREE-BY-THREE DETERMINANT',
'Edit nine actual small values. The slate computes an exact determinant and the three signed first-row cofactor terms; a brass clamp marks negative, zero or positive orientation.',
'Nine row-major integers −3 through 3. Determinant via first-row cofactor expansion. Exposes signed cofactors, signed terms and exact sum; zero singular state is valid. Educational arithmetic only.',
[1,2,0,0,1,3,2,0,1],
'<div class="row" id="cells" aria-label="Matrix entries"></div>',
'',
'.plot .cell{fill:#a58a64;stroke:#735536}.plot .matrix-value{fill:#332419;stroke:none;font-size:16px}.plot .term{fill:#eed2a0;stroke:#443421;font-size:12px}.row#cells{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px}.row#cells label{min-width:0}',
'''get cofactors(){const [a,b,c,d,e,f,g,h,i]=this._s;return[e*i-f*h,-(d*i-f*g)||0,d*h-e*g]}get terms(){const x=this.cofactors;return this._s.slice(0,3).map((v,i)=>v*x[i]||0)}get determinant(){return this.terms.reduce((s,v)=>s+v,0)||0}''',
'''return Array.from({length:9},(_,i)=>integer(v?.[i]??0,-3,3))''',
'''const wrap=this.el('cells');if(!wrap.children.length)for(let i=0;i<9;i++){const l=document.createElement('label'),n=document.createElement('input');l.textContent='Cell '+(Math.floor(i/3)+1)+','+(i%3+1);n.id='c'+i;n.type='number';n.min='-3';n.max='3';l.append(n);wrap.append(l)}for(let i=0;i<9;i++)this.on('c'+i,'input',()=>{const a=this._s.slice();a[i]=this.el('c'+i).value;this.commit(a,'cell-'+i)})''',
'''this.clearMarks();for(let i=0;i<9;i++){setInput(this.el('c'+i),this._s[i]);const x=24+i%3*17,y=17+Math.floor(i/3)*15;this.box(x,y,16,14,{class:'cell','data-cell':i});this.label(x+8,y+7,this._s[i],{class:'matrix-value'})}this.terms.forEach((v,i)=>this.label(32+i*17,68,v,{class:'term','data-term':i}));const det=this.determinant;this.place(det<0?27:det>0?73:50,83,18,15);this.status.textContent='Cofactors '+this.cofactors.join(', ')+' • terms '+this.terms.join(' + ')+' • determinant '+det+(det===0?' (singular)':'')''',
'readonly cofactors:number[];readonly terms:number[];readonly determinant:number;','export type Value=number[];')
add('complex-plane','Complex Plane','NO.110 • COMPLEX PRODUCT GEOMETRY',
'Set two abstract complex numbers. Their true product is plotted as an actual vector on the wooden plane; the separate brass compass pointer turns toward its computed direction.',
'Four integers a,b,c,d in −3..3 for z=a+bi, w=c+di. Product (ac−bd, ad+bc), modulus hypot, argument atan2 in degrees; null argument at zero. Uniform coordinate scale and descriptive arithmetic only.',
{'a':2,'b':1,'c':1,'d':2},
'<div class="row"><label>First real<input id="a" type="number" min="-3" max="3"></label><label>First imaginary<input id="b" type="number" min="-3" max="3"></label><label>Second real<input id="c" type="number" min="-3" max="3"></label><label>Second imaginary<input id="d" type="number" min="-3" max="3"></label></div>',
'',
'.plot .axis{stroke:#aa8e68;stroke-width:1.7}.plot .first{stroke:#dfbd7f;stroke-width:2}.plot .second{stroke:#a8b59a;stroke-width:2}.plot .product{stroke:#f4cb76;stroke-width:3.5}.plot .end{fill:#e7c58a;stroke:#8b6538}.plot .vector-label{fill:#fae3b5;font-size:12px}',
'''get product(){const {a,b,c,d}=this._s;return[(a*c-b*d)||0,(a*d+b*c)||0]}get modulus(){return Math.hypot(...this.product)}get argument(){const [x,y]=this.product;return x||y?Math.atan2(y,x)*180/Math.PI:null}''',
'''return Object.fromEntries(['a','b','c','d'].map(k=>[k,integer(v?.[k],-3,3)]))''',
'''for(const k of ['a','b','c','d'])this.on(k,'input',()=>this.commit({...this._s,[k]:this.el(k).value},k))''',
'''for(const k of ['a','b','c','d'])setInput(this.el(k),this._s[k]);this.clearMarks();const p=this.product,vecs=[['first',[this._s.a,this._s.b]],['second',[this._s.c,this._s.d]],['product',p]],max=Math.max(3,...vecs.flatMap(x=>x[1].map(Math.abs))),scale=Math.min(this._w,this._h)*.32/max,center=this.point(50,50);this.line(15,50,85,50,{class:'axis'});this.line(50,15,50,85,{class:'axis'});for(const [key,[x,y]] of vecs){const q=[center[0]+x*scale,center[1]-y*scale];this.node('line',{x1:center[0],y1:center[1],x2:q[0],y2:q[1],class:key,'data-vector':key});this.node('circle',{cx:q[0],cy:q[1],r:key==='product'?5:3.4,class:'end','data-end':key})}this.label(50,88,'Product '+p[0]+(p[1]<0?' − ':' + ')+Math.abs(p[1])+'i',{class:'vector-label'});const desired=-(this.argument??0),current=this._turn??desired;this._turn=current+(((desired-current)%360+540)%360-180);this.placePivot(50,50,36*Math.min(this._w,this._h)/this._w,422/120,.123,.56,this._turn);this.el('mechanism').style.opacity=this.argument===null?'.25':'1';this.status.textContent='Product '+p[0]+(p[1]<0?' − ':' + ')+Math.abs(p[1])+'i • modulus '+this.modulus.toFixed(3)+' • argument '+(this.argument===null?'undefined':this.argument.toFixed(2)+'°')''',
'readonly product:number[];readonly modulus:number;readonly argument:number|null;','export interface Value {a:number;b:number;c:number;d:number}')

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
  data=(ROOT/'art/layers-n'/f"{s['slug']}-{kind}.webp").read_bytes();urls.append('data:image/webp;base64,'+base64.b64encode(data).decode())
 from PIL import Image
 width,height=Image.open(ROOT/'art/layers-n'/f"{s['slug']}-frame.webp").size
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
 (folder/'demo.html').write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{s["title"]} — Threadwing</title><style>body{{margin:auto;max-width:58rem;padding:20px;background:#eee1ca;color:#443428;font-family:Georgia,serif}}form{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,19rem),1fr));gap:24px}}a{{color:#784830}}button{{padding:10px}}</style><a href="../../index.html">← Workshop folio N</a><h1>{s["title"]}</h1><p>{html.escape(s["description"])}</p><form><{s["tag"]} name="choice"></{s["tag"]}><{s["tag"]} name="companion"></{s["tag"]}><button type="reset">Reset form</button></form><script type="module" src="./index.js?v={ver}"></script></html>')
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

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio N contracts](../../docs/folio-n/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
''')
 (folder/'NOTICE.md').write_text('Original native code and independently generated transparent alpha artwork for Threadwing Folio N. New original Folio N source. No third-party image, character, music or external data. No code or artwork license grant/public package asserted.\n')
 catalog.append({'slug':s['slug'],'tag':s['tag'],'title':s['title'],'serial':s['serial'],'description':s['description'],'keys':[s['slug']+'-frame',s['slug']+'-mechanism'],'example':f'<{s["tag"]} name="choice"></{s["tag"]}>','api':s['contract'],'versionKey':ver})
(ROOT/'catalog-expansion-n.json').write_text(json.dumps({'target':219,'priorLive':102,'expansionImplemented':8,'expansionLive':0,'components':catalog},indent=2,ensure_ascii=False)+'\n')
print('generated',len(catalog),'standalone native modules')
