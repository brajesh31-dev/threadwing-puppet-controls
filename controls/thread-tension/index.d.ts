export interface ThreadTensionDetail {value:number;previous:number}
export declare class TwThreadTension extends HTMLElement {
  value:number; disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwThreadTension,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change"|"threadwing-input",listener:(this:TwThreadTension,event:CustomEvent<ThreadTensionDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-thread-tension":TwThreadTension } }
