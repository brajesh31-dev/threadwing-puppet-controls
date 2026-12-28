export interface ChangeDetail {value:{page:number;size:number};previous:{page:number;size:number};action:string}
export declare class TwPageSlicer extends HTMLElement {
  value:{page:number;size:number};readonly items:string[];disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwPageSlicer,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwPageSlicer,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-page-slicer":TwPageSlicer } }
