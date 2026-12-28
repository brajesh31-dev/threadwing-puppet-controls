export interface ChangeDetail {value:string;previous:string;action:string}
export declare class TwRevisionTile extends HTMLElement {
  value:string;readonly canUndo:boolean;readonly canRedo:boolean;disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwRevisionTile,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwRevisionTile,event:CustomEvent<ChangeDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-revision-tile":TwRevisionTile } }
