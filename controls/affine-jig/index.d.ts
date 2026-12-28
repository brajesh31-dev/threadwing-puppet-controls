export interface Value {sx:number;sy:number;shear:number;tx:number;ty:number}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwAffineJig extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly vertices:number[][];readonly signedArea:number;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwAffineJig,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwAffineJig,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-affine-jig":TwAffineJig } }
