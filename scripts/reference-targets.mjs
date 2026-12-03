import {unified} from 'unified';
import remarkParse from 'remark-parse';
import remarkMath from 'remark-math';
import {visit,SKIP} from 'unist-util-visit';
import {base,siteOrigin} from '../src/lib/site.mjs';

export const namespaces={research:'research',source:'sources',contributor:'contributors',sequence:'sequences'};
export function referenceTarget(url){
 const text=String(url);
 const typed=text.match(/^(research|source|contributor|sequence):([a-z0-9]+(?:-[a-z0-9]+)*)(?:#([a-z0-9]+(?:-[a-z0-9]+)*))?$/);
 if(typed)return {kind:namespaces[typed[1]],id:typed[2],anchor:typed[3]};
 if(/^(research|source|contributor|sequence):/.test(text))throw new Error(`Malformed Lab reference: ${text}`);
 let resolved;try{resolved=new URL(text,siteOrigin);}catch{return null;}
 if(resolved.origin!==siteOrigin||!resolved.pathname.startsWith(base+'/'))return null;
 const local=resolved.pathname.slice(base.length).match(/^\/(research|sources|contributors|sequences)\/([a-z0-9-]+)\/?$/);
 return local?{kind:local[1],id:local[2],anchor:resolved.hash?decodeURIComponent(resolved.hash.slice(1)):undefined}:null;
}
export function referenceUrl(ref){return `${base}/${ref.kind}/${ref.id}/${ref.anchor?`#${ref.anchor}`:''}`;}
const parser=unified().use(remarkParse).use(remarkMath);
const cache=new Map();
export function collectReferences(body){
 if(cache.has(body))return cache.get(body);
 const result=[],tree=parser.parse(body),definitions=new Map();
 visit(tree,'definition',node=>definitions.set(node.identifier,node.url));
 visit(tree,node=>{
  if(['code','inlineCode','math','inlineMath'].includes(node.type))return SKIP;
  if(node.type==='link'||node.type==='linkReference'){
   const url=node.url??definitions.get(node.identifier);const ref=url&&referenceTarget(url);if(ref)result.push(ref);return SKIP;
  }
 });
 // Bound retained Markdown during long-running dev sessions. Cached references
 // are immutable so one consumer cannot corrupt another page's dependencies.
 if(cache.size>=1024)cache.delete(cache.keys().next().value);
 const frozen=Object.freeze(result.map(ref=>Object.freeze(ref)));
 cache.set(body,frozen);return frozen;
}
