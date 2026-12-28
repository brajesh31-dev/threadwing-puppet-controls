export interface Ticket {id:number; label:string; priority:number}
export interface Value {queue:Ticket[];nextId:number}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwPriorityDispenser extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly ordered: readonly Ticket[];
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwPriorityDispenser,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwPriorityDispenser,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-priority-dispenser":TwPriorityDispenser } }
