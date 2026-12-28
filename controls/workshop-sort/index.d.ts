export interface ChangeDetail {value:{group:string;item:string};previous:{group:string;item:string};action:string}
export declare class TwWorkshopSort extends HTMLElement {
  value:{group:string;item:string};disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwWorkshopSort,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwWorkshopSort,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-workshop-sort":TwWorkshopSort } }
