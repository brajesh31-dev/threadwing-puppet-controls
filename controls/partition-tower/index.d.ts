export interface Value {n:number;cap:number}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwPartitionTower extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly count:number;readonly examples:number[][];
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwPartitionTower,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwPartitionTower,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-partition-tower":TwPartitionTower } }
