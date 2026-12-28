export type Value=string[];
export interface ChangeDetail {value:Value;previous:Value;action:string}
export declare class TwSceneChoice extends HTMLElement {
 value:Value;disabled:boolean;readonly form:HTMLFormElement|null;readonly validity:ValidityState;readonly validationMessage:string;readonly willValidate:boolean;checkValidity():boolean;reportValidity():boolean;readonly rounds:ReadonlyArray<{counts:Record<string,number>;eliminated:string|null;winner:string|null}>;readonly winner:string;
 addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwSceneChoice,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:"threadwing-change",listener:(this:TwSceneChoice,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
 addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-scene-choice":TwSceneChoice } }
