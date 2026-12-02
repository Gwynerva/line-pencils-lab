import {formatSequenceValue} from '../src/lib/sequence-values.mjs';
import {tagAliases} from '../src/lib/tags.mjs';
import {assertRenderedMath} from './rendered-math.mjs';
import {checkUtf8} from './utf8.mjs';
checkUtf8('dist');
import fs from 'node:fs';
import {createHash} from 'node:crypto';
import path from 'node:path';
import assert from 'node:assert/strict';
import {readCatalog,base} from './catalog.mjs';
import {siteOrigin,collections} from '../src/lib/site.mjs';
const decode=text=>text.replace(/&#(x[0-9a-f]+|[0-9]+);/gi,(_,code)=>String.fromCodePoint(code[0].toLowerCase()==='x'?parseInt(code.slice(1),16):Number(code))).replaceAll('&amp;','&').replaceAll('&quot;','"').replaceAll('&lt;','<').replaceAll('&gt;','>');
const all=readCatalog();const catalog=JSON.parse(fs.readFileSync('dist/api/v1/catalog.json','utf8'));
assert.equal(catalog.entries.length,all.length);
assert.deepEqual(catalog.tagAliases,tagAliases);
const byTarget=new Map(catalog.entries.map(e=>[e.kind+':'+e.id,e]));
const htmlCache=new Map();
function readHtml(file){const key=path.resolve(file);if(!htmlCache.has(key))htmlCache.set(key,fs.readFileSync(file,'utf8'));return htmlCache.get(key);}
const sitemap=fs.readFileSync('dist/sitemap.xml','utf8');
for(const url of [base+'/',...collections.map(kind=>base+'/'+kind+'/'),base+'/search/',base+'/access/',...all.map(e=>e.url)])assert(sitemap.includes('<loc>'+siteOrigin+url+'</loc>'),'Missing sitemap URL: '+url);
let count=0,mathCount=0;
function walk(dir){for(const item of fs.readdirSync(dir,{withFileTypes:true})){const f=path.join(dir,item.name);if(item.isDirectory())walk(f);else if(f.endsWith('.html')){
const html=readHtml(f);assert(!html.includes('[[research:')&&!html.includes('[[source:')&&!html.includes('[[author:'),`${f}: unresolved wiki reference`);
assert(!/href="(?:research|source|contributor|sequence|author):/.test(html),`${f}: unresolved typed reference`);
for(const m of html.matchAll(/(?:href|src)="([^"?#]+)(?:\?[^"#]*)?(?:#([^"]*))?"/g)){
const url=m[1];if(!url.startsWith(base+'/'))continue;
let target=path.join('dist',decodeURIComponent(url.slice(base.length+1)));if(fs.existsSync(target)&&fs.statSync(target).isDirectory())target=path.join(target,'index.html');
assert(path.resolve(target).startsWith(path.resolve('dist')+path.sep),`${f}: link escapes published site ${url}`);
assert(fs.existsSync(target),`${f}: missing ${url}`);
if(m[2]&&target.endsWith('.html')){const text=readHtml(target);const anchor=decodeURIComponent(m[2]);assert(text.includes(`id="${anchor}"`),`${f}: missing anchor ${url}#${anchor}`);}
count++;
}
}}}
walk('dist');
for(const e of all){const html=readHtml(`dist/${e.kind}/${e.id}/index.html`);assert(decode(html).includes(e.title),`${e.id}: missing title`);mathCount+=assertRenderedMath(e.body,html,e.id);for(const asset of e.assets)assert(html.includes(`href="${asset.url}"`),`${e.id}: supporting file missing from Files sidebar ${asset.path}`);assert.equal(fs.readFileSync(`dist/raw/${e.kind}/${e.id}.md`,'utf8'),e.raw);const data=JSON.parse(fs.readFileSync(`dist/api/v1/${e.kind}/${e.id}.json`,'utf8'));const {raw,...expected}=e;assert.deepEqual(data,{schemaVersion:1,...expected},`${e.id}: JSON record differs from content`);assert.deepEqual(byTarget.get(e.kind+':'+e.id),expected,`${e.id}: catalog differs from record`);assert.equal(data.body,e.body);if(e.kind==='sequences'){assert.deepEqual(data.values,e.values);assert.deepEqual(byTarget.get(e.kind+':'+e.id).values,e.values);for(const value of e.values)assert(decode(html).includes(formatSequenceValue(e.id,value)),`${e.id}: missing rendered sequence value/bound ${value.n}`);}assert.deepEqual(data.backlinks,e.backlinks);assert.deepEqual(data.credits,e.credits);assert.deepEqual(data.authors,e.authors);if(e.kind==='sources'&&e.authors.length){const bibliography=html.match(/<p\b[^>]*class="source-authors"[^>]*>([\s\S]*?)<\/p>/);assert(bibliography,`${e.id}: missing bibliographic author line`);for(const name of e.authors)assert(decode(bibliography[1]).includes(name),`${e.id}: missing source author ${name}`);}for(const credit of e.credits)assert(html.includes(`href="${credit.url}"`)&&decode(html).includes(credit.name),`${e.id}: missing visible attribution ${credit.id}`);assert.deepEqual(data.files,e.files);assert.deepEqual(byTarget.get(e.kind+':'+e.id).files,data.files);for(const asset of e.files){const local=path.join('dist',decodeURIComponent(asset.url.slice(base.length+1)));const bytes=fs.readFileSync(local);assert.equal(bytes.length,asset.bytes,`${e.id}: file size mismatch ${asset.path}`);assert.equal(createHash('sha256').update(bytes).digest('hex'),asset.sha256,`${e.id}: file checksum mismatch ${asset.path}`);}}
assert(fs.existsSync('dist/pagefind/pagefind.js'));
console.log(`Verified ${all.length} HTML/Markdown/JSON records, ${mathCount} rendered formulas and ${count} local links.`);
