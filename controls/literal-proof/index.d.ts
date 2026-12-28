export interface ChangeDetail {value:{text:string;find:string;replace:string};previous:{text:string;find:string;replace:string};action:string}
export declare class TwLiteralProof extends HTMLElement {
  value:{text:string;find:string;replace:string};readonly preview:string;readonly matches:number;disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwLiteralProof,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwLiteralProof,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-literal-proof":TwLiteralProof } }
