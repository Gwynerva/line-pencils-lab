import assert from 'node:assert/strict';
import {unified} from 'unified';
import parse from 'remark-parse';
import math from 'remark-math';
import katex from 'katex';

export function assertMathDelimiters(markdown,label){
 const tree=unified().use(parse).use(math).parse(markdown);
 function inspect(node){
  if(node.type==='text'){
   const raw=markdown.slice(node.position.start.offset,node.position.end.offset);
   assert(!/(?<!\\)(?:\\\\)*\$/.test(raw),`${label}: unmatched or unrendered math delimiter; escape a literal dollar sign`);
  }
  if(node.type==='code'&&node.lang==='mermaid'){
   for(const match of node.value.matchAll(/\$\$([\s\S]*?)\$\$/g)){
    try{katex.renderToString(match[1],{throwOnError:true,strict:'error'});}
    catch(error){throw new Error(`${label}: invalid mathematics inside a Mermaid diagram: ${error.message}`);}
   }
  }
  if(node.type==='math'||node.type==='inlineMath'){
   const raw=markdown.slice(node.position.start.offset,node.position.end.offset);
   if(raw.startsWith('$$')){
    const lines=raw.trim().split('\n');
    assert(node.type==='math'&&lines[0].trim()==='$$'&&lines.at(-1).trim()==='$$',`${label}: display-math delimiters must be on separate lines`);
   }
  }
  for(const child of node.children??[])inspect(child);
 }
 inspect(tree);
}

export function assertRenderedMath(markdown,html,label){
 assert(!/<[^>]*\bclass=["'][^"']*\bkatex-error\b/i.test(html)&&!/<[^>]*\btitle=["']ParseError:/i.test(html),`${label}: a mathematical formula rendered as an error`);
 const tree=unified().use(parse).use(math).parse(markdown);
 let expected=0;
 function count(node){if(node.type==='math'||node.type==='inlineMath')expected++;for(const child of node.children??[])count(child);}
 count(tree);
 const rendered=[...html.matchAll(/<span\b[^>]*\bclass=["']katex["']/g)].length;
 assert.equal(rendered,expected,`${label}: missing or unrendered mathematics (expected ${expected}, found ${rendered})`);
 return rendered;
}
