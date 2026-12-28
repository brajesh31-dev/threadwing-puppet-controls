export interface ChangeDetail {value:"tools"|"cloth"|"papers";previous:"tools"|"cloth"|"papers";action:string}
export declare class TwPropCabinet extends HTMLElement {
  value:"tools"|"cloth"|"papers";disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwPropCabinet,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwPropCabinet,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-prop-cabinet":TwPropCabinet } }
