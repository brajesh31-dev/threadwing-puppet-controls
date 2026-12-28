export interface Value {mask:number;axis:"vertical"|"horizontal"|"diagonal"}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwMirrorStencil extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly mismatch:number[][];readonly repaired:number;partner(index:number):number;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwMirrorStencil,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwMirrorStencil,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-mirror-stencil":TwMirrorStencil } }
