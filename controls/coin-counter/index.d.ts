export interface Value {amount:number;mask:number}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwCoinCounter extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly solution:number[]|null;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwCoinCounter,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwCoinCounter,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-coin-counter":TwCoinCounter } }
