export interface PropRailDetail {value:string[];previous:string[]}
export declare class TwPropRail extends HTMLElement {
  get value():string[];set value(value:string[]);disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwPropRail,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwPropRail,event:CustomEvent<PropRailDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-prop-rail":TwPropRail } }
