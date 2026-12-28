export interface Value {items:number[];cursor:number}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwCycleSpool extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly slots:(number|null)[];readonly nextSlot:number;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwCycleSpool,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwCycleSpool,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-cycle-spool":TwCycleSpool } }
