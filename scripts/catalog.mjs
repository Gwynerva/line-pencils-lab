import fs from 'node:fs';
import path from 'node:path';
import matter from 'gray-matter';
export const base='/line-pencils-lab';
export const kinds=['sequences','research','sources'];
export function readEntries(root=process.cwd()) {
 const entries=[];
 for(const kind of kinds) {
  const dir=path.join(root,'src/content',kind);
  if(!fs.existsSync(dir))continue;
  for(const name of fs.readdirSync(dir).filter(x=>x.endsWith('.md')).sort()) {
   const raw=fs.readFileSync(path.join(dir,name),'utf8');const {data,content}=matter(raw);
   const id=data.id??name.slice(0,-3);
   entries.push({...data,id,kind,body:content,raw,url:`${base}/${kind}/${id}/`,markdown:`${base}/raw/${kind}/${id}.md`});
  }
 }
 return entries;
}
export function references(body){return [...body.matchAll(/\[\[(research|source):([a-z0-9-]+)(?:#([a-z0-9-]+))?\]\]/g)].map(m=>({kind:m[1]==='source'?'sources':'research',id:m[2],anchor:m[3]}));}
export function enrich(entries){return entries.map(e=>({...e,links:references(e.body).map(r=>{const target=entries.find(x=>x.kind===r.kind&&x.id===r.id);return {id:r.id,kind:r.kind,url:target?.url+(r.anchor?`#${r.anchor}`:'')};}),backlinks:entries.filter(other=>references(other.body).some(r=>r.kind===e.kind&&r.id===e.id)).map(x=>({id:x.id,kind:x.kind,title:x.title,url:x.url}))}));}
export function latest(entries,sequence){return entries.filter(e=>e.kind==='research'&&e.level==='fundamental'&&e.sequences.includes(sequence)).sort((a,b)=>new Date(b.updated)-new Date(a.updated)||a.id.localeCompare(b.id,'en')).slice(0,30);}
