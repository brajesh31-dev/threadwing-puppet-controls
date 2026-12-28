export interface ChangeDetail {value:{text:string;width:number};previous:{text:string;width:number};action:string}
export declare class TwLineCompositor extends HTMLElement {
  value:{text:string;width:number};readonly lines:string[];disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwLineCompositor,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwLineCompositor,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-line-compositor":TwLineCompositor } }
