export interface ChangeDetail {value:{phase:number;branch:string;reviewed:boolean};previous:{phase:number;branch:string;reviewed:boolean};action:string}
export declare class TwBranchGate extends HTMLElement {
  value:{phase:number;branch:string;reviewed:boolean};disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwBranchGate,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwBranchGate,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-branch-gate":TwBranchGate } }
