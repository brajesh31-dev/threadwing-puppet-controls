export interface Value {points:number[][];target:number[];metric:"euclidean"|"manhattan"}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwNearestBeacon extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly distances:number[];readonly nearest:number;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwNearestBeacon,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwNearestBeacon,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-nearest-beacon":TwNearestBeacon } }
