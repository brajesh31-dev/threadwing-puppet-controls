export type Value=number;
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwCordNetwork extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly groups:string[][];readonly links:number[][];
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwCordNetwork,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwCordNetwork,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-cord-network":TwCordNetwork } }
