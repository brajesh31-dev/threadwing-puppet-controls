export interface Value {a:number;b:number;c:number}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwTriangleBrace extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly valid:boolean;readonly perimeter:number;readonly area:number|null;readonly vertices:number[][]|null;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwTriangleBrace,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwTriangleBrace,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-triangle-brace":TwTriangleBrace } }
