export interface Value {mask:number;generation:number}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwLifeStencil extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly next:number;readonly changes:number[];
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwLifeStencil,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwLifeStencil,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-life-stencil":TwLifeStencil } }
