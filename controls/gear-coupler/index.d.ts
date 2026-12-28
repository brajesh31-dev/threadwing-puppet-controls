export interface Value {driver:number;driven:number;angle:number}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwGearCoupler extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly ratio:number;readonly drivenAngle:number;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwGearCoupler,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwGearCoupler,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-gear-coupler":TwGearCoupler } }
