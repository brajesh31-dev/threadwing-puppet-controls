export interface Value {top:number;bottom:number;left:number;right:number}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwWindowSumSlate extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly matrix:number[][];readonly selection:{row:number;column:number;value:number}[];readonly result:number;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwWindowSumSlate,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwWindowSumSlate,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-window-sum-slate":TwWindowSumSlate } }
