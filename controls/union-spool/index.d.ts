export interface ChangeDetail {value:[number,number][];previous:[number,number][];action:string}
export declare class TwUnionSpool extends HTMLElement {
  value:[number,number][];readonly merged:[number,number][];readonly coverage:number;disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwUnionSpool,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwUnionSpool,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-union-spool":TwUnionSpool } }
