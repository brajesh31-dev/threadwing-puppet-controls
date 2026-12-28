export type Value=string;
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwSequencePeriod extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly period:number;readonly block:string;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwSequencePeriod,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwSequencePeriod,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-sequence-period":TwSequencePeriod } }
