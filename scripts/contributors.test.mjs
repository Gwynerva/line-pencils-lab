import test from 'node:test';
import assert from 'node:assert/strict';
import {enrich,references} from './catalog.mjs';
import {resolveCredits,creditLabel} from '../src/lib/contributors.mjs';
const person={id:'mark-kim',kind:'contributors',title:'Mark Kim',authorType:'person',url:'/contributors/mark-kim/',body:''};
const ai={id:'gpt',kind:'contributors',title:'GPT',authorType:'ai',url:'/contributors/gpt/',body:''};
test('work authors remain separate from AI contributors in attribution and machine exports',()=>{
 const article={id:'paper',kind:'sources',title:'Paper',body:'',authors:['Mark Kim'],credits:[{id:'mark-kim',role:'author',scope:'work'},{id:'gpt',role:'contributor',scope:'presentation'}]};
 const rows=enrich([article,person,ai]);
 assert.deepEqual(rows[0].authors,['Mark Kim']);
 assert.deepEqual(rows[0].credits.map(c=>[c.name,c.authorType,c.role,c.scope]),[['Mark Kim','person','author','work'],['GPT','ai','contributor','presentation']]);
 assert.equal(rows[1].backlinks[0].credits[0].role,'author');
 assert.equal(rows[2].backlinks[0].credits[0].scope,'presentation');
 assert.equal(creditLabel('contributor','presentation','sources'),'Lab contributor');
 assert.equal(creditLabel('contributor','work','sources'),'Contributor');
});
test('editor credits are rejected rather than silently relabelled',()=>{
 assert.throws(()=>resolveCredits({id:'r',credits:[{id:'gpt',role:'editor',scope:'presentation'}]},[ai]),/invalid credit/);
});

test('unknown identities, duplicate credits and invented roles fail publication',()=>{
 assert.throws(()=>resolveCredits({id:'r',credits:[{id:'unknown',role:'author',scope:'work'}]},[person]),/unknown author/);
 assert.throws(()=>resolveCredits({id:'r',credits:[{id:'mark-kim',role:'author',scope:'work'},{id:'mark-kim',role:'author',scope:'work'}]},[person]),/duplicate credit/);
 assert.throws(()=>resolveCredits({id:'r',credits:[{id:'mark-kim',role:'owner'}]},[person]),/invalid credit/);
 assert.throws(()=>resolveCredits({id:'r',credits:[{id:'gpt',scope:'unspecified'}]},[ai]),/invalid credit/);
 assert.throws(()=>resolveCredits({id:'r',credits:[{id:'gpt'}]},[ai]),/invalid credit/);
});
test('author citations have a stable namespace and preserve anchors',()=>{
 assert.deepEqual(references('[mark-kim](contributor:mark-kim#credited-works)'),[{kind:'contributors',id:'mark-kim',anchor:'credited-works'}]);
});
