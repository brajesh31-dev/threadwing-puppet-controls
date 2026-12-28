export type Value=number;
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwPrecedenceLoom extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly links:number[][];readonly ordering:{order:string[];unresolved:string[];acyclic:boolean};
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwPrecedenceLoom,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwPrecedenceLoom,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-precedence-loom":TwPrecedenceLoom } }
