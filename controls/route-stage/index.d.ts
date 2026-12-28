export interface Value {weights:number[];from:"A"|"B"|"C"|"D"|"E";to:"A"|"B"|"C"|"D"|"E"}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwRouteStage extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly edges:number[][];readonly outcome:{cost:number;path:string[]}|null;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwRouteStage,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwRouteStage,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-route-stage":TwRouteStage } }
