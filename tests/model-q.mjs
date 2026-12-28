import assert from 'node:assert/strict';
import {resolve,dirname} from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
class MockHTMLElement{
 constructor(){this.attrs=new Map}
 attachInternals(){return{setFormValue(){},setValidity(){}}}
 attachShadow(){return this.shadowRoot={innerHTML:'',querySelector(){return{}},getElementById(){return{getAttribute(){return'0 0 300 200'}}},querySelectorAll(){return[]}}}
 hasAttribute(n){return this.attrs.has(n)}toggleAttribute(n,v){if(v)this.attrs.set(n,'');else this.attrs.delete(n)}dispatchEvent(){}
}
globalThis.HTMLElement=MockHTMLElement;const definitions=new Map;globalThis.customElements={define(n,c){definitions.set(n,c)}};
const slugs=['horner-rack','window-sum-slate','partition-tower','line-crossing','gray-code-rail','circle-chord','roman-tablet','sequence-period'];
for(const n of slugs)await import(pathToFileURL(resolve(root,'controls',n,'index.js')));
const make=n=>{const C=definitions.get('tw-'+n);assert.ok(C);C.prototype.render=function(){};return new C};
let c=make('horner-rack'),cases=0;
for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)for(let d=-2;d<=2;d++)for(let e=-2;e<=2;e++)for(let x=-3;x<=3;x++){c.value={coefficients:[a,b,d,e],x};assert.deepEqual(c.trace,[a,a*x+b,a*x*x+b*x+d,a*x**3+b*x*x+d*x+e]);assert.equal(c.result,a*x**3+b*x*x+d*x+e);cases++}
c=make('window-sum-slate');const m=[[3,-1,2,4],[0,5,-2,1],[2,3,4,-1],[1,0,2,6]];for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(let d=0;d<4;d++)for(let e=0;e<4;e++){c.value={top:a,bottom:b,left:d,right:e};const expected=m.flatMap((row,r)=>row.flatMap((value,column)=>r>=Math.min(a,b)&&r<=Math.max(a,b)&&column>=Math.min(d,e)&&column<=Math.max(d,e)?[{row:r,column,value}]:[]));assert.deepEqual(c.selection,expected);assert.equal(c.result,expected.reduce((s,v)=>s+v.value,0));cases++}
c=make('partition-tower');for(let n=0;n<=12;n++)for(let cap=1;cap<=12;cap++){c.value={n,cap};const result=[];function enumerate(sum,k,p){if(sum===0){result.push(p.slice());return}if(k<1)return;for(let i=0;i*k<=sum;i++)enumerate(sum-i*k,k-1,[...p,...Array(i).fill(k)])}enumerate(n,cap,[]);assert.equal(c.count,result.length);const keys=new Set(result.map(p=>p.join(',')));assert.ok(c.examples.every(p=>keys.has(p.join(','))));assert.equal(c.examples.length,Math.min(4,result.length));cases++}
c=make('line-crossing');for(let m1=-3;m1<=3;m1++)for(let b1=-3;b1<=3;b1++)for(let m2=-3;m2<=3;m2++)for(let b2=-3;b2<=3;b2++){c.value={m1,b1,m2,b2};const v=c.intersection;if(m1===m2){assert.equal(v.kind,b1===b2?'coincident':'parallel');assert.equal(v.point,null)}else{assert.equal(v.kind,'point');assert.ok(Math.abs(v.point[1]-(m1*v.point[0]+b1))<1e-9);assert.ok(Math.abs(v.point[1]-(m2*v.point[0]+b2))<1e-9)}cases++}
c=make('gray-code-rail');let gray=[0];while(gray.length<256){const n=gray.length;gray=[...gray,...gray.slice().reverse().map(x=>n+x)]}for(let n=0;n<256;n++){c.value=n;assert.equal(c.gray,gray[n]);assert.equal(c.decodeGray(gray[n]),n);if(n>0){const d=gray[n]^gray[n-1];assert.equal(d&(d-1),0)}cases++}
c=make('circle-chord');for(let radius=1;radius<=10;radius++)for(let height=-10;height<=10;height++){c.value={radius,height};if(Math.abs(height)>radius)assert.equal(c.length,null);else assert.ok(Math.abs(c.length*c.length/4+height*height-radius*radius)<1e-9);cases++}
c=make('roman-tablet');const th=['','M','MM','MMM'],h=['','C','CC','CCC','CD','D','DC','DCC','DCCC','CM'],t=['','X','XX','XXX','XL','L','LX','LXX','LXXX','XC'],u=['','I','II','III','IV','V','VI','VII','VIII','IX'];for(let n=1;n<=3999;n++){c.value=n;assert.equal(c.roman,th[Math.floor(n/1000)]+h[Math.floor(n/100)%10]+t[Math.floor(n/10)%10]+u[n%10]);assert.equal(c.tokens.reduce((a,b)=>a+b.value,0),n);cases++}
c=make('sequence-period');for(let n=0;n<=12;n++)for(let bits=0;bits<2**n;bits++){const s=n===0?'':bits.toString(2).padStart(n,'0').replaceAll('0','A').replaceAll('1','B');c.value=s;let p=0;for(let k=1;k<=n;k++)if(n%k===0&&[...s].every((v,i)=>v===s[i%k])){p=k;break}assert.equal(c.period,p);assert.equal(c.block,s.substring(0,p));cases++}
console.log('PASS '+cases+' independent domain cases across eight new controls');
