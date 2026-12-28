export interface Value {digits:string}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwCheckPunch extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly expected:number|null;readonly valid:boolean;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwCheckPunch,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwCheckPunch,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-check-punch":TwCheckPunch } }
