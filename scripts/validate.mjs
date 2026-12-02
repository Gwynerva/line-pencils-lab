import {assertSequenceValue} from '../src/lib/sequence-values.mjs';
import {canonicalTag} from '../src/lib/tags.mjs';
import {assertMathDelimiters} from './rendered-math.mjs';
import {resolveCredits,authorTypes} from '../src/lib/contributors.mjs';
import {sourceAuthors} from '../src/lib/bibliography.mjs';
import {checkUtf8} from './utf8.mjs';
import {assertSafeSvg,assertHttpUrl} from './content-safety.mjs';
checkUtf8('src');checkUtf8('src/content',{moduleFiles:true});checkUtf8('public');
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {readEntries,references,kinds} from './catalog.mjs';
const entries=readEntries();const seen=new Set();
const targets=new Set(entries.map(e=>`${e.kind}:${e.id}`));
const citedSources=new Set(entries.flatMap(e=>references(e.body).filter(r=>r.kind==='sources').map(r=>r.id)));
const contributors=new Map(entries.filter(e=>e.kind==='contributors').map(e=>[e.id,e]));
for(const e of entries){
 resolveCredits(e,entries,contributors);
 if(e.externalUrl)assertHttpUrl(e.externalUrl,e.id);
 for(const asset of e.assets.filter(a=>a.path.toLowerCase().endsWith('.svg')))assertSafeSvg(fs.readFileSync(path.join('src/content',e.kind,e.id,asset.path),'utf8'),`${e.id}/${asset.path}`);
 assertMathDelimiters(e.body,e.id);
 assert(!/[$\\{}<>]/.test(e.title)&&!/[$\\{}<>]/.test(e.seoTitle),`${e.id}: titles must be human-readable plain text, with only simple mathematical notation`);
 assert.match(e.id,/^[a-z0-9]+(?:-[a-z0-9]+)*$/,`Invalid id ${e.id}`);
 assert(!seen.has(`${e.kind}:${e.id}`),`Duplicate id ${e.id}`);seen.add(`${e.kind}:${e.id}`);
 for(const field of ['title','description','created','updated'])assert(e[field],`${e.id}: missing ${field}`);
 assert(Number.isFinite(new Date(e.created).getTime())&&Number.isFinite(new Date(e.updated).getTime()),`${e.id}: invalid date`);
 for(const field of ['created','updated',...(e.issued?['issued']:[])])assert(/^\d{4}-\d{2}-\d{2}$/.test(e[field])&&new Date(e[field]).toISOString().slice(0,10)===e[field],`${e.id}: dates must be valid ISO calendar dates`);
 assert(new Date(e.updated)>=new Date(e.created),`${e.id}: update precedes creation`);
 assert(fs.existsSync(path.join('src/content',e.kind,e.id,'index.md')),`${e.id}: expected isolated module/id/index.md`);
 for(const asset of e.assets.filter(a=>a.path.endsWith('.json'))){
  JSON.parse(fs.readFileSync(path.join('src/content',e.kind,e.id,asset.path),'utf8'),(key,value)=>{assert(!(typeof value==='number'&&Number.isInteger(value)&&!Number.isSafeInteger(value)),`${e.id}/${asset.path}: large integers must be decimal strings`);return value;});
 }

 assert(e.downloads===undefined,`${e.id}: files are automatic; remove obsolete downloads metadata`);

 if(e.kind==='research'){
 assert(['fundamental','ordinary','auxiliary'].includes(e.level),`${e.id}: invalid importance`);
 assert(['theorem','lemma','conjecture','algorithm','observation','obstruction'].includes(e.type),`${e.id}: invalid type`);
 assert(Array.isArray(e.sequences)&&e.sequences.every(s=>['b','c','d'].includes(s)),`${e.id}: sequences`);
 assert(Array.isArray(e.tags)&&e.tags.length>0,`${e.id}: missing tags`);
 assert(new Set(e.tags).size===e.tags.length&&e.tags.every(tag=>typeof tag==='string'&&canonicalTag(tag)===tag),`${e.id}: duplicate or obsolete tag; use canonical names`);
 assert(references(e.body).length>0,`${e.id}: no evidence or dependencies`);
 const required=e.type==='algorithm'?['Statement','Method','Correctness']:e.type==='conjecture'?['Statement','Evidence']:e.type==='observation'?['Statement','Evidence']:['Statement','Proof'];
 for(const heading of required)assert(new RegExp('^## '+heading+'(?: |$)','m').test(e.body),`${e.id}: missing separate ${heading} section`);
 }
 if(e.kind==='sources'){sourceAuthors(e.authors,e.id);assert(e.locator,`${e.id}: missing locator`);assert(['website','article','book','other'].includes(e.sourceType),`${e.id}: invalid source type`);}
 if(e.kind==='contributors'){
  assert(authorTypes.includes(e.authorType),`${e.id}: invalid author type`);
  assert(entries.some(other=>(other.credits??[]).some(c=>c.id===e.id)),`${e.id}: uncredited author profile`);
  if(e.orcid)assert(e.authorType==='person'&&/^\d{4}-\d{4}-\d{4}-\d{3}[\dX]$/.test(e.orcid),`${e.id}: invalid person identifier`);
 }
 if(e.kind==='sequences'){
 const ns=new Set();for(const v of e.values??[]){assert(Number.isInteger(v.n)&&v.n>=0&&!ns.has(v.n),`${e.id}: invalid/duplicate n`);ns.add(v.n);assertSequenceValue(v,e.id);}
 }
 for(const r of references(e.body))assert(targets.has(`${r.kind}:${r.id}`),`${e.id}: broken reference ${r.kind}:${r.id}`);
 assert(!/\[\[(research|source|author):[^\]]*\]\]/g.test(e.body.replace(/\[\[(research|source|author):([a-z0-9-]+)(?:#([a-z0-9-]+))?\]\]/g,'')),`${e.id}: malformed wiki link`);
}
for(const kind of kinds)assert(!fs.readdirSync(`src/content/${kind}`).some(name=>name.endsWith('.md')),`${kind} must live in isolated folders, not loose Markdown files`);
for(const id of ['b','c','d'])assert(entries.some(e=>e.kind==='sequences'&&e.id===id),`Missing sequence ${id}`);
for(const source of entries.filter(e=>e.kind==='sources'))assert(citedSources.has(source.id),`Uncited source ${source.id}`);
console.log(`Validated ${entries.length} content entries.`);
