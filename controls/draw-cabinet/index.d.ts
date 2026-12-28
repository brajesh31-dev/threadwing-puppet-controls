export interface ChangeDetail {value:{seed:number;drawn:number};previous:{seed:number;drawn:number};action:string}
export declare class TwDrawCabinet extends HTMLElement {
  value:{seed:number;drawn:number};readonly drawn:string[];disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwDrawCabinet,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwDrawCabinet,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-draw-cabinet":TwDrawCabinet } }
