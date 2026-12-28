export interface ChangeDetail {value:{mm:number;unit:"mm"|"cm"};previous:{mm:number;unit:"mm"|"cm"};action:string}
export declare class TwUnitGauge extends HTMLElement {
  value:{mm:number;unit:"mm"|"cm"};disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwUnitGauge,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwUnitGauge,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-unit-gauge":TwUnitGauge } }
