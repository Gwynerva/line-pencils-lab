import assert from 'node:assert/strict';
import {readEntries,references,kinds} from './catalog.mjs';
const entries=readEntries();const seen=new Set();
for(const e of entries){
 assert.match(e.id,/^[a-z0-9]+(?:-[a-z0-9]+)*$/,`Invalid id ${e.id}`);
 assert(!seen.has(`${e.kind}:${e.id}`),`Duplicate id ${e.id}`);seen.add(`${e.kind}:${e.id}`);
 for(const field of ['title','description','created','updated'])assert(e[field],`${e.id}: missing ${field}`);
 assert(Number.isFinite(new Date(e.created).getTime())&&Number.isFinite(new Date(e.updated).getTime()),`${e.id}: invalid date`);
 assert(new Date(e.updated)>=new Date(e.created),`${e.id}: update precedes creation`);
 if(e.kind==='research'){
 assert(['fundamental','ordinary','auxiliary'].includes(e.level),`${e.id}: invalid importance`);
 assert(['theorem','lemma','conjecture','algorithm','observation','obstruction'].includes(e.type),`${e.id}: invalid type`);
 assert(Array.isArray(e.sequences)&&e.sequences.every(s=>['b','c','d'].includes(s)),`${e.id}: sequences`);
 assert(Array.isArray(e.tags)&&e.tags.length>0,`${e.id}: missing tags`);
 assert(references(e.body).length>0,`${e.id}: no evidence or dependencies`);
 }
 if(e.kind==='sources')assert(e.locator,`${e.id}: missing locator`);
 if(e.kind==='sequences'){
 const ns=new Set();for(const v of e.values??[]){assert(Number.isInteger(v.n)&&v.n>=0&&!ns.has(v.n),`${e.id}: invalid/duplicate n`);ns.add(v.n);assert((v.exact!==undefined)!==(v.lower!==undefined||v.upper!==undefined),`${e.id}: exact/bound distinction`);for(const field of v.exact!==undefined?['exact']:['lower','upper'])assert(typeof v[field]==='string'&&/^\d+$/.test(v[field]),`${e.id}: ${field} must be a decimal string`);if(v.lower!==undefined)assert(BigInt(v.lower)<=BigInt(v.upper));}
 }
 for(const r of references(e.body))assert(entries.some(t=>t.kind===r.kind&&t.id===r.id),`${e.id}: broken reference ${r.kind}:${r.id}`);
 assert(!/\[\[(research|source):[^\]]*\]\]/g.test(e.body.replace(/\[\[(research|source):([a-z0-9-]+)(?:#([a-z0-9-]+))?\]\]/g,'')),`${e.id}: malformed wiki link`);
}
for(const id of ['b','c','d'])assert(entries.some(e=>e.kind==='sequences'&&e.id===id),`Missing sequence ${id}`);
for(const source of entries.filter(e=>e.kind==='sources'))assert(entries.some(e=>references(e.body).some(r=>r.kind==='sources'&&r.id===source.id)),`Uncited source ${source.id}`);
console.log(`Validated ${entries.length} content entries.`);
