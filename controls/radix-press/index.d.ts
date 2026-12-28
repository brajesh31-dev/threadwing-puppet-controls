export interface ChangeDetail {value:{number:number;radix:number};previous:{number:number;radix:number};action:string}
export declare class TwRadixPress extends HTMLElement {
  value:{number:number;radix:number};readonly numeral:string;disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwRadixPress,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwRadixPress,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-radix-press":TwRadixPress } }
