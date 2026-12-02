import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {enrich,readEntries} from './catalog.mjs';
import {sourceAuthors} from '../src/lib/bibliography.mjs';
const profile=(id,title,authorType='person')=>({kind:'contributors',id,title,authorType,url:`/contributors/${id}/`,body:''});
const editor={id:'gpt',role:'contributor',scope:'presentation'};

test('external bibliographic names survive Lab edits without creating contributor links or profiles',()=>{
 const names=Object.freeze(['Michael Cuntz','Sophia Elia','Jean-Philippe Labbé']);
 const paper=Object.freeze({kind:'sources',id:'paper',body:'Original statement.',authors:names,credits:[editor]});
 const rows=enrich([paper,profile('gpt','GPT','ai')]);
 assert.deepEqual(rows[0].authors,names);assert.notStrictEqual(rows[0].authors,names);
 assert.deepEqual(rows[0].credits.map(c=>[c.name,c.role,c.scope]),[['GPT','contributor','presentation']]);
 assert.deepEqual(rows[0].links.map(l=>[l.kind,l.id]),[['contributors','gpt']]);
 assert.equal(rows.filter(e=>e.kind==='contributors').length,1);assert.equal(rows[0].body,paper.body);
 assert.deepEqual(enrich([paper,profile('gpt','Updated display name','ai')])[0].authors,names);
});

test('a participant can be both a bibliographic author and an explicitly credited Lab author',()=>{
 const paper={kind:'sources',id:'paper',body:'',authors:['Mark Kim','External Coauthor'],credits:[{id:'mark-kim',role:'author',scope:'work'},editor]};
 const rows=enrich([paper,profile('mark-kim','Mark Kim'),profile('gpt','GPT','ai')]);
 assert.deepEqual(rows[0].authors,['Mark Kim','External Coauthor']);
 assert.deepEqual(rows[1].backlinks[0].credits,[{role:'author',scope:'work'}]);
 assert.deepEqual(rows[0].credits.map(c=>c.id),['mark-kim','gpt']);
 assert.deepEqual(enrich([{...paper,authors:undefined},profile('mark-kim','Mark Kim'),profile('gpt','GPT','ai')])[0].authors,[]);
});

test('bibliography names preserve Unicode and order; malformed structured credits are not accepted as names',()=>{
 const names=['Labbé','Labb\u0065\u0301','O’Connor','A, B'];assert.deepEqual(sourceAuthors(names),names);
 assert.deepEqual(sourceAuthors(undefined),[]);assert.deepEqual(sourceAuthors([]),[]);
 for(const bad of ['A',null,{},[''],['  '],[' A'],['A '],[{id:'external',role:'contributor'}],[42]])assert.throws(()=>sourceAuthors(bad,'paper'),/paper: source authors/);
});

test('isolated source frontmatter exports names without author modules and observes author-list edits',()=>{
 const root=fs.mkdtempSync(path.join(os.tmpdir(),'lab-bibliography-'));try{
  const dir=path.join(root,'src/content/sources/paper');fs.mkdirSync(dir,{recursive:true});const file=path.join(dir,'index.md');
  const raw='---\nid: paper\ntitle: Paper\nauthors: ["Sophia Elia", "Jean-Philippe Labbé"]\n---\nOriginal text.\n';fs.writeFileSync(file,raw);
  let rows=enrich(readEntries(root));assert.equal(rows.length,1);assert.deepEqual(rows[0].authors,['Sophia Elia','Jean-Philippe Labbé']);assert.equal(rows[0].raw,raw);assert.deepEqual(rows[0].credits,[]);
  fs.writeFileSync(file,raw.replace('Sophia Elia','Michael Cuntz'));rows=enrich(readEntries(root));assert.deepEqual(rows[0].authors,['Michael Cuntz','Jean-Philippe Labbé']);
  fs.writeFileSync(file,raw.replace('["Sophia Elia", "Jean-Philippe Labbé"]','"Not an array"'));assert.throws(()=>readEntries(root),/paper: source authors/);
 }finally{assert(path.resolve(root).startsWith(path.resolve(os.tmpdir())+path.sep)&&path.basename(root).startsWith('lab-bibliography-'));fs.rmSync(root,{recursive:true,force:true});}
});
