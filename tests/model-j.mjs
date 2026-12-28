import assert from 'node:assert/strict';
import {resolve,dirname} from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
class MockHTMLElement{
 constructor(){this.attrs=new Map}
 attachInternals(){return{setFormValue(){}}}
 attachShadow(){return this.shadowRoot={innerHTML:'',querySelector(){return{}},getElementById(){return{}},querySelectorAll(){return[]}}}
 hasAttribute(n){return this.attrs.has(n)}toggleAttribute(n,v){if(v)this.attrs.set(n,'');else this.attrs.delete(n)}
}
globalThis.HTMLElement=MockHTMLElement;const definitions=new Map;globalThis.customElements={define(n,c){definitions.set(n,c)}};
const slugs=['cord-network','coin-counter','weekly-leaf','permutation-rack','domino-jig','automaton-gate','parcel-nest','gear-coupler'];
for(const n of slugs)await import(pathToFileURL(resolve(root,'controls',n,'index.js')));
const make=n=>{const C=definitions.get('tw-'+n);assert.ok(C);C.prototype.render=function(){};return new C};
let c=make('cord-network'),cases=0;
const links=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
for(let mask=0;mask<64;mask++){c.value=mask;const reach=Array.from({length:4},(_,a)=>Array.from({length:4},(_,b)=>a===b));links.forEach(([a,b],i)=>{if(mask>>i&1)reach[a][b]=reach[b][a]=true});for(let k=0;k<4;k++)for(let a=0;a<4;a++)for(let b=0;b<4;b++)reach[a][b] ||= reach[a][k]&&reach[k][b];const expected=[];for(let i=0;i<4;i++)if(!expected.some(g=>g.includes('ABCD'[i])))expected.push([0,1,2,3].filter(j=>reach[i][j]).map(j=>'ABCD'[j]));assert.deepEqual(c.groups,expected);cases++}
c=make('coin-counter');for(let mask=0;mask<16;mask++)for(let amount=0;amount<=40;amount++){c.value={amount,mask};let min=Infinity;const ds=[1,3,7,10];for(let a=0;a<=amount;a++)for(let b=0;b<=amount/3;b++)for(let d=0;d<=amount/7;d++)for(let e=0;e<=amount/10;e++){let arr=[a,b,d,e];if(arr.some((n,i)=>n&&!(mask>>i&1)))continue;if(arr.reduce((s,n,i)=>s+n*ds[i],0)===amount)min=Math.min(min,a+b+d+e)}const sol=c.solution;assert.equal(sol===null?Infinity:sol.length,min);if(sol)assert.equal(sol.reduce((s,n)=>s+n,0),amount);cases++}
c=make('weekly-leaf');for(let day=0;day<7;day++)for(let mask=0;mask<128;mask++){c.value={day,mask};const exp=Array.from({length:42},(_,i)=>i).filter(i=>mask>>(i+day)%7&1).slice(0,6);assert.deepEqual(c.offsets,exp);cases++}
c=make('permutation-rack');const permutations=(a)=>a.length===0?['']:a.flatMap(x=>permutations(a.filter(y=>x!==y)).map(y=>x+y));const perms=permutations(['A','B','C','D']);for(let i=0;i<24;i++){c.value=i;assert.equal(c.order.join(''),perms[i]);cases++}
c=make('domino-jig');for(let cell=0;cell<16;cell++)for(const vertical of [false,true]){const b=vertical?cell+4:cell+1;const valid=b<16&&(vertical||cell%4!==3);c.value=[{cell,vertical},{cell,vertical}];assert.equal(c.value.length,valid?1:0);assert.equal(c.occupied.length,valid?2:0);cases++}c.value=[0,2,4,6,8,10,12,14].map(cell=>({cell,vertical:false}));assert.equal(c.occupied.length,16);let v=c.value;v[0].cell=12;assert.equal(c.value[0].cell,0);
c=make('automaton-gate');for(let n=0;n<512;n++){const input=n.toString(2).replace(/0/g,'A').replace(/1/g,'B');c.value=input;assert.equal(c.accepted,input.endsWith('ABA'));for(let j=0;j<=input.length;j++){const s=input.slice(0,j),expected=[3,2,1,0].find(i=>s.endsWith('ABA'.slice(0,i)));assert.equal(c.trace[j],expected)}cases++}c.value='ab!a?';assert.equal(c.value,'ABA');
c=make('parcel-nest');for(let n=0;n<512;n++){const arr=Array.from({length:6},(_,i)=>1+((n>>(i%5))+i*3)%10);c.value=arr;const capacity=[],bins=[];for(const x of arr){let i=capacity.findIndex(y=>y>=x);if(i<0){i=capacity.length;capacity.push(10);bins.push([])}capacity[i]-=x;bins[i].push(x)}assert.deepEqual(c.bins,bins);assert.ok(c.bins.every(b=>b.reduce((s,n)=>s+n,0)<=10));cases++}
c=make('gear-coupler');for(let driver=12;driver<=60;driver+=4)for(let driven=12;driven<=60;driven+=4)for(let angle=0;angle<360;angle+=31){c.value={driver,driven,angle};const expected=((360-(angle*driver/driven)%360)%360);assert.ok(Math.abs(c.drivenAngle-expected)<1e-9);assert.equal(c.ratio,driver/driven);cases++}
console.log('PASS '+cases+' independent model cases, graph reachability, token change exhaustive oracle, recurrence, permutation, domino, DFA, bin packing, gear ratio. Browser NOT asserted.');
