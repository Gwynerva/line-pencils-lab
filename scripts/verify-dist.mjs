import {assertRenderedMath} from './rendered-math.mjs';
import {checkUtf8} from './utf8.mjs';
checkUtf8('dist');
import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
import {readEntries,enrich,base,references} from './catalog.mjs';
const decode=text=>text.replace(/&#(x[0-9a-f]+|[0-9]+);/gi,(_,code)=>String.fromCodePoint(code[0].toLowerCase()==='x'?parseInt(code.slice(1),16):Number(code))).replaceAll('&amp;','&').replaceAll('&quot;','"').replaceAll('&lt;','<').replaceAll('&gt;','>');
const all=enrich(readEntries());const catalog=JSON.parse(fs.readFileSync('dist/api/v1/catalog.json','utf8'));
assert.equal(catalog.entries.length,all.length);
let count=0,mathCount=0;
function walk(dir){for(const item of fs.readdirSync(dir,{withFileTypes:true})){const f=path.join(dir,item.name);if(item.isDirectory())walk(f);else if(f.endsWith('.html')){
const html=fs.readFileSync(f,'utf8');assert(!html.includes('[[research:')&&!html.includes('[[source:'),`${f}: unresolved wiki reference`);
for(const m of html.matchAll(/(?:href|src)="([^"?#]+)(?:\?[^"#]*)?(?:#([^"]*))?"/g)){
const url=m[1];if(!url.startsWith(base+'/'))continue;
let target=path.join('dist',decodeURIComponent(url.slice(base.length+1)));if(fs.existsSync(target)&&fs.statSync(target).isDirectory())target=path.join(target,'index.html');
assert(fs.existsSync(target),`${f}: missing ${url}`);
if(m[2]&&target.endsWith('.html')){const text=fs.readFileSync(target,'utf8');const anchor=decodeURIComponent(m[2]);assert(text.includes(`id="${anchor}"`),`${f}: missing anchor ${url}#${anchor}`);}
count++;
}
}}}
walk('dist');
for(const e of all){const html=fs.readFileSync(`dist/${e.kind}/${e.id}/index.html`,'utf8');assert(decode(html).includes(e.title),`${e.id}: missing title`);mathCount+=assertRenderedMath(e.body,html,e.id);for(const asset of e.assets)assert(html.includes(`href="${asset.url}"`),`${e.id}: supporting file missing from Files sidebar ${asset.path}`);assert.equal(fs.readFileSync(`dist/raw/${e.kind}/${e.id}.md`,'utf8'),e.raw);const data=JSON.parse(fs.readFileSync(`dist/api/v1/${e.kind}/${e.id}.json`,'utf8'));assert.equal(data.body,e.body);assert.deepEqual(data.backlinks,e.backlinks);assert.deepEqual(data.files,e.files);for(const asset of e.assets){const local=path.join('dist',decodeURIComponent(asset.url.slice(base.length+1)));assert.equal(fs.statSync(local).size,asset.bytes,`${e.id}: asset size mismatch ${asset.path}`);}}
assert(fs.existsSync('dist/pagefind/pagefind.js'));
console.log(`Verified ${all.length} HTML/Markdown/JSON records, ${mathCount} rendered formulas and ${count} local links.`);
