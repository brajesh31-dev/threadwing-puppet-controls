export interface CueClampDetail {value:"set"|"released";checked:boolean;previous:"set"|"released"}
export declare class TwCueClamp extends HTMLElement {
  checked:boolean;value:"set"|"released";disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwCueClamp,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwCueClamp,event:CustomEvent<CueClampDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-cue-clamp":TwCueClamp } }
