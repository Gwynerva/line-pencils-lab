import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
import {EventEmitter} from 'node:events';
import {beginCatalogScope,readCatalogSnapshot,watchCatalogContent,catalogCacheIntegration} from './catalog-cache.mjs';
import {readEntries,readCatalog,enrich} from './catalog.mjs';
function fixture(){
 const root=fs.mkdtempSync(path.join(os.tmpdir(),'lab-cache-'));
 const write=(kind,id,raw)=>{const dir=path.join(root,'src/content',kind,id);fs.mkdirSync(dir,{recursive:true});fs.writeFileSync(path.join(dir,'index.md'),raw);return path.join(dir,'index.md');};
 const author=()=>`---\nid: person\ntitle: Alice\nauthorType: person\n---\n`;
 const authorFile=write('contributors','person',author());
 const paperFile=write('sources','paper',`---\nid: paper\ntitle: Paper\ncredits: [{id: person, role: author, scope: work}]\n---\nProof.\n`);
 const asset=path.join(root,'src/content/sources/paper/evidence.bin');fs.writeFileSync(asset,Buffer.from([1,2,3]));
 return {root,authorFile,paperFile,asset,remove(){assert(path.resolve(root).startsWith(path.resolve(os.tmpdir())+path.sep)&&path.basename(root).startsWith('lab-cache-'));fs.rmSync(root,{recursive:true,force:true});}};
}
class Watcher extends EventEmitter{paths=new Set();add(file){this.paths.add(file);}}

test('derived catalogs share the lifecycle, freeze backlinks and refresh credits and files together',async()=>{
 const f=fixture(),scope=beginCatalogScope(f.root,'dev');
 try{
  const first=readCatalog(f.root);
  assert.strictEqual(first,readCatalog(f.root));
  assert(Object.isFrozen(first[0].backlinks));
  const copy=await import('./catalog-cache.mjs?derived-copy');
  assert.strictEqual(copy.readCatalogSnapshot(f.root,()=>{throw Error('must not recompute');},'enriched'),first);
  fs.writeFileSync(f.authorFile,fs.readFileSync(f.authorFile,'utf8').replace('Alice','Bob'));
  fs.writeFileSync(f.asset,Buffer.from([9,8,7]));scope.invalidate();
  const second=readCatalog(f.root);assert.notStrictEqual(first,second);
  assert.equal(second.find(e=>e.id==='paper').credits[0].name,'Bob');
  assert.notEqual(second.find(e=>e.id==='paper').assets[0].sha256,first.find(e=>e.id==='paper').assets[0].sha256);
  scope.dispose();assert.notStrictEqual(readCatalog(f.root),readCatalog(f.root));
 }finally{scope.dispose();f.remove();}
});
test('one build reuses an immutable snapshot across module copies, and CLI reads stay fresh after disposal',async()=>{
 const f=fixture();let scope;try{
  const before=readEntries(f.root);fs.writeFileSync(f.authorFile,fs.readFileSync(f.authorFile,'utf8').replace('Alice','Bob'));
  assert.equal(readEntries(f.root).find(e=>e.id==='person').title,'Bob'); // no opt-in scope
  scope=beginCatalogScope(f.root,'build');const first=readEntries(f.root);
  assert.strictEqual(first,readEntries(path.join(f.root,'.')));
  const copy=await import('./catalog-cache.mjs?ssr-copy');
  assert.strictEqual(copy.readCatalogSnapshot(f.root,()=>{throw Error('must not reload');}),first);
  assert(Object.isFrozen(first)&&Object.isFrozen(first[0])&&Object.isFrozen(first.find(e=>e.id==='paper').credits[0]));
  assert.throws(()=>first.push({}),TypeError);assert.throws(()=>{first.find(e=>e.id==='paper').credits[0].role='editor';},TypeError);
  fs.writeFileSync(f.authorFile,fs.readFileSync(f.authorFile,'utf8').replace('Bob','Carol'));
  assert.equal(readEntries(f.root).find(e=>e.id==='person').title,'Bob'); // immutable build inputs
  scope.dispose();scope=undefined;
  assert.equal(readEntries(f.root).find(e=>e.id==='person').title,'Carol');
  assert.notStrictEqual(before,readEntries(f.root));
 }finally{scope?.dispose();f.remove();}
});
test('dev watcher invalidates edits, credit identities, binary assets, additions and removals before consumers run',()=>{
 const f=fixture(),scope=beginCatalogScope(f.root,'dev'),watcher=new Watcher();let detach;
 try{
  let observed;watcher.on('change',()=>{observed=enrich(readEntries(f.root));});
  detach=watchCatalogContent(watcher,f.root,scope);const initial=readEntries(f.root);const oldSha=initial.find(e=>e.id==='paper').assets[0].sha256;
  fs.writeFileSync(f.authorFile,fs.readFileSync(f.authorFile,'utf8').replace('Alice','Alice Updated'));
  fs.writeFileSync(f.paperFile,fs.readFileSync(f.paperFile,'utf8').replace('role: author','role: contributor'));
  watcher.emit('change',f.paperFile);
  assert.deepEqual(observed.find(e=>e.id==='paper').credits.map(c=>[c.name,c.role,c.scope]),[['Alice Updated','contributor','work']]);
  fs.writeFileSync(f.asset,Buffer.from([3,2,1]));watcher.emit('change',f.asset);
  assert.notEqual(readEntries(f.root).find(e=>e.id==='paper').assets[0].sha256,oldSha);
  const added=path.join(path.dirname(f.asset),'new.txt');fs.writeFileSync(added,'New');watcher.emit('add',added);
  assert(readEntries(f.root).find(e=>e.id==='paper').files.some(file=>file.path==='new.txt'));
  fs.unlinkSync(added);watcher.emit('unlink',added);
  assert(!readEntries(f.root).find(e=>e.id==='paper').files.some(file=>file.path==='new.txt'));
  const stable=readEntries(f.root);watcher.emit('change',path.join(f.root,'README.md'));assert.strictEqual(readEntries(f.root),stable);
 }finally{detach?.();scope.dispose();f.remove();}
});
test('roots remain isolated and an old lifecycle cannot dispose or invalidate a newer scope',()=>{
 const a=fixture(),b=fixture();const old=beginCatalogScope(a.root,'build');let active=beginCatalogScope(a.root,'build');const other=beginCatalogScope(b.root,'dev');
 try{
  let loadsA=0,loadsB=0;const getA=()=>readCatalogSnapshot(a.root,()=>({value:++loadsA}));const getB=()=>readCatalogSnapshot(b.root,()=>({value:++loadsB}));
  const firstA=getA(),firstB=getB();old.invalidate();old.dispose();assert.strictEqual(getA(),firstA);assert.strictEqual(getB(),firstB);
  active.invalidate();assert.notStrictEqual(getA(),firstA);assert.strictEqual(getB(),firstB);assert.equal(loadsA,2);assert.equal(loadsB,1);
  active.dispose();active=beginCatalogScope(a.root,'build');getA();assert.equal(loadsA,3);
 }finally{active.dispose();other.dispose();old.dispose();a.remove();b.remove();}
});
test('Astro setup owns cache boundaries and reused dev watchers keep constant listener counts',()=>{
 const f=fixture(),integration=catalogCacheIntegration(),watcher=new Watcher();const config={root:pathToFileURL(f.root+path.sep)};
 try{
  integration.hooks['astro:config:setup']({config,command:'build'});const built=readEntries(f.root);assert.strictEqual(readEntries(f.root),built);
  integration.hooks['astro:build:done']();assert.notStrictEqual(readEntries(f.root),built);
  integration.hooks['astro:config:setup']({config,command:'sync'});assert.notStrictEqual(readEntries(f.root),readEntries(f.root));
  for(let i=0;i<30;i++){
   integration.hooks['astro:config:setup']({config,command:'dev'});integration.hooks['astro:server:setup']({server:{watcher}});
   for(const event of ['add','change','unlink','addDir','unlinkDir'])assert.equal(watcher.listenerCount(event),1);
  }
  assert.equal(watcher.paths.size,1);
  integration.hooks['astro:server:done']();for(const event of ['add','change','unlink','addDir','unlinkDir'])assert.equal(watcher.listenerCount(event),0);
  assert.notStrictEqual(readEntries(f.root),readEntries(f.root));
 }finally{integration.hooks['astro:server:done']();f.remove();}
});
test('failed loads are not cached',()=>{
 const f=fixture(),scope=beginCatalogScope(f.root,'build');try{
  assert.throws(()=>readCatalogSnapshot(f.root,()=>{throw Error('Invalid metadata');}),/Invalid metadata/);
  assert.deepEqual(readCatalogSnapshot(f.root,()=>({fixed:true})),{fixed:true});
 }finally{scope.dispose();f.remove();}
});

