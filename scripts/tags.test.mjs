import test from 'node:test';
import assert from 'node:assert/strict';
import {readEntries} from './catalog.mjs';
import {canonicalTag,tagAliases} from '../src/lib/tags.mjs';

test('retired tag links resolve to populated canonical catalog filters',()=>{
 const entries=readEntries().filter(e=>e.kind==='research');
 const tags=new Set(entries.flatMap(e=>e.tags));
 for(const [old,current] of Object.entries(tagAliases)){
  assert(!tags.has(old),`obsolete catalog tag ${old}`);
  assert(tags.has(current),`empty target ${current}`);
  assert.equal(canonicalTag(old),current);
  assert.equal(canonicalTag(current),current);
 }
 assert.equal(canonicalTag('toString'),'toString');
 assert.equal(canonicalTag('__proto__'),'__proto__');
 assert.equal(canonicalTag('triangle-completion'),'triangle-completion');
});
