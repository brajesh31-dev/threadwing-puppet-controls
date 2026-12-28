export type Value=string[];
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwKeyRack extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly actions:string[];readonly conflicts:number[];readonly preview:{key:string;matches:number[]}|null;previewKey(key:string):void;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwKeyRack,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwKeyRack,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-key-rack":TwKeyRack } }
