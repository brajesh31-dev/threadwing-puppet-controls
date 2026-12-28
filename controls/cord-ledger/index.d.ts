export interface CordLedgerDetail {value:number;right:number;total:number;previous:number;action:"left"|"right"|"reset"}
export declare class TwCordLedger extends HTMLElement {
  value:number;total:number;readonly right:number;disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwCordLedger,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwCordLedger,event:CustomEvent<CordLedgerDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-cord-ledger":TwCordLedger } }
