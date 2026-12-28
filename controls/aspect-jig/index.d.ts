export interface ChangeDetail {value:{width:number;height:number;locked:boolean};previous:{width:number;height:number;locked:boolean};action:string}
export declare class TwAspectJig extends HTMLElement {
  value:{width:number;height:number;locked:boolean};disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwAspectJig,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwAspectJig,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-aspect-jig":TwAspectJig } }
