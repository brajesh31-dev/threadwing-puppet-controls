export interface ChangeDetail {value:{a:string[];b:string[];op:string};previous:{a:string[];b:string[];op:string};action:string}
export declare class TwSetLoom extends HTMLElement {
  value:{a:string[];b:string[];op:string};readonly result:string[];disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwSetLoom,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwSetLoom,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-set-loom":TwSetLoom } }
