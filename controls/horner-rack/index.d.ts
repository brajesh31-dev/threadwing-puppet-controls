export interface Value {coefficients:number[];x:number}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwHornerRack extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly trace:number[];readonly result:number;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwHornerRack,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwHornerRack,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-horner-rack":TwHornerRack } }
