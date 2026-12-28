export interface ChangeDetail {value:[number,number];previous:[number,number];action:string}
export declare class TwFractionWheel extends HTMLElement {
  value:[number,number];readonly reduced:[number,number];disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwFractionWheel,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwFractionWheel,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-fraction-wheel":TwFractionWheel } }
