export interface Value {day:number;mask:number}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwWeeklyLeaf extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly offsets:number[];
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwWeeklyLeaf,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwWeeklyLeaf,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-weekly-leaf":TwWeeklyLeaf } }
