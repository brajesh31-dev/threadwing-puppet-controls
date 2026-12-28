export interface CueRibbonDetail {value:string[];previous:string[];action:"add"|"remove"|"clear"|"undo";id:string|null}
export declare class TwCueRibbon extends HTMLElement {
  value:string[];disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwCueRibbon,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwCueRibbon,event:CustomEvent<CueRibbonDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-cue-ribbon":TwCueRibbon } }
