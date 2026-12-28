export interface BobbinChange {value:number;previous:number;action:"wind"|"remove"|"reset"}
export declare class TwBobbinStepper extends HTMLElement {
  value:number;disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwBobbinStepper,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwBobbinStepper,event:CustomEvent<BobbinChange>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-bobbin-stepper":TwBobbinStepper } }
