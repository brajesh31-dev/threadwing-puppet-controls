export interface ScriptScrollDetail {value:string;previous:string;count:number;limit:number}
export declare class TwScriptScroll extends HTMLElement {
  value:string;limit:number;disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwScriptScroll,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-input"|"threadwing-change",listener:(this:TwScriptScroll,event:CustomEvent<ScriptScrollDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-script-scroll":TwScriptScroll } }
