export interface Value {capacity:number;keys:string[]}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwRecencyRack extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly oldest:string|null;readonly newest:string|null;touchResult(key:string):string[];
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwRecencyRack,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwRecencyRack,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-recency-rack":TwRecencyRack } }
