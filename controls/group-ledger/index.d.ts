export interface RecordValue {group:"oak"|"linen"|"brass";units:number} export type Value=RecordValue[];
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwGroupLedger extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly summary:ReadonlyArray<{group:string;count:number;total:number}>;readonly leader:string;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwGroupLedger,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwGroupLedger,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-group-ledger":TwGroupLedger } }
