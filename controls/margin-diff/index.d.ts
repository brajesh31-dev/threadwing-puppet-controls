export interface ChangeDetail {value:{before:string;after:string};previous:{before:string;after:string};action:string}
export declare class TwMarginDiff extends HTMLElement {
  value:{before:string;after:string};readonly diff:{prefix:string;removed:string;added:string;suffix:string};disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwMarginDiff,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwMarginDiff,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-margin-diff":TwMarginDiff } }
