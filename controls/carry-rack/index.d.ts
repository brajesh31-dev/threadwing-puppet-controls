export interface Value {a:number;b:number}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwCarryRack extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly sum:number;readonly columns:ReadonlyArray<{a:number;b:number;incoming:number;digit:number;outgoing:number}>;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwCarryRack,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwCarryRack,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-carry-rack":TwCarryRack } }
