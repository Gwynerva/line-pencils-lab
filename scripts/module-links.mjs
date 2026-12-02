import { visit } from 'unist-util-visit';
import {themeSvg} from './svg-colors.mjs';
import { readEntries, catalogIndex, base } from './catalog.mjs';
import path from 'node:path';
import fs from 'node:fs';
import {referenceTarget,referenceUrl} from './reference-targets.mjs';
import {assertSafeSvg} from './content-safety.mjs';
import {siteOrigin} from '../src/lib/site.mjs';
export default function moduleLinks(){return (tree,file)=>{
 const entries=readEntries(),targets=catalogIndex(entries);
 const source=String(file.path??'').replaceAll('\\','/');
 const moduleMatch=source.match(/\/(research|sources|sequences|contributors)\/([a-z0-9-]+)\/index\.md$/);
 visit(tree,node=>{
  if(!['link','definition'].includes(node.type)||!node.url)return;
  const ref=referenceTarget(node.url);if(!ref)return;
  if(!targets.has(`${ref.kind}:${ref.id}`))throw new Error(`Unknown Lab reference: ${node.url}`);
  node.url=referenceUrl(ref);
 });
 if(moduleMatch){
  for(const kind of ['image','link'])visit(tree,kind,node=>{
   if(!node.url)return;
   // Resolve ordinary internal page links before treating a relative URL as a module file.
   const resolved=new URL(node.url,`${siteOrigin}${base}/${moduleMatch[1]}/${moduleMatch[2]}/`);
   const pageRef=referenceTarget(resolved.href);
   const destination=pageRef&&targets.get(`${pageRef.kind}:${pageRef.id}`);
   if(destination){node.url=destination.url+resolved.search+resolved.hash;return;}
   if(/^(?:[a-z][a-z0-9+.-]*:|\/|#)/i.test(node.url))return;
   const match=node.url.match(/^([^?#]+)(.*)$/);if(!match)return;
   const relative=decodeURIComponent(match[1]);const dir=path.resolve('src/content',moduleMatch[1],moduleMatch[2]);const target=path.resolve(dir,relative);
   if(!target.startsWith(dir+path.sep)||relative.replaceAll('\\','/').split('/').includes('..'))throw new Error(`Asset escapes content module: ${node.url}`);
   if(!fs.existsSync(target)||!fs.statSync(target).isFile())throw new Error(`Missing module asset: ${moduleMatch[1]}/${relative}`);
   node.url=`${base}/${moduleMatch[1]}/${moduleMatch[2]}/${path.relative(dir,target).split(path.sep).map(encodeURIComponent).join('/')}${match[2]}`;
   if(kind==='image'&&target.toLowerCase().endsWith('.svg')){
    const source=fs.readFileSync(target,'utf8');assertSafeSvg(source,target);
    const svg=themeSvg(source.replace(/<\?xml[^>]*>/g,''));
    const alt=String(node.alt??'').replaceAll('&','&amp;').replaceAll('"','&quot;').replaceAll('<','&lt;').replaceAll('>','&gt;');
    node.type='html';node.value=`<span class="inline-figure" role="img" aria-label="${alt}">${svg}<span class="figure-caption">${alt}</span></span>`;
   }

  });
 }

};}
