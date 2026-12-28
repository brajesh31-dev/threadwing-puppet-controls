export interface ChangeDetail {value:[number,number];previous:[number,number];action:string}
export declare class TwPigmentBlend extends HTMLElement {
  value:[number,number];readonly color:string;disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwPigmentBlend,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwPigmentBlend,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-pigment-blend":TwPigmentBlend } }
