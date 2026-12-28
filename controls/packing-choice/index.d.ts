export interface Value {capacity:number;mask:number}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwPackingChoice extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly props:number[][];readonly optimum:{items:string[];weight:number;score:number};
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwPackingChoice,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwPackingChoice,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-packing-choice":TwPackingChoice } }
