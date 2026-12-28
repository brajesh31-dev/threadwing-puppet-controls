export interface Value {source:string;mask:number}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwTokenSegmentation extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly dictionary:string[];readonly segmentation:string[]|null;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwTokenSegmentation,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwTokenSegmentation,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-token-segmentation":TwTokenSegmentation } }
