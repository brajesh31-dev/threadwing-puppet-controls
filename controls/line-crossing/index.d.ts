export interface Value {m1:number;b1:number;m2:number;b2:number}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwLineCrossing extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly intersection:{kind:"point"|"parallel"|"coincident";point:number[]|null};
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwLineCrossing,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwLineCrossing,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-line-crossing":TwLineCrossing } }
