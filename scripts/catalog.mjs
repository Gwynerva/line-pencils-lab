import {readCatalogSnapshot} from './catalog-cache.mjs';
import {resolveAvatar} from './media.mjs';
import fs from 'node:fs';
import {createHash} from 'node:crypto';
import path from 'node:path';
import matter from 'gray-matter';
import {resolveCredits} from '../src/lib/contributors.mjs';
import {sourceAuthors} from '../src/lib/bibliography.mjs';
import {collectReferences} from './reference-targets.mjs';
export const base='/line-pencils-lab';
export const kinds=['sequences','research','sources','contributors'];
export function moduleAssets(kind,id,root=process.cwd()) {
 const dir=path.join(root,'src/content',kind,id);const result=[];
 if(!fs.existsSync(dir)||!fs.statSync(dir).isDirectory())return result;
 function walk(current,prefix=''){
  for(const item of fs.readdirSync(current,{withFileTypes:true}).sort((a,b)=>a.name.localeCompare(b.name))){
   if(item.name.startsWith('.')||item.name==='__pycache__'||item.name.endsWith('.pyc'))continue;
   if(item.isSymbolicLink())throw new Error(`Module assets must not be symbolic links: ${id}/${prefix}${item.name}`);
   const file=path.join(current,item.name);const relative=prefix+item.name;
   if(item.isDirectory())walk(file,relative+'/');
   else if(relative!=='index.md')result.push({path:relative,url:`${base}/${kind}/${id}/${relative.split('/').map(encodeURIComponent).join('/')}`,bytes:fs.statSync(file).size,sha256:createHash('sha256').update(fs.readFileSync(file)).digest('hex'),file});
  }
 }
 walk(dir);return result;
}
export function readEntries(root=process.cwd()) {return readCatalogSnapshot(root,()=>loadEntries(root));}
export function readCatalog(root=process.cwd()) {return readCatalogSnapshot(root,()=>enrich(readEntries(root)),'enriched');}

// Reuse lookups only for immutable lifecycle snapshots; ordinary callers may edit arrays.
const indexes=new WeakMap();
export function catalogIndex(entries){
 if(Object.isFrozen(entries)&&indexes.has(entries))return indexes.get(entries);
 const index=new Map(entries.map(entry=>[`${entry.kind}:${entry.id}`,entry]));
 if(Object.isFrozen(entries))indexes.set(entries,index);
 return index;
}
function loadEntries(root) {
 const entries=[];
 for(const kind of kinds) {
  const dir=path.join(root,'src/content',kind);
  if(!fs.existsSync(dir))continue;
  const files=fs.readdirSync(dir,{withFileTypes:true}).filter(x=>x.isDirectory()).map(x=>path.join(x.name,'index.md'));
  for(const name of files.sort()) {
   const file=path.join(dir,name);if(!fs.existsSync(file))continue;
   const raw=new TextDecoder('utf-8',{fatal:true}).decode(fs.readFileSync(file));const {data,content}=matter(raw);
   const id=data.id??path.dirname(name);
   if(kind==='sources')data.authors=sourceAuthors(data.authors,id);
   if((!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(id)||id!==path.dirname(name)))throw new Error(`Module folder and stable id must agree: ${name}`);
   const assets=moduleAssets(kind,id,root).map(({file,...asset})=>({...asset,name:path.basename(asset.path)}));
   const avatar=resolveAvatar(data.avatar,kind,id,assets,root);
   const markdown=`${base}/raw/${kind}/${id}.md`;
   const moduleFiles=[{name:'index.md',path:'index.md',url:markdown,bytes:Buffer.byteLength(raw),sha256:createHash('sha256').update(raw,'utf8').digest('hex')},...assets];
   entries.push({...data,...(avatar?{avatar}:{}),githubSource:`https://github.com/Gwynerva/line-pencils-lab/blob/main/src/content/${kind}/${id}/index.md`,seoTitle:data.seoTitle??data.title,id,kind,body:content,raw,assets,files:moduleFiles,...(data.url?{externalUrl:data.url}:{}),url:`${base}/${kind}/${id}/`,markdown:`${base}/raw/${kind}/${id}.md`});
  }
 }
 return entries;
}
export const references=collectReferences;
export function enrich(entries){
 const keyOf=(kind,id)=>`${kind}:${id}`;
 const byTarget=new Map(),authorsById=new Map();
 for(const entry of entries){
  const key=keyOf(entry.kind,entry.id);
  if(!byTarget.has(key))byTarget.set(key,entry); // match legacy Array.find first-wins behavior
  if(entry.kind==='contributors'&&!authorsById.has(entry.id))authorsById.set(entry.id,entry);
 }
 const refsByEntry=[],resolvedByEntry=[],creditRolesByEntry=[],incoming=new Map();
 const addIncoming=(key,index)=>{let sources=incoming.get(key);if(!sources){sources=new Set();incoming.set(key,sources);}sources.add(index);};
 for(const [index,entry] of entries.entries()){
  resolvedByEntry[index]=resolveCredits(entry,entries,authorsById);
  const refs=references(entry.body);refsByEntry[index]=refs;
  for(const ref of refs)addIncoming(keyOf(ref.kind,ref.id),index);
  const roleGroups=new Map();creditRolesByEntry[index]=roleGroups;
  for(const credit of entry.credits??[]){
   addIncoming(keyOf('contributors',credit.id),index);
   let roles=roleGroups.get(credit.id);if(!roles){roles=[];roleGroups.set(credit.id,roles);}
   roles.push({role:credit.role??'author',scope:credit.scope??'work'});
  }
 }
 return entries.map((entry,index)=>{
  const credits=resolvedByEntry[index];
  const links=refsByEntry[index].map(ref=>{
   const target=byTarget.get(keyOf(ref.kind,ref.id));
   return {id:ref.id,kind:ref.kind,url:target?.url+(ref.anchor?`#${ref.anchor}`:'')};
  });
  links.push(...credits.map(credit=>({id:credit.id,kind:'contributors',relation:'credit',role:credit.role,scope:credit.scope,url:credit.url})));
  const backlinks=Array.from(incoming.get(keyOf(entry.kind,entry.id))??[],sourceIndex=>{
   const source=entries[sourceIndex];
   return {id:source.id,kind:source.kind,title:source.title,url:source.url,...(entry.kind==='contributors'?{credits:creditRolesByEntry[sourceIndex].get(entry.id)??[]}:{})};
  });
  return {...entry,credits,authors:entry.kind==='sources'?sourceAuthors(entry.authors,entry.id):credits.length?credits.filter(credit=>credit.role==='author'&&credit.scope==='work').map(credit=>credit.name):(entry.authors??[]),links,backlinks};
 });
}

export function latest(entries,sequence){return entries.filter(e=>e.kind==='research'&&e.level==='fundamental'&&e.sequences.includes(sequence)).sort((a,b)=>new Date(b.updated)-new Date(a.updated)||a.id.localeCompare(b.id,'en')).slice(0,30);}
