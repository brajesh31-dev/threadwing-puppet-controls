export interface ChangeDetail {value:{raw:number;step:number};previous:{raw:number;step:number};action:string}
export declare class TwSnapRail extends HTMLElement {
  value:{raw:number;step:number};readonly snapped:number;disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwSnapRail,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwSnapRail,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-snap-rail":TwSnapRail } }
