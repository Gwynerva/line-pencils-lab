import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {readEntries} from './catalog.mjs';
for(const kind of ['research','sources','sequences','contributors'])test(`${kind} modules export companion assets but only index.md is content`,()=>{
 const root=fs.mkdtempSync(path.join(os.tmpdir(),'line-pencils-module-'));
 try{
 const dir=path.join(root,`src/content/${kind}/example`);fs.mkdirSync(path.join(dir,'figures'),{recursive:true});
 fs.writeFileSync(path.join(dir,'index.md'),'---\nid: example\ntitle: Example\n---\n\n![Plot](figures/a plot.svg)');
 fs.writeFileSync(path.join(dir,'notes.md'),'Supporting notes');fs.writeFileSync(path.join(dir,'figures/a plot.svg'),'<svg/>');fs.writeFileSync(path.join(dir,'.private'),'hidden');
 const entries=readEntries(root);assert.equal(entries.length,1);const entry=entries[0];assert.equal(entry.url,`/line-pencils-lab/${kind}/example/`);assert.equal(entry.assets.length,2);assert.equal(entry.files.length,3);assert.equal(entry.files[0].name,'index.md');assert.equal(entry.files[0].url,entry.markdown);assert(entry.assets.some(asset=>asset.url.endsWith('figures/a%20plot.svg')));assert(entry.assets.some(asset=>asset.url===`/line-pencils-lab/${kind}/example/notes.md`));assert.equal(entry.downloads,undefined);assert(!entry.assets.some(asset=>'file' in asset));
 }finally{assert(path.resolve(root).startsWith(path.resolve(os.tmpdir())+path.sep)&&path.basename(root).startsWith('line-pencils-module-'));fs.rmSync(root,{recursive:true,force:true});}
});


test('file checksums describe downloadable UTF-8 Markdown and unchanged binary bytes',()=>{
 const root=fs.mkdtempSync(path.join(os.tmpdir(),'line-pencils-module-'));
 try {
  const dir=path.join(root,'src/content/sources/example');fs.mkdirSync(dir,{recursive:true});
  const raw='---\nid: example\ntitle: Unicode α\n---\n\nProof ∑.';
  fs.writeFileSync(path.join(dir,'index.md'),'\uFEFF'+raw,'utf8');
  fs.writeFileSync(path.join(dir,'abc.txt'),'abc');
  fs.writeFileSync(path.join(dir,'certificate.bin'),Buffer.from([0,255,128,65]));
  const entry=readEntries(root)[0];
  assert.equal(entry.raw,raw); // The raw export omits the input BOM.
  assert.equal(entry.files[0].bytes,Buffer.byteLength(raw,'utf8'));
  assert.equal(entry.assets.find(f=>f.name==='abc.txt').sha256,'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad');
  assert(entry.files.every(f=>/^[0-9a-f]{64}$/.test(f.sha256)));
  assert.equal(entry.assets.find(f=>f.name==='certificate.bin').bytes,4);
  assert.notEqual(entry.files[0].sha256,entry.assets.find(f=>f.name==='abc.txt').sha256);
 } finally {
  assert(path.resolve(root).startsWith(path.resolve(os.tmpdir())+path.sep)&&path.basename(root).startsWith('line-pencils-module-'));
  fs.rmSync(root,{recursive:true,force:true});
 }
});
