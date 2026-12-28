export type Value=string;
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwBracketNest extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly proof:{valid:boolean;index:number|null;expected:string|null;maxDepth:number;completion:string|null};
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwBracketNest,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwBracketNest,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-bracket-nest":TwBracketNest } }
