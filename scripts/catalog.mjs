import fs from 'node:fs';
import path from 'node:path';
import matter from 'gray-matter';
export const base='/line-pencils-lab';
export const kinds=['sequences','research','sources'];
export function moduleAssets(kind,id,root=process.cwd()) {
 const dir=path.join(root,'src/content',kind,id);const result=[];
 if(!fs.existsSync(dir)||!fs.statSync(dir).isDirectory())return result;
 function walk(current,prefix=''){
  for(const item of fs.readdirSync(current,{withFileTypes:true}).sort((a,b)=>a.name.localeCompare(b.name))){
   if(item.name.startsWith('.')||item.name==='__pycache__'||item.name.endsWith('.pyc'))continue;
   if(item.isSymbolicLink())throw new Error(`Module assets must not be symbolic links: ${id}/${prefix}${item.name}`);
   const file=path.join(current,item.name);const relative=prefix+item.name;
   if(item.isDirectory())walk(file,relative+'/');
   else if(relative!=='index.md')result.push({path:relative,url:`${base}/${kind}/${id}/${relative.split('/').map(encodeURIComponent).join('/')}`,bytes:fs.statSync(file).size,file});
  }
 }
 walk(dir);return result;
}
export function readEntries(root=process.cwd()) {
 const entries=[];
 for(const kind of kinds) {
  const dir=path.join(root,'src/content',kind);
  if(!fs.existsSync(dir))continue;
  const files=fs.readdirSync(dir,{withFileTypes:true}).filter(x=>x.isDirectory()).map(x=>path.join(x.name,'index.md'));
  for(const name of files.sort()) {
   const file=path.join(dir,name);if(!fs.existsSync(file))continue;
   const raw=new TextDecoder('utf-8',{fatal:true}).decode(fs.readFileSync(file));const {data,content}=matter(raw);
   const id=data.id??path.dirname(name);
   if((!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(id)||id!==path.dirname(name)))throw new Error(`Module folder and stable id must agree: ${name}`);
   const assets=moduleAssets(kind,id,root).map(({file,...asset})=>({...asset,name:path.basename(asset.path)}));
   const markdown=`${base}/raw/${kind}/${id}.md`;
   const moduleFiles=[{name:'index.md',path:'index.md',url:markdown,bytes:Buffer.byteLength(raw)},...assets];
   entries.push({...data,seoTitle:data.seoTitle??data.title,id,kind,body:content,raw,assets,files:moduleFiles,url:`${base}/${kind}/${id}/`,markdown:`${base}/raw/${kind}/${id}.md`});
  }
 }
 return entries;
}
export function references(body){return [...body.matchAll(/\[\[(research|source):([a-z0-9-]+)(?:#([a-z0-9-]+))?\]\]/g)].map(m=>({kind:m[1]==='source'?'sources':'research',id:m[2],anchor:m[3]}));}
export function enrich(entries){return entries.map(e=>({...e,links:references(e.body).map(r=>{const target=entries.find(x=>x.kind===r.kind&&x.id===r.id);return {id:r.id,kind:r.kind,url:target?.url+(r.anchor?`#${r.anchor}`:'')};}),backlinks:entries.filter(other=>references(other.body).some(r=>r.kind===e.kind&&r.id===e.id)).map(x=>({id:x.id,kind:x.kind,title:x.title,url:x.url}))}));}
export function latest(entries,sequence){return entries.filter(e=>e.kind==='research'&&e.level==='fundamental'&&e.sequences.includes(sequence)).sort((a,b)=>new Date(b.updated)-new Date(a.updated)||a.id.localeCompare(b.id,'en')).slice(0,30);}
