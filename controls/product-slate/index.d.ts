export interface Value {a:number[];b:number[]}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwProductSlate extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly product:number[];readonly leader:number;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwProductSlate,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwProductSlate,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-product-slate":TwProductSlate } }
