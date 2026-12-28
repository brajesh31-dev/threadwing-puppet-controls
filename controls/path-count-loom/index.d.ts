export type Value=number;
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwPathCountLoom extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly counts:number[];readonly total:number;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwPathCountLoom,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwPathCountLoom,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-path-count-loom":TwPathCountLoom } }
