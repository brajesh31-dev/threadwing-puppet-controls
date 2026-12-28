export interface Value {mask:number;seed:number}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwStencilFill extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly region:number[];
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwStencilFill,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwStencilFill,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-stencil-fill":TwStencilFill } }
