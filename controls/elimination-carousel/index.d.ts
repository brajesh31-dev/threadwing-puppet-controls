export interface Value {size:number;step:number;turn:number}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwEliminationCarousel extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly order:number[];readonly remaining:number[];readonly survivor:number;readonly nextLabel:number;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwEliminationCarousel,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwEliminationCarousel,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-elimination-carousel":TwEliminationCarousel } }
