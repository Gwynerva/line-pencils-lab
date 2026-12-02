import { visit } from 'unist-util-visit';
import {themeSvg} from './svg-colors.mjs';
import { readEntries, references, base } from './catalog.mjs';
import path from 'node:path';
import fs from 'node:fs';
import {referenceTarget,referenceUrl} from './reference-targets.mjs';
export default function wiki(){return (tree,file)=>{
 const entries=readEntries();
 const source=String(file.path??'').replaceAll('\\','/');
 const moduleMatch=source.match(/\/(research|sources|sequences|contributors)\/([a-z0-9-]+)\/index\.md$/);
 visit(tree,node=>{
  if(!['link','definition'].includes(node.type)||!node.url)return;
  const ref=referenceTarget(node.url);if(!ref)return;
  if(!entries.some(entry=>entry.kind===ref.kind&&entry.id===ref.id))throw new Error(`Unknown Lab reference: ${node.url}`);
  node.url=referenceUrl(ref);
 });
 if(moduleMatch){
  for(const kind of ['image','link'])visit(tree,kind,node=>{
   if(!node.url)return;
   // Resolve ordinary internal page links before treating a relative URL as a module file.
   const resolved=new URL(node.url,`https://gwynerva.github.io${base}/${moduleMatch[1]}/${moduleMatch[2]}/`);
   const destination=entries.find(e=>resolved.origin==='https://gwynerva.github.io'&&resolved.pathname.replace(/\/$/,'')===e.url.replace(/\/$/,''));
   if(destination){node.url=destination.url+resolved.search+resolved.hash;return;}
   if(/^(?:[a-z][a-z0-9+.-]*:|\/|#)/i.test(node.url))return;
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

};}
