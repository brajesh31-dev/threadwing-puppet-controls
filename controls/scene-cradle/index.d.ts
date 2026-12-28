export interface SceneCradleDetail {value:"bird"|"moon"|"mask";previous:"bird"|"moon"|"mask"}
export declare class TwSceneCradle extends HTMLElement {
  value:"bird"|"moon"|"mask"; disabled:boolean;
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:TwSceneCradle,event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:"threadwing-change",listener:(this:TwSceneCradle,event:CustomEvent<SceneCradleDetail>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}
declare global { interface HTMLElementTagNameMap { "tw-scene-cradle":TwSceneCradle } }
