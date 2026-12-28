export interface Value {scenario:"steady"|"circulate"|"settle";start:"A"|"B"|"C";steps:number}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwProbabilityShuttle extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly matrix:number[][];readonly distribution:{numerators:number[];denominator:number};readonly leader:string;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwProbabilityShuttle,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwProbabilityShuttle,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-probability-shuttle":TwProbabilityShuttle } }
