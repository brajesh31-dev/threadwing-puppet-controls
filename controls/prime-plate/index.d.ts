export interface Value {limit:number;inspect:number}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwPrimePlate extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly primes:number[];readonly factor:number;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwPrimePlate,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwPrimePlate,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-prime-plate":TwPrimePlate } }
