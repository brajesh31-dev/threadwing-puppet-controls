export interface ChangeDetail {value:{fg:string;bg:string};previous:{fg:string;bg:string};action:string}
export declare class TwContrastLens extends HTMLElement {
  value:{fg:string;bg:string};readonly ratio:number;disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwContrastLens,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwContrastLens,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-contrast-lens":TwContrastLens } }
