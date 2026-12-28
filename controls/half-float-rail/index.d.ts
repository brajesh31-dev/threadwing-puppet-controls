export type Value=number;
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwHalfFloatRail extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly fields:{sign:number;exp:number;frac:number};readonly decoded:{classification:string;negative:boolean;value:number|null};readonly display:string;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwHalfFloatRail,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwHalfFloatRail,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-half-float-rail":TwHalfFloatRail } }
