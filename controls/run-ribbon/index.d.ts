export interface Value {source:string}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwRunRibbon extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly runs: ReadonlyArray<readonly [string,number]>;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwRunRibbon,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwRunRibbon,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-run-ribbon":TwRunRibbon } }
