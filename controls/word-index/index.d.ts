export interface Value {text:string;query:string}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwWordIndex extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly frequencies:readonly {word:string;count:number}[];readonly occurrences:number;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwWordIndex,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwWordIndex,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-word-index":TwWordIndex } }
