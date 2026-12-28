import assert from 'node:assert/strict';
import {resolve,dirname} from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
class MockHTMLElement{
 constructor(){this.attrs=new Map}
 attachInternals(){return{setFormValue(){},setValidity(){}}}
 attachShadow(){return this.shadowRoot={innerHTML:'',querySelector(){return{}},getElementById(){return{getAttribute(){return'0 0 300 200'}}},querySelectorAll(){return[]}}}
 hasAttribute(n){return this.attrs.has(n)}toggleAttribute(n,v){if(v)this.attrs.set(n,'');else this.attrs.delete(n)}
}
globalThis.HTMLElement=MockHTMLElement;const definitions=new Map;globalThis.customElements={define(n,c){definitions.set(n,c)}};
const slugs=['bracket-nest','triangle-brace','stencil-fill','pairing-shuttle','prefix-ledger','remainder-wheel','search-caliper','kernel-press'];
for(const n of slugs)await import(pathToFileURL(resolve(root,'controls',n,'index.js')));
const make=n=>{const C=definitions.get('tw-'+n);assert.ok(C);C.prototype.render=function(){};return new C};
let c=make('bracket-nest'),cases=0;
const alphabet='()[]{}';
for(let i=0;i<7776;i++){let n=i,s='';for(let j=0;j<5;j++){s+=alphabet[n%6];n=Math.floor(n/6)}c.value=s;let reduced=s;while(/\(\)|\[\]|\{\}/.test(reduced))reduced=reduced.replace(/\(\)|\[\]|\{\}/g,'');assert.equal(c.proof.valid,reduced==='');if(c.proof.completion!==null){const p=s+c.proof.completion;let r=p;while(/\(\)|\[\]|\{\}/.test(r))r=r.replace(/\(\)|\[\]|\{\}/g,'');assert.equal(r,'')}cases++}
c.value='([)]';assert.deepEqual(c.proof,{valid:false,index:2,expected:']',maxDepth:2,completion:null});c.value='text ([';assert.equal(c.value,'([');assert.equal(c.proof.completion,'])');c.value='';assert.equal(c.proof.valid,true);
c=make('triangle-brace');for(let a=1;a<=12;a++)for(let b=1;b<=12;b++)for(let d=1;d<=12;d++){c.value={a,b,c:d};const sorted=[a,b,d].sort((x,y)=>x-y),valid=sorted[0]+sorted[1]>sorted[2];assert.equal(c.valid,valid);if(valid){const [p,q,r]=c.vertices,dist=(x,y)=>Math.hypot(x[0]-y[0],x[1]-y[1]);assert.ok(Math.abs(dist(p,q)-d)<1e-9&&Math.abs(dist(p,r)-b)<1e-9&&Math.abs(dist(q,r)-a)<1e-9);assert.ok(Math.abs(c.area-r[1]*d/2)<1e-9)}else assert.equal(c.vertices,null);cases++}
c=make('stencil-fill');for(let i=0;i<256;i++)for(let seed=0;seed<16;seed++){const mask=(i*257+i*17)&65535;c.value={mask,seed};const a=new Array(16).fill(false);if(!(mask&(1<<seed)))a[seed]=true;for(let t=0;t<16;t++)for(let j=0;j<16;j++)if(!(mask&(1<<j)))a[j] ||= a.some((x,k)=>x&&Math.abs(j%4-k%4)+Math.abs(Math.floor(j/4)-Math.floor(k/4))===1);assert.deepEqual(c.region,a.flatMap((x,j)=>x?[j]:[]));cases++}
c=make('pairing-shuttle');for(let mask=0;mask<512;mask++){c.value=mask;let all=[];for(let candidate=0;candidate<512;candidate++){if(candidate&~mask)continue;const pairs=[];for(let i=0;i<9;i++)if(candidate&(1<<i))pairs.push([Math.floor(i/3),i%3]);if(new Set(pairs.map(x=>x[0])).size===pairs.length&&new Set(pairs.map(x=>x[1])).size===pairs.length)all.push(pairs)}all.sort((a,b)=>b.length-a.length||(JSON.stringify(a)<JSON.stringify(b)?-1:1));assert.deepEqual(c.matching,all[0]);cases++}
c=make('prefix-ledger');for(let i=0;i<100;i++)for(let a=0;a<5;a++)for(let b=0;b<5;b++){const values=Array.from({length:5},(_,j)=>(i*(j+3)+j*7)%19-9);c.value={values,start:a,end:b};assert.equal(c.sum,values.slice(Math.min(a,b),Math.max(a,b)+1).reduce((s,n)=>s+n,0));assert.deepEqual(c.prefix,Array.from({length:6},(_,j)=>values.slice(0,j).reduce((s,n)=>s+n,0)));cases++}let v=c.value;v.values[0]=9;assert.notDeepEqual(v,c.value);
c=make('remainder-wheel');for(let a=0;a<=24;a++)for(let b=0;b<=24;b++)for(let m=2;m<=12;m++){c.value={a,b,m};const exp=[];for(let x=0;x<m;x++)if(Number.isInteger((a*x-b)/m))exp.push(x);assert.deepEqual(c.solutions,exp);cases++}
c=make('search-caliper');for(let target=0;target<=30;target++){c.value=target;let index=c.items.findIndex(x=>x>=target);if(index<0)index=8;assert.equal(c.search.index,index);assert.equal(c.search.found,c.items.includes(target));assert.ok(c.search.trace.every(i=>i>=0&&i<8));assert.ok(c.search.trace.length<=4);cases++}
c=make('kernel-press');for(const name of ['identity','cross','horizontal edge','sharpen'])for(let n=0;n<256;n++){const cells=Array.from({length:9},(_,i)=>(n*(i+1)+i*3)%7-3);c.value={cells,kernel:name};const [a,b,d,e,f,g,h,i,j]=cells;const expected={identity:f,cross:b+e+f+g+i,'horizontal edge':d+g+j-a-e-h,sharpen:5*f-b-e-g-i}[name];assert.equal(c.result,expected);cases++}
console.log('PASS '+cases+' independent model cases across bracket, triangle, flood region, matching, prefix sum, modular congruence, binary lower-bound and weighted stencil. Browser NOT asserted.');
