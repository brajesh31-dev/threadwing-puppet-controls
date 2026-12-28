export interface StageHatchDetail {value:boolean;previous:boolean}
export declare class TwStageHatch extends HTMLElement {
  open:boolean;value:boolean;disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwStageHatch,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwStageHatch,event:CustomEvent<StageHatchDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-stage-hatch":TwStageHatch } }
