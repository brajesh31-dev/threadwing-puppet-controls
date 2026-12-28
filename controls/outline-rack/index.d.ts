export interface ChangeDetail {value:{expanded:string[];selected:string};previous:{expanded:string[];selected:string};action:string}
export declare class TwOutlineRack extends HTMLElement {
  value:{expanded:string[];selected:string};disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwOutlineRack,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwOutlineRack,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-outline-rack":TwOutlineRack } }
