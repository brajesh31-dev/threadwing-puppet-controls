export interface Value {amber:number;blue:number;front:"amber"|"blue"}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwLayerLaminate extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly rgb:number[];readonly hex:string;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwLayerLaminate,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwLayerLaminate,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-layer-laminate":TwLayerLaminate } }
