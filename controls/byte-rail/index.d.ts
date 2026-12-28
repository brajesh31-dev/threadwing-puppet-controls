export interface Value {number:number;order:"big"|"little"}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwByteRail extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly bytes:number[];readonly hex:string;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwByteRail,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwByteRail,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-byte-rail":TwByteRail } }
