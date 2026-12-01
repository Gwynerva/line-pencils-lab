import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {readEntries} from './catalog.mjs';
for(const kind of ['research','sources','sequences'])test(`${kind} modules export companion assets but only index.md is content`,()=>{
 const root=fs.mkdtempSync(path.join(os.tmpdir(),'line-pencils-module-'));
 try{
 const dir=path.join(root,`src/content/${kind}/example`);fs.mkdirSync(path.join(dir,'figures'),{recursive:true});
 fs.writeFileSync(path.join(dir,'index.md'),'---\nid: example\ntitle: Example\n---\n\n![Plot](figures/a plot.svg)');
 fs.writeFileSync(path.join(dir,'notes.md'),'Supporting notes');fs.writeFileSync(path.join(dir,'figures/a plot.svg'),'<svg/>');fs.writeFileSync(path.join(dir,'.private'),'hidden');
 const entries=readEntries(root);assert.equal(entries.length,1);const entry=entries[0];assert.equal(entry.url,`/line-pencils-lab/${kind}/example/`);assert.equal(entry.assets.length,2);assert.equal(entry.files.length,3);assert.equal(entry.files[0].name,'index.md');assert.equal(entry.files[0].url,entry.markdown);assert(entry.assets.some(asset=>asset.url.endsWith('figures/a%20plot.svg')));assert(entry.assets.some(asset=>asset.url===`/line-pencils-lab/${kind}/example/notes.md`));assert.equal(entry.downloads,undefined);assert(!entry.assets.some(asset=>'file' in asset));
 }finally{assert(path.resolve(root).startsWith(path.resolve(os.tmpdir())+path.sep)&&path.basename(root).startsWith('line-pencils-module-'));fs.rmSync(root,{recursive:true,force:true});}
});
