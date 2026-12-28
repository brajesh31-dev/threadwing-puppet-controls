export interface ChangeDetail {value:{tone:string;weight:number;align:string};previous:{tone:string;weight:number;align:string};action:string}
export declare class TwDraftSeal extends HTMLElement {
  value:{tone:string;weight:number;align:string};readonly draft:{tone:string;weight:number;align:string};readonly dirty:boolean;disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwDraftSeal,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwDraftSeal,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-draft-seal":TwDraftSeal } }
