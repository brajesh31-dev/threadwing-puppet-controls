export interface ChangeDetail {value:{start:string;end:string};previous:{start:string;end:string};action:string}
export declare class TwDateSpan extends HTMLElement {
  value:{start:string;end:string};readonly days:number;readonly weekdays:number;disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwDateSpan,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwDateSpan,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-date-span":TwDateSpan } }
