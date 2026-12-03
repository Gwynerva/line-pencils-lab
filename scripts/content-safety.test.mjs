import test from 'node:test';
import assert from 'node:assert/strict';
import {isSafeSvg,assertSafeSvg,assertHttpUrl} from './content-safety.mjs';
import {mediaType} from './media.mjs';

test('static SVG keeps local gradients and theme colors but rejects active or external resources',()=>{
 const safe='<svg xmlns="http://www.w3.org/2000/svg"><defs><path id="shape"/></defs><use href = "#shape"/><path fill="url(\'#paint\')" style="stroke:var(--ink)"/></svg>';
 assert(isSafeSvg(safe));assert.equal(mediaType(Buffer.from(safe)),'image/svg+xml');
 for(const fragment of ['<script>alert(1)</script>','<g onload="alert(1)"/>','<foreignObject/>','<image href="https://example.test/a.png"/>','<use href="&#35;hidden"/>','<style>@import "https://example.test/a.css";</style>','<path fill="url(https://example.test/a.svg#x)"/>','<set attributeName="href" to="javascript:alert(1)"/>','<style>@\\69mport "x";</style>']){
  const svg='<svg>'+fragment+'</svg>';
  assert.throws(()=>assertSafeSvg(svg),/unsafe/,fragment);assert.equal(mediaType(Buffer.from(svg)),null,fragment);
 }
 assert(!isSafeSvg('<!DOCTYPE svg [<!ENTITY x SYSTEM "file:///x">]><svg/>'));
});

test('external metadata accepts public HTTP URLs and rejects executable URLs or credentials',()=>{
 for(const url of ['https://example.test/paper?q=one#proof','http://example.test/'])assert.doesNotThrow(()=>assertHttpUrl(url));
 for(const url of ['javascript:alert(1)','data:text/html,test','file:///x','/relative','https://user:secret@example.test/',' https://example.test/'])assert.throws(()=>assertHttpUrl(url),/URL/);
});
