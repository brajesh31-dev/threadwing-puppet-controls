export type Value=number[];
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwFlowLoom extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly edges:number[][];readonly result:{value:number;flows:number[];cut:string[]};
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwFlowLoom,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwFlowLoom,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-flow-loom":TwFlowLoom } }
