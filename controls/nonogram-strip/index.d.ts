export interface Value {mask:number;clue:"2,1"|"3"|"1,1,1"|"4,2"}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwNonogramStrip extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly scans:ReadonlyArray<{start:number;length:number}>;readonly runs:number[];readonly valid:boolean;readonly mismatchIndex:number|null;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwNonogramStrip,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwNonogramStrip,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-nonogram-strip":TwNonogramStrip } }
