export interface ChangeDetail {value:{a:[number,number];b:[number,number]};previous:{a:[number,number];b:[number,number]};action:string}
export declare class TwOverlapRail extends HTMLElement {
  value:{a:[number,number];b:[number,number]};readonly overlap:number;disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwOverlapRail,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwOverlapRail,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-overlap-rail":TwOverlapRail } }
