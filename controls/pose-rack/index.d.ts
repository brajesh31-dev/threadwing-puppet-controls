export interface PoseRackDetail {value:string[];previous:string[]}
export declare class TwPoseRack extends HTMLElement {
  value:string[];unavailable:string[];disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwPoseRack,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwPoseRack,event:CustomEvent<PoseRackDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-pose-rack":TwPoseRack } }
