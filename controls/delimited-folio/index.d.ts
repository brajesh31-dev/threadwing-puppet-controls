export interface Value {source:string;delimiter:","|";"|"|"}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwDelimitedFolio extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly parsed:{fields:string[]|null;boundaries:number[];error:string|null;index:number|null};
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwDelimitedFolio,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwDelimitedFolio,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-delimited-folio":TwDelimitedFolio } }
