export interface CurtainWindTimerDetail {action:"duration"|"start"|"pause"|"reset"|"finish";elapsed:number;running:boolean;duration:number;value:number}
export declare class TwCurtainWindTimer extends HTMLElement {
  duration:number;readonly elapsed:number;readonly running:boolean;readonly value:number;disabled:boolean;start():void;pause():void;reset():void;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwCurtainWindTimer,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwCurtainWindTimer,event:CustomEvent<CurtainWindTimerDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-curtain-wind-timer":TwCurtainWindTimer } }
