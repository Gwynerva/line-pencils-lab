import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {checkUtf8} from './utf8.mjs';
test('publication rejects malformed text and replacement characters while preserving Unicode',()=>{
 const root=fs.mkdtempSync(path.join(os.tmpdir(),'line-pencils-utf8-'));
 try{
  const file=path.join(root,'proof.md');
  fs.writeFileSync(file,'A theorem: ∑ θ ≤ √n. Источник.','utf8');
  assert.equal(checkUtf8(root),1);
  fs.writeFileSync(file,Buffer.from([0xcf,0xf0,0xe8]));
  assert.throws(()=>checkUtf8(root),/Invalid UTF-8/);
  fs.writeFileSync(file,'Broken: \uFFFD','utf8');
  assert.throws(()=>checkUtf8(root),/replacement character/);
 }finally{
  assert(path.resolve(root).startsWith(path.resolve(os.tmpdir())+path.sep)&&path.basename(root).startsWith('line-pencils-utf8-'));
  fs.rmSync(root,{recursive:true,force:true});
 }
});
