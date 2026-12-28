export interface ChangeDetail {value:{y1:number;y2:number;t:number};previous:{y1:number;y2:number;t:number};action:string}
export declare class TwCurveString extends HTMLElement {
  value:{y1:number;y2:number;t:number};readonly output:number;disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwCurveString,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwCurveString,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-curve-string":TwCurveString } }
