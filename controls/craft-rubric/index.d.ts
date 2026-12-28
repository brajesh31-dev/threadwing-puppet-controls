export interface ChangeDetail {value:[number,number,number];previous:[number,number,number];action:string}
export declare class TwCraftRubric extends HTMLElement {
  value:[number,number,number];readonly total:number;disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwCraftRubric,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwCraftRubric,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-craft-rubric":TwCraftRubric } }
