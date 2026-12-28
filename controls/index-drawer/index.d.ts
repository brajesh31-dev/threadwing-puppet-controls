export interface ChangeDetail {value:{query:string;selected:string};previous:{query:string;selected:string};action:string}
export declare class TwIndexDrawer extends HTMLElement {
  value:{query:string;selected:string};readonly matches:string[];disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwIndexDrawer,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwIndexDrawer,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-index-drawer":TwIndexDrawer } }
