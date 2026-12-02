import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

// Config and bundled SSR can load separate module copies in one Astro process.
// Share only explicitly opened lifecycle scopes, never a disk or environment cache.
const registryKey=Symbol.for('line-pencils-lab.catalog-snapshots.v1');
const registry=globalThis[registryKey]??= {roots:new Map(),watchers:new WeakMap()};
const normalize=value=>process.platform==='win32'?value.toLowerCase():value;
export const catalogRootKey=root=>normalize(fs.realpathSync.native(path.resolve(root)));
function freezeTree(value,seen=new WeakSet()){
 if(value&&typeof value==='object'&&!Object.isFrozen(value)&&!seen.has(value)){
  seen.add(value);for(const child of Object.values(value))freezeTree(child,seen);
  Object.freeze(value);
 }
 return value;
}
export function beginCatalogScope(root,mode){
 if(!['build','dev'].includes(mode))throw new Error('Catalog scope must be build or dev');
 const key=catalogRootKey(root),state={mode,loaded:false,value:undefined};
 const previous=registry.roots.get(key);if(previous){previous.loaded=false;previous.value=undefined;}
 registry.roots.set(key,state);
 return {
  invalidate(){if(registry.roots.get(key)===state){state.loaded=false;state.value=undefined;}},
  dispose(){if(registry.roots.get(key)===state)registry.roots.delete(key);state.loaded=false;state.value=undefined;}
 };
}
export function readCatalogSnapshot(root,load){
 const state=registry.roots.get(catalogRootKey(root));
 if(!state)return load(); // CLI validation and ordinary library calls stay fresh.
 if(!state.loaded){const value=freezeTree(load());state.value=value;state.loaded=true;}
 return state.value;
}
const events=['add','change','unlink','addDir','unlinkDir'];
export function watchCatalogContent(watcher,root,scope,onInvalidate){
 const key=catalogRootKey(root);let bindings=registry.watchers.get(watcher);
 if(!bindings){bindings=new Map();registry.watchers.set(watcher,bindings);}
 bindings.get(key)?.(); // Vite may reuse a watcher during a config restart.
 const directories=[path.resolve(root,'src/content'),path.join(fs.realpathSync.native(root),'src/content')].map(normalize);
 const invalidate=file=>{
  const target=normalize(path.resolve(root,String(file)));
  const directory=directories.find(dir=>target===dir||target.startsWith(dir+path.sep));
  if(directory){scope.invalidate();onInvalidate?.(path.relative(directory,target).split(path.sep).join('/'));}
 };
 // Prepend per-event listeners: invalidate before content-loader listeners render.
 for(const event of events)watcher.prependListener(event,invalidate);
 watcher.add(path.resolve(root,'src/content')); // Reuse Vite's watcher; no fs.watch instances.
 const detach=()=>{
  for(const event of events)watcher.removeListener(event,invalidate);
  if(bindings.get(key)===detach)bindings.delete(key);
 };
 bindings.set(key,detach);return detach;
}
export function catalogCacheIntegration(){
 let root,scope,detach;
 const close=()=>{detach?.();detach=undefined;scope?.dispose();scope=undefined;};
 return {name:'lab-catalog-snapshot',hooks:{
  'astro:config:setup':({config,command})=>{
   close();root=fileURLToPath(config.root);
   if(command==='build'||command==='dev')scope=beginCatalogScope(root,command);
  },
  'astro:server:setup':({server})=>{if(scope)detach=watchCatalogContent(server.watcher,root,scope,relative=>{
   // Astro's Markdown loader already emits this event for primary index.md changes.
   // Auxiliary files are not content entries, but alter files/checksums/static paths.
   if(/^(research|sources|contributors|sequences)\/[^/]+\/index\.md$/.test(relative))return;
   for(const name of ['ssr','prerender'])server.environments?.[name]?.hot.send('astro:content-changed',{});
   server.environments?.client?.hot.send({type:'full-reload',path:'*'});
  });},
  'astro:server:done':close,
  'astro:build:done':close
 }};
}
