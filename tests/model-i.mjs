import assert from 'node:assert/strict';
import {resolve,dirname} from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
class MockHTMLElement{
  constructor(){this.attrs=new Map;this.isConnected=false}
  attachInternals(){return{setFormValue(){},setValidity(){}}}
  attachShadow(){return this.shadowRoot={innerHTML:'',querySelector(){return{}},getElementById(){return{}},querySelectorAll(){return[]}}}
  hasAttribute(n){return this.attrs.has(n)}toggleAttribute(n,v){if(v)this.attrs.set(n,'');else this.attrs.delete(n)}
}
globalThis.HTMLElement=MockHTMLElement;const definitions=new Map;globalThis.customElements={define(n,c){definitions.set(n,c)}};
const slugs=['priority-dispenser','run-ribbon','check-punch','lap-spool','segment-tray','angle-stage','word-index','match-thread'];
for(const n of slugs)await import(pathToFileURL(resolve(root,'controls',n,'index.js')));
const make=n=>{const C=definitions.get('tw-'+n);assert.ok(C);C.prototype.render=function(){};return new C};
let c=make('priority-dispenser');c.value={queue:[{id:4,label:'Mask',priority:2},{id:1,label:'Cord',priority:4},{id:2,label:'Bell',priority:4},{id:3,label:'Pin',priority:4},{id:2,label:'Paper',priority:5}],nextId:1};assert.deepEqual(c.ordered.map(x=>x.id),[1,2,3,4]);assert.equal(c.value.nextId,5);let q=c.value;q.queue[0].priority=5;assert.equal(c.value.queue[0].priority,2);
c=make('run-ribbon');for(const s of ['AAABBBCCDAA','😀😀ţţ ','','a\u0301a\u0301','雪雪🎭']){c.value={source:s};assert.equal(c.runs.map(([a,n])=>a.repeat(n)).join(''),s)}c.value={source:'😀'.repeat(80)};assert.equal([...c.value.source].length,64);
c=make('check-punch');let cases=0;for(let i=0;i<100000;i+=197){const t=String(i).padStart(5,'0'),d=(10-[...t].reduce((a,x,j)=>a+Number(x)*(j%2?3:1),0)%10)%10;c.value={digits:t+d};assert.equal(c.expected,d);assert.equal(c.valid,true);c.value={digits:t+(d+1)%10};assert.equal(c.valid,false);cases++}
c=make('lap-spool');c.value={elapsedMs:204,laps:[50,55,250,-1],running:false};assert.deepEqual(c.value,{elapsedMs:204,laps:[50,55,204],running:false});c.value={elapsedMs:100,laps:[],running:true};const start=c.elapsed;await new Promise(r=>setTimeout(r,40));assert.ok(c.elapsed-start>=25);c.value={...c.value,running:false};const pause=c.elapsed;await new Promise(r=>setTimeout(r,20));assert.equal(c.elapsed,pause);
c=make('segment-tray');for(let a=0;a<=150;a+=10)for(let b=0;b<=150;b+=10)for(let d=0;d<=150;d+=10){c.value={parts:[a,b,d]};assert.equal(c.value.parts.reduce((s,n)=>s+n,0)+c.remainder,100);assert.ok(c.remainder>=0)}
c=make('angle-stage');for(let a=-10;a<=370;a+=5){c.value={angle:a};assert.equal(c.value.angle,Math.max(0,Math.min(359,a)))}
c=make('word-index');c.value={text:'Élan élan thread THREAD mask',query:'thread'};assert.deepEqual(c.frequencies,[{word:'élan',count:2},{word:'thread',count:2},{word:'mask',count:1}]);assert.equal(c.occurrences,2);c.value={text:'a.b a*b',query:'a.b'};assert.equal(c.occurrences,1);
function brute(a,b){const x=[...a],y=[...b];let best=0;for(let mask=0;mask<1<<x.length;mask++){const seq=x.filter((_,i)=>mask>>i&1);let at=0;for(const z of y)if(z===seq[at])at++;if(at===seq.length)best=Math.max(best,at)}return best}
c=make('match-thread');let comparisons=0;for(const a of ['','ABC','BAC','ABBA','😀AC','AAAAA','AABBC'])for(const b of ['','CAB','AB','BABA','😀C','BBBBB','CCBAA']){c.value={left:a,right:b};const p=c.pairs;assert.equal(p.length,brute(a,b));assert.equal(c.subsequence,[...a].filter((_,i)=>p.some(x=>x[0]===i)).join(''));for(let i=0;i<p.length;i++){assert.equal([...a][p[i][0]],[...b][p[i][1]]);if(i)assert.ok(p[i][0]>p[i-1][0]&&p[i][1]>p[i-1][1])}comparisons++}
console.log('PASS native class model methods: '+cases+' synthetic check cases; 4096 constrained allocation cases; '+comparisons+' LCS exhaustive comparisons, monotonic timing, Unicode run/token behavior, clone isolation. Browser behavior NOT asserted.');
