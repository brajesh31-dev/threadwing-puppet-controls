export interface Value {a:number;b:number;c:number;d:number}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwComplexPlane extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly product:number[];readonly modulus:number;readonly argument:number|null;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwComplexPlane,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwComplexPlane,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-complex-plane":TwComplexPlane } }
