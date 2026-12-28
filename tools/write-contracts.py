from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
specs={
 'puppet-salute':('TwPuppetSalute','PuppetSaluteDetail','{value:"on"|"off";checked:boolean;previous:"on"|"off"}','checked:boolean; value:"on"|"off"; disabled:boolean'),
 'thread-tension':('TwThreadTension','ThreadTensionDetail','{value:number;previous:number}','value:number; disabled:boolean'),
 'scene-cradle':('TwSceneCradle','SceneCradleDetail','{value:"bird"|"moon"|"mask";previous:"bird"|"moon"|"mask"}','value:"bird"|"moon"|"mask"; disabled:boolean'),
 'cue-clamp':('TwCueClamp','CueClampDetail','{value:"set"|"released";checked:boolean;previous:"set"|"released"}','checked:boolean;value:"set"|"released";disabled:boolean'),
 'prop-rail':('TwPropRail','PropRailDetail','{value:string[];previous:string[]}','get value():string[];set value(value:string[]);disabled:boolean'),
 'curtain-wind-timer':('TwCurtainWindTimer','CurtainWindTimerDetail','{action:"duration"|"start"|"pause"|"reset"|"finish";elapsed:number;running:boolean;duration:number;value:number}','duration:number;readonly elapsed:number;readonly running:boolean;readonly value:number;disabled:boolean;start():void;pause():void;reset():void')
}
for slug,(cls,detail,shape,props) in specs.items():
 f=root/'controls'/slug
 events='"threadwing-change"'+('|"threadwing-input"' if slug=='thread-tension' else '')
 (f/'index.d.ts').write_text(f'''export interface {detail} {shape}
export declare class {cls} extends HTMLElement {{
  {props};
  addEventListener<K extends keyof HTMLElementEventMap>(type:K,listener:(this:{cls},event:HTMLElementEventMap[K])=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:{events},listener:(this:{cls},event:CustomEvent<{detail}>)=>unknown,options?:boolean|AddEventListenerOptions):void;
  addEventListener(type:string,listener:EventListenerOrEventListenerObject|null,options?:boolean|AddEventListenerOptions):void;
}}
declare global {{ interface HTMLElementTagNameMap {{ "tw-{slug}":{cls} }} }}
''')
 p=json.loads((f/'package.json').read_text());p['types']='./index.d.ts';p['files']=['index.js','index.d.ts','README.md','NOTICE.md'];p['exports']={'.':{'types':'./index.d.ts','import':'./index.js'}};p['private']=True
 (f/'package.json').write_text(json.dumps(p,indent=2)+'\n')
 (f/'NOTICE.md').write_text('Original Threadwing candidate module, generated original embedded raster layers with provenance at repository art/provenance.json. This is private development material; registry and redistribution remain held pending review of code and embedded artwork rights. No external sources, franchise artwork, trademarks or audio are included.\n')
