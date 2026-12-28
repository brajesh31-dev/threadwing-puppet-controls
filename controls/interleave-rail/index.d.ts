export interface Value {left:string;right:string;pattern:string}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwInterleaveRail extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly weave:{output:string;usedA:number;usedB:number;remainingA:string;remainingB:string;error:number|null;complete:boolean};
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwInterleaveRail,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwInterleaveRail,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-interleave-rail":TwInterleaveRail } }
