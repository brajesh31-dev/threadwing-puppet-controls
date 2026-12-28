export interface Value {left:string;right:string}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwMatchThread extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly pairs:ReadonlyArray<readonly [number,number]>;readonly subsequence:string;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwMatchThread,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwMatchThread,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-match-thread":TwMatchThread } }
