export interface Value {mask:number;mode:"preorder"|"inorder"|"postorder"|"level"}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwTraversalStand extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly edges:number[][];readonly reachable:number[];readonly order:string[];
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwTraversalStand,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwTraversalStand,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-traversal-stand":TwTraversalStand } }
