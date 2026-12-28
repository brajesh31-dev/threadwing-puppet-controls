export type Value=number;
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwSearchCaliper extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly items:number[];readonly search:{index:number;found:boolean;trace:number[]};
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwSearchCaliper,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwSearchCaliper,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-search-caliper":TwSearchCaliper } }
