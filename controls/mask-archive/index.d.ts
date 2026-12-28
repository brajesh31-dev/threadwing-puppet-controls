export interface MaskFilterDetail {query:string;tone:string;matches:string[]}
export interface MaskArchiveDetail {value:string;previous:string}
export declare class TwMaskArchive extends HTMLElement {
  value:string;query:string;tone:string;readonly matches:string[];disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwMaskArchive,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-filter",listener:(this:TwMaskArchive,event:CustomEvent<MaskFilterDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwMaskArchive,event:CustomEvent<MaskArchiveDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-mask-archive":TwMaskArchive } }
