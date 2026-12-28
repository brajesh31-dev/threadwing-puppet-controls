export interface ChangeDetail {value:{signal:number;low:number;high:number;open:boolean};previous:{signal:number;low:number;high:number;open:boolean};action:string}
export declare class TwHysteresisGate extends HTMLElement {
  value:{signal:number;low:number;high:number;open:boolean};disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwHysteresisGate,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwHysteresisGate,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-hysteresis-gate":TwHysteresisGate } }
