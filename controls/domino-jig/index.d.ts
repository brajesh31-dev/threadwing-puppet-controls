export interface Placement {cell:number;vertical:boolean} export type Value=Placement[];
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwDominoJig extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly occupied:number[];readonly canPlace:boolean;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwDominoJig,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwDominoJig,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-domino-jig":TwDominoJig } }
