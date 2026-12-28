export interface ChangeDetail {value:{key:string;descending:boolean};previous:{key:string;descending:boolean};action:string}
export declare class TwSortShelf extends HTMLElement {
  value:{key:string;descending:boolean};readonly order:string[];disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwSortShelf,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwSortShelf,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-sort-shelf":TwSortShelf } }
