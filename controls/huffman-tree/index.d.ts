export interface Value {freq:number[]}
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwHuffmanTree extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly tree:unknown;readonly codes:Record<string,string>;readonly cost:number;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwHuffmanTree,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwHuffmanTree,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-huffman-tree":TwHuffmanTree } }
