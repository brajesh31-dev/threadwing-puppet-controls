export type Value=number[];
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwBestSpan extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly best:{start:number;end:number;sum:number};
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwBestSpan,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwBestSpan,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-best-span":TwBestSpan } }
