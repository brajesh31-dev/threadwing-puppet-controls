export interface PuppetSaluteDetail {value:"on"|"off";checked:boolean;previous:"on"|"off"}
export declare class TwPuppetSalute extends HTMLElement {
  checked:boolean; value:"on"|"off"; disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwPuppetSalute,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwPuppetSalute,event:CustomEvent<PuppetSaluteDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-puppet-salute":TwPuppetSalute } }
