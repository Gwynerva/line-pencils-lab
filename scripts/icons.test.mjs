import test from 'node:test';
import assert from 'node:assert/strict';
import {entityIconKeys,entityIconKey,iconNodes,iconSvg} from './icons.mjs';

test('all entity types use valid published Lucide data and decorative SVG',()=>{
 for(const key of entityIconKeys){
  assert(iconNodes(key).length>0,key);
  assert(iconNodes(key).every(([tag,props])=>['path','rect','circle','line','polyline','polygon','ellipse'].includes(tag)&&typeof props==='object'),key);
  assert.match(iconSvg(key),/^<svg .*aria-hidden="true"/);
 }
 assert.notDeepEqual(iconNodes('person'),iconNodes('ai'));
 assert.notDeepEqual(iconNodes('website'),iconNodes('article'));
 assert.equal(entityIconKey({kind:'contributors',authorType:'ai'}),'ai');
 assert.equal(entityIconKey({kind:'sources',sourceType:'book'}),'book');
 assert.equal(entityIconKey({kind:'research'}),'research');
 assert.match(iconSvg('research',{class:'a"<&'}),/class="a&quot;&lt;&amp;"/);
 assert.throws(()=>iconNodes('missing'),/Unknown entity icon/);
});
