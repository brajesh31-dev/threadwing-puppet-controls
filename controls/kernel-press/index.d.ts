export interface Value {cells:number[];kernel:"identity"|"cross"|"horizontal edge"|"sharpen"}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwKernelPress extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly weights:number[];readonly result:number;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwKernelPress,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwKernelPress,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-kernel-press":TwKernelPress } }
