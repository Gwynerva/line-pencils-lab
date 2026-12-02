import test from 'node:test';
import assert from 'node:assert/strict';
import {enrich as enrichIndexed} from './catalog.mjs';
import {resolveCredits as resolveCreditsIndexed} from '../src/lib/contributors.mjs';
const entry=(kind,id,body='',extra={})=>({kind,id,title:`${kind}/${id}`,url:`/${kind}/${id}/`,body,raw:`Raw ${kind}/${id}`,...extra});
function freeze(value){if(value&&typeof value==='object'){for(const child of Object.values(value))freeze(child);Object.freeze(value);}return value;}
function fixture(){return [
 entry('sources','z','[shared](research:shared#proof) [shared](research:shared) [shared](contributor:shared#credited-works)',{authors:['Source Scholar'],credits:[{id:'shared',role:'author',scope:'work'},{id:'ai',role:'contributor',scope:'presentation'},{id:'shared',role:'contributor',scope:'presentation'}]}),
 entry('contributors','shared','[shared](source:shared#bibliography)',{title:'Shared Person',authorType:'person',externalUrl:'https://example.test/person',orcid:'0000-0000-0000-0000'}),
 entry('research','shared','[shared](source:shared#alpha) [shared](source:shared#beta)',{credits:[{id:'ai',role:'contributor',scope:'presentation'}]}),
 entry('sources','shared','',{authors:['Preserved legacy author']}),
 entry('contributors','ai','',{title:'AI Family',authorType:'ai',avatar:{path:'avatar.svg',url:'/contributors/ai/avatar.svg',type:'image/svg+xml'}}),
 entry('research','citer','[shared](source:shared) [shared](research:shared) [shared](contributor:shared) [shared](source:shared)',{credits:[{id:'shared',role:'author',scope:'work'},{id:'ai',role:'contributor',scope:'presentation'}]}),
 entry('sequences','b','[shared](research:shared) [shared](contributor:shared)',{authors:['Sequence curator']})
 ];}
test('namespaces, ordered citations/credits and once-per-page backlinks remain exact on frozen inputs',()=>{
 const inputs=freeze(fixture()),before=JSON.stringify(inputs);const rows=enrichIndexed(inputs);
 assert.deepEqual(rows[0].links.map(l=>[l.kind,l.id,l.url,l.relation??'citation',l.role,l.scope]),[
 ['research','shared','/research/shared/#proof','citation',undefined,undefined],['research','shared','/research/shared/','citation',undefined,undefined],['contributors','shared','/contributors/shared/#credited-works','citation',undefined,undefined],['contributors','shared','/contributors/shared/','credit','author','work'],['contributors','ai','/contributors/ai/','credit','contributor','presentation'],['contributors','shared','/contributors/shared/','credit','contributor','presentation']]);
 assert.deepEqual(rows[2].backlinks.map(e=>[e.kind,e.id]),[['sources','z'],['research','citer'],['sequences','b']]);
 assert.deepEqual(rows[3].backlinks.map(e=>[e.kind,e.id]),[['contributors','shared'],['research','shared'],['research','citer']]);
 assert.deepEqual(rows[1].backlinks.map(e=>[e.id,e.credits]),[['z',[{role:'author',scope:'work'},{role:'contributor',scope:'presentation'}]],['citer',[{role:'author',scope:'work'}]],['b',[]]]);
 assert.deepEqual(rows[0].credits[0],{id:'shared',name:'Shared Person',authorType:'person',role:'author',scope:'work',url:'/contributors/shared/',externalUrl:'https://example.test/person',orcid:'0000-0000-0000-0000'});
 assert.deepEqual(rows[0].authors,['Source Scholar']);assert.deepEqual(rows[2].authors,[]);assert.deepEqual(rows[3].authors,['Preserved legacy author']);
 assert.deepEqual(rows[0].credits[1].avatar,inputs[4].avatar);assert.equal(JSON.stringify(inputs),before);assert.equal(rows[0].raw,inputs[0].raw);
});
test('missing references retain legacy URL behavior, while invalid credits still fail',()=>{
 const broken=[entry('research','missing-targets','[nope](source:nope) [nope](research:nope#proof) [nope](contributor:nope)')];
 assert.deepEqual(enrichIndexed(broken)[0].links.map(l=>l.url),['undefined','undefined#proof','undefined']);
 for(const credit of [{id:'missing',role:'author',scope:'work'},{id:'shared',role:'invented',scope:'work'},{id:'shared',role:'author',scope:'invalid'}])assert.throws(()=>enrichIndexed([entry('research','bad','',{credits:[credit]}),fixture()[1]]),/unknown author|invalid credit/);
 const duplicate={id:'shared',role:'author',scope:'work'};assert.throws(()=>enrichIndexed([entry('research','bad','',{credits:[duplicate,duplicate]}),fixture()[1]]),/duplicate credit/);
 assert.deepEqual(resolveCreditsIndexed(fixture()[0],fixture()),resolveCreditsIndexed(fixture()[0],fixture(),new Map(fixture().filter(e=>e.kind==='contributors').map(e=>[e.id,e]))));
});
test('body scans grow linearly and each invocation observes changed entries without an enrichment cache',()=>{
 let reads=0;const inputs=Array.from({length:120},(_,i)=>{const e=entry('research',`r-${i}`);Object.defineProperty(e,'body',{enumerable:true,get(){reads++;return `[next](research:r-${(i+1)%120})`;}});return e;});
 const first=enrichIndexed(inputs);assert(reads<=2*inputs.length);assert.equal(first[0].backlinks[0].id,'r-119');
 const changed=fixture();const initial=enrichIndexed(changed);changed[1].title='Renamed';changed[0].body='[shared](source:shared#changed)';changed[0].credits=[{id:'ai',role:'contributor',scope:'presentation'}];
 const updated=enrichIndexed(changed);assert.notDeepEqual(updated,initial);assert.deepEqual(updated[0].links.map(e=>e.url),['/sources/shared/#changed','/contributors/ai/']);assert.equal(updated[5].credits[0].name,'Renamed');
});
