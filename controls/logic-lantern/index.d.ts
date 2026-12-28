export interface ChangeDetail {value:{bits:[boolean,boolean,boolean];op:string};previous:{bits:[boolean,boolean,boolean];op:string};action:string}
export declare class TwLogicLantern extends HTMLElement {
  value:{bits:[boolean,boolean,boolean];op:string};readonly result:boolean;disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwLogicLantern,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwLogicLantern,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-logic-lantern":TwLogicLantern } }
