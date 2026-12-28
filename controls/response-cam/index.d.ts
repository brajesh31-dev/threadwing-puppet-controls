export interface ChangeDetail {value:{input:number;mode:string};previous:{input:number;mode:string};action:string}
export declare class TwResponseCam extends HTMLElement {
  value:{input:number;mode:string};readonly output:number;disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwResponseCam,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwResponseCam,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-response-cam":TwResponseCam } }
