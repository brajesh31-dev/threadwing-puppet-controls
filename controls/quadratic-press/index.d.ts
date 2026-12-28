export interface Value {a:number;b:number;c:number}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwQuadraticPress extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly discriminant:number|null;readonly roots:number[]|null;evaluate(x:number):number;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwQuadraticPress,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwQuadraticPress,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-quadratic-press":TwQuadraticPress } }
