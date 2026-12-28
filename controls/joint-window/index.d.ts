export interface JointWindowDetail {value:[number,number];previous:[number,number];endpoint:"low"|"high";span:number}
export declare class TwJointWindow extends HTMLElement {
  value:[number,number];low:number;high:number;disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwJointWindow,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-input"|"threadwing-change",listener:(this:TwJointWindow,event:CustomEvent<JointWindowDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-joint-window":TwJointWindow } }
