import { visit } from 'unist-util-visit';
import {themeSvg} from './svg-colors.mjs';
import { readEntries, references, base } from './catalog.mjs';
import path from 'node:path';
import fs from 'node:fs';
export default function wiki(){return (tree,file)=>{
 const entries=readEntries();
 const source=String(file.path??'').replaceAll('\\','/');
 const moduleMatch=source.match(/\/(research|sources|sequences)\/([a-z0-9-]+)\/index\.md$/);
 if(moduleMatch){
  for(const kind of ['image','link'])visit(tree,kind,node=>{
   if(!node.url||/^(?:[a-z][a-z0-9+.-]*:|\/|#)/i.test(node.url))return;
   const match=node.url.match(/^([^?#]+)(.*)$/);if(!match)return;
   const relative=decodeURIComponent(match[1]);const dir=path.resolve('src/content',moduleMatch[1],moduleMatch[2]);const target=path.resolve(dir,relative);
   if(!target.startsWith(dir+path.sep)||relative.replaceAll('\\','/').split('/').includes('..'))throw new Error(`Asset escapes content module: ${node.url}`);
   if(!fs.existsSync(target)||!fs.statSync(target).isFile())throw new Error(`Missing module asset: ${moduleMatch[1]}/${relative}`);
   node.url=`${base}/${moduleMatch[1]}/${moduleMatch[2]}/${path.relative(dir,target).split(path.sep).map(encodeURIComponent).join('/')}${match[2]}`;
   if(kind==='image'&&target.toLowerCase().endsWith('.svg')){
    const svg=themeSvg(fs.readFileSync(target,'utf8').replace(/<\?xml[^>]*>/g,''));
    if(/<script\b|\son[a-z]+\s*=|javascript:/i.test(svg))throw new Error(`Unsafe inline SVG: ${target}`);
    const alt=String(node.alt??'').replaceAll('&','&amp;').replaceAll('"','&quot;').replaceAll('<','&lt;').replaceAll('>','&gt;');
    node.type='html';node.value=`<span class="inline-figure" role="img" aria-label="${alt}">${svg}<span class="figure-caption">${alt}</span></span>`;
   }

  });
 }

 visit(tree,'text',(node,index,parent)=>{
  if(!parent||parent.type==='link')return;
  const regex=/\[\[(research|source):([a-z0-9-]+)(?:#([a-z0-9-]+))?\]\]/g;let match,last=0,parts=[];
  while((match=regex.exec(node.value))){
   if(match.index>last)parts.push({type:'text',value:node.value.slice(last,match.index)});
   const target=entries.find(e=>e.kind===(match[1]==='source'?'sources':'research')&&e.id===match[2]);
   if(!target)throw new Error(`Unknown reference ${match[0]}`);
   parts.push({type:'link',url:target.url+(match[3]?`#${match[3]}`:''),children:[{type:'text',value:target.title}]});last=regex.lastIndex;
  }
  if(parts.length){if(last<node.value.length)parts.push({type:'text',value:node.value.slice(last)});parent.children.splice(index,1,...parts);return index+parts.length;}
 });
};}
