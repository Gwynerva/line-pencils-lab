import test,{after} from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {createMarkdownProcessor} from '@astrojs/markdown-remark';
import tables from './tables.mjs';
import contentLinks from './content-links.mjs';
import math from 'remark-math';
import katex from 'rehype-katex';
import {avatarGradient,mediaType,resolveAvatar} from './media.mjs';
import {readEntries} from './catalog.mjs';
import {beginCatalogScope} from './catalog-cache.mjs';
// Rendering tests share the same immutable catalog scope as a real Astro build.
const catalogScope=beginCatalogScope(process.cwd(),'build');
after(()=>catalogScope.dispose());
test('table options contain math and establish accessible frozen headers',async()=>{
 const processor=await createMarkdownProcessor({remarkPlugins:[math],rehypePlugins:[katex,tables]});
 const {code}=await processor.render('[table rows=2 cols=1 height=18rem]\n\n| n | Value |\n| - | - |\n| 2 | $n^2$ |\n| 3 | 9 |');
 assert.match(code,/class="table-scroll"/);assert.match(code,/max-height:18rem/);assert.match(code,/tabindex="0"/);assert.match(code,/scope="row"/);assert.match(code,/scope="col"/);assert.match(code,/data-frozen-row/);assert.match(code,/data-frozen-col/);assert.match(code,/class="katex"/);assert.doesNotMatch(code,/\[table rows/);
});
test('destination icons decorate only internal entity links, preserving anchors and text',async()=>{
 const processor=await createMarkdownProcessor({rehypePlugins:[contentLinks,contentLinks]});
 const {code}=await processor.render('[Result](/line-pencils-lab/research/example/#proof) [External](https://elsewhere.test/line-pencils-lab/research/example/) [Index](/line-pencils-lab/research/) `contributor:test`');
 assert.equal((code.match(/destination-icon/g)??[]).length,2); // one data attribute, one SVG class
 assert.match(code,/<span class="destination-start"><span class="destination-mark"[\s\S]*?<\/svg><\/span>Result<\/span>/);assert.match(code,/>External<\/a>/);assert.match(code,/>Index<\/a>/);assert.match(code,/aria-hidden="true"/);
});
test('avatars use deterministic gradients and sniff MIME rather than filename',()=>{
 assert.deepEqual(avatarGradient('gpt'),avatarGradient('gpt'));assert.notDeepEqual(avatarGradient('gpt'),avatarGradient('claude'));
 assert.equal(mediaType(Buffer.from('GIF89a')),'image/gif');assert.equal(mediaType(Buffer.from('not an image')),null);
 const root=fs.mkdtempSync(path.join(os.tmpdir(),'lab-avatar-'));try{
 const dir=path.join(root,'src/content/contributors/person');fs.mkdirSync(dir,{recursive:true});fs.writeFileSync(path.join(dir,'portrait.blob'),'GIF89a');
 const assets=[{path:'portrait.blob',url:'/media'}];assert.equal(resolveAvatar({path:'portrait.blob'},'contributors','person',assets,root).type,'image/gif');
 for(const value of ['../portrait.blob','/portrait.blob','%2e%2e/portrait.blob','portrait.blob?x'])assert.throws(()=>resolveAvatar({path:value},'contributors','person',assets,root),/unsafe/);
 assert.throws(()=>resolveAvatar({path:'portrait.blob',type:'video/mp4'},'contributors','person',assets,root),/MIME/);
 assert.throws(()=>resolveAvatar({path:'portrait.blob'},'sources','person',assets,root),/contributor/);
 }finally{fs.rmSync(root,{recursive:true,force:true});}
});
test('actual source links point to each module index on the publication branch',()=>{for(const entry of readEntries())assert.equal(entry.githubSource,`https://github.com/Gwynerva/line-pencils-lab/blob/main/src/content/${entry.kind}/${entry.id}/index.md`);});
import moduleLinks from './module-links.mjs';
import {pathToFileURL} from 'node:url';
test('ordinary relative links resolve as entities before module file validation',async()=>{
 const processor=await createMarkdownProcessor({remarkPlugins:[moduleLinks],rehypePlugins:[contentLinks]});
 const {code}=await processor.render('[Profile](../../contributors/gpt/#credited-works) [gpt](contributor:gpt)',{fileURL:pathToFileURL(path.resolve('src/content/research/finite-template-palette-lift/index.md'))});
 assert.equal((code.match(/class="destination-icon"/g)??[]).length,2);
 assert.match(code,/href="\/line-pencils-lab\/contributors\/gpt\/#credited-works"/);
});

test('zero-height table options fail instead of hiding content',()=>{
 const tree={type:'root',children:[{type:'element',tagName:'p',children:[{type:'text',value:'[table rows=1 cols=1 height=0px]'}]},{type:'element',tagName:'table',properties:{},children:[]}]};
 assert.throws(()=>tables()(tree),/height must be positive/);
});

test('typography glue stays decorative and leaves text, contractions, code and math exact',async()=>{
 const source=`Don't change an author's **conclusion**, or the [linked result](/line-pencils-lab/research/example/). Inline code: \`don't_split(),\` and $n^2$.`;
 const processor=await createMarkdownProcessor({remarkPlugins:[math],rehypePlugins:[katex,contentLinks]});
 const {code}=await processor.render(source);
 assert.doesNotMatch(code,/\u2060/);
 assert.match(code,/class="destination-mark" aria-hidden="true"/);
 assert.match(code,/<strong>conclusion<\/strong>,/);
 assert.match(code,/<code>don't_split\(\),<\/code>/);
 assert.match(code,/Don\u2019t change an author\u2019s/);
 const baseline=await (await createMarkdownProcessor({remarkPlugins:[math],rehypePlugins:[katex]})).render(source);
 assert.equal(code.replace(/<span class="destination-mark"[\s\S]*?<\/svg><\/span>/g,'').replace(/<span class="destination-start">([^<]*)<\/span>/g,'$1').replace(/ data-destination-icon="[^"]+"/g,''),baseline.code);
 assert.match(code,/<annotation encoding="application\/x-tex">n\^2<\/annotation>/);
 assert.equal((code.match(/class="destination-mark"/g)??[]).length,1);
});

test('typed Markdown targets preserve rich labels, references and preview metadata',async()=>{
 const processor=await createMarkdownProcessor({remarkPlugins:[math,moduleLinks],rehypePlugins:[katex,contentLinks]});
 const {code}=await processor.render('[**the profile**](contributor:gpt#credited-works) [counts](sequence:d) [named][profile]\n\n[profile]: contributor:claude');
 assert.match(code,/href="\/line-pencils-lab\/contributors\/gpt\/#credited-works"/);
 assert.match(code,/<strong><span class="destination-start">/);
 assert.match(code,/data-link-title="GPT"/);assert.match(code,/data-link-type="Contributor"/);assert.match(code,/data-link-description="[^"]+"/);
 assert.match(code,/href="\/line-pencils-lab\/sequences\/d\/"/);assert.match(code,/href="\/line-pencils-lab\/contributors\/claude\/"/);
 assert.doesNotMatch(code,/href="(?:contributor|sequence):/);
 const broken=url=>({type:'root',children:[{type:'link',url,children:[{type:'text',value:'broken'}]}]});
 assert.throws(()=>moduleLinks()(broken('research:does-not-exist'),{}),/Unknown Lab reference/);
 assert.throws(()=>moduleLinks()(broken('contributor:invalid_id'),{}),/Malformed Lab reference/);
});
