import {createRequire} from 'node:module';

// Published static data, not the implementation source of Astro components.
const nodes=createRequire(import.meta.url)('lucide-static/icon-nodes.json');
const names={research:'flask-conical',sequences:'chart-no-axes-combined',website:'globe',article:'file-text',book:'book-open-text',other:'archive',person:'user-round',ai:'bot',organization:'building'};
export const entityIconKeys=Object.keys(names);
export function entityIconKey({kind,sourceType,authorType}={}){
 if(kind==='contributors')return authorType??'person';
 if(kind==='research'||kind==='sequences')return kind;
 return sourceType??'other';
}
export function iconNodes(key){
 const name=names[key];
 if(!name||!nodes[name])throw new Error(`Unknown entity icon: ${key}`);
 return nodes[name];
}
const escape=value=>String(value).replaceAll('&','&amp;').replaceAll('"','&quot;').replaceAll('<','&lt;').replaceAll('>','&gt;');
export function iconSvg(key,attributes={}){
 const attrs=Object.entries({viewBox:'0 0 24 24',fill:'none',stroke:'currentColor','stroke-width':1.7,'stroke-linecap':'round','stroke-linejoin':'round','aria-hidden':'true',...attributes}).map(([name,value])=>`${name}="${escape(value)}"`).join(' ');
 return `<svg ${attrs}>${iconNodes(key).map(([tag,props])=>`<${tag} ${Object.entries(props).map(([name,value])=>`${name}="${escape(value)}"`).join(' ')}></${tag}>`).join('')}</svg>`;
}
