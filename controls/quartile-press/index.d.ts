export type Value=number[];
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwQuartilePress extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly sorted:number[];readonly summary:{min:number;q1:number;median:number;q3:number;max:number};
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwQuartilePress,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwQuartilePress,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-quartile-press":TwQuartilePress } }
