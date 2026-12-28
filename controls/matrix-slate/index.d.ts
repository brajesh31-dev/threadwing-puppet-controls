export interface ChangeDetail {value:{cells:number[];transposed:boolean};previous:{cells:number[];transposed:boolean};action:string}
export declare class TwMatrixSlate extends HTMLElement {
  value:{cells:number[];transposed:boolean};readonly matrix:number[][];disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwMatrixSlate,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwMatrixSlate,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-matrix-slate":TwMatrixSlate } }