test('auxiliary file events clear Astro route props after snapshot invalidation and reload clients',()=>{
 const f=fixture(),integration=catalogCacheIntegration(),watcher=new Watcher(),messages=[];
 const server={watcher,environments:Object.fromEntries(['ssr','prerender','client'].map(name=>[name,{hot:{send(...args){messages.push({name,args,sha:readEntries(f.root).find(e=>e.id==='paper').assets.find(a=>a.path==='evidence.bin').sha256});}}}]))};
 try{
  integration.hooks['astro:config:setup']({config:{root:pathToFileURL(f.root+path.sep)},command:'dev'});integration.hooks['astro:server:setup']({server});
  const old=readEntries(f.root).find(e=>e.id==='paper').assets[0].sha256;fs.writeFileSync(f.asset,Buffer.from([9,8,7]));watcher.emit('change',f.asset);
  assert.deepEqual(messages.map(m=>[m.name,m.args]),[['ssr',['astro:content-changed',{}]],['prerender',['astro:content-changed',{}]],['client',[{type:'full-reload',path:'*'}]]]);
  assert(messages.every(m=>m.sha!==old));messages.length=0;watcher.emit('change',f.paperFile);assert.equal(messages.length,0); // primary entries use Astro's existing loader channel
  watcher.emit('change',path.join(f.root,'README.md'));assert.equal(messages.length,0);
  integration.hooks['astro:server:done']();watcher.emit('change',f.asset);assert.equal(messages.length,0);
 }finally{integration.hooks['astro:server:done']();f.remove();}
});
