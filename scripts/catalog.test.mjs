import test from 'node:test';
import assert from 'node:assert/strict';
import {catalogIndex} from './catalog.mjs';

test('catalog lookups reuse immutable inputs but observe ordinary mutable arrays',()=>{
 const entries=[{kind:'sources',id:'s',title:'Original'}];
 const initial=catalogIndex(entries);entries[0]={kind:'sources',id:'s',title:'Changed'};
 assert.equal(catalogIndex(entries).get('sources:s').title,'Changed');
 const frozen=Object.freeze(entries);assert.strictEqual(catalogIndex(frozen),catalogIndex(frozen));
 assert.notStrictEqual(initial,catalogIndex(frozen));
});

test('cached Markdown references cannot be corrupted by another consumer',()=>{
 const body='[A](source:paper)';const first=references(body);
 assert.throws(()=>first.push({kind:'sources',id:'wrong'}),TypeError);
 assert.throws(()=>{first[0].id='wrong';},TypeError);
 assert.equal(references(body)[0].id,'paper');
});
import {latest,references,enrich} from './catalog.mjs';
test('fundamental list filters by sequence, orders dates and ids, caps at thirty',()=>{
const entries=Array.from({length:35},(_,i)=>({id:`item-${String(i).padStart(2,'0')}`,kind:'research',level:'fundamental',sequences:['b'],updated:'2026-12-01'})).reverse();
entries.push({id:'other',kind:'research',level:'ordinary',sequences:['b'],updated:'2026-12-02'},{id:'wrong',kind:'research',level:'fundamental',sequences:['c'],updated:'2026-12-02'});
const result=latest(entries,'b');assert.equal(result.length,30);assert.equal(result[0].id,'item-00');assert.equal(result[29].id,'item-29');
});
test('references preserve anchors and distinguish source namespace',()=>{assert.deepEqual(references('[paper](source:paper#proof) [lemma](research:lemma)'),[{kind:'sources',id:'paper',anchor:'proof'},{kind:'research',id:'lemma',anchor:undefined}]);});

test('Markdown links, reference definitions and legacy references share catalog targets',()=>{
 const body='[A](research:lemma#proof) [B](source:paper) [C](contributor:gpt) [D](sequence:b) [E][ref]\n\n[ref]: source:paper#statement\n\n`[ignored](source:fake)`\n\n```md\n[fake](source:fake)\n```';
 assert.deepEqual(references(body),[{kind:'research',id:'lemma',anchor:'proof'},{kind:'sources',id:'paper',anchor:undefined},{kind:'contributors',id:'gpt',anchor:undefined},{kind:'sequences',id:'b',anchor:undefined},{kind:'sources',id:'paper',anchor:'statement'}]);
 const entries=[{id:'a',kind:'research',title:'A',url:'/a',body:'[a](source:s) [s](source:s)'},{id:'s',kind:'sources',title:'S',url:'/s',body:''}];assert.equal(enrich(entries)[1].backlinks.length,1);
});
test('backlinks are derived and deduplicated per referring page',()=>{const entries=[{id:'a',kind:'research',title:'A',url:'/a',body:'[s](source:s) [s](source:s)'},{id:'s',kind:'sources',title:'S',url:'/s',body:''}];assert.equal(enrich(entries)[1].backlinks.length,1);});
