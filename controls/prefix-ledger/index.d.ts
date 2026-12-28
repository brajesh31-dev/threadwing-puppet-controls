export interface Value {values:number[];start:number;end:number}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwPrefixLedger extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly prefix:number[];readonly sum:number;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwPrefixLedger,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwPrefixLedger,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-prefix-ledger":TwPrefixLedger } }
