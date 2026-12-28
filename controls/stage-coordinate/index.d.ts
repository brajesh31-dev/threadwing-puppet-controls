export interface ChangeDetail {value:[number,number];previous:[number,number];action:string}
export declare class TwStageCoordinate extends HTMLElement {
  value:[number,number];disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwStageCoordinate,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwStageCoordinate,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-stage-coordinate":TwStageCoordinate } }
