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
   try{katex.renderToString(node.value,{throwOnError:true,strict:'error',displayMode:node.type==='math'});}
   catch(error){throw new Error(`${label}: invalid mathematical formula: ${error.message}`);}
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
 assertMathDelimiters(markdown,label);
 assert(!/<[^>]*\bclass=["'][^"']*\bkatex-error\b/i.test(html)&&!/<[^>]*\btitle=["']ParseError:/i.test(html),`${label}: a mathematical formula rendered as an error`);
 const tree=unified().use(parse).use(math).parse(markdown);
 const formulas=[];
 function count(node){if(node.type==='math'||node.type==='inlineMath')formulas.push(node.value);for(const child of node.children??[])count(child);}
 count(tree);
 const rendered=[...html.matchAll(/<span\b[^>]*\bclass=["']katex["']/g)].length;
 assert.equal(rendered,formulas.length,`${label}: missing or unrendered mathematics (expected ${formulas.length}, found ${rendered})`);
 const entities={amp:'&',lt:'<',gt:'>',quot:'"',apos:"'"};
 const annotations=[...html.matchAll(/<annotation\b[^>]*\bencoding=["']application\/x-tex["'][^>]*>([\s\S]*?)<\/annotation>/g)].map(m=>m[1].replace(/&(#x[\da-f]+|#\d+|amp|lt|gt|quot|apos);/gi,(_,code)=>code[0]==='#'?String.fromCodePoint(parseInt(code.slice(code[1]?.toLowerCase()==='x'?2:1),code[1]?.toLowerCase()==='x'?16:10)):entities[code.toLowerCase()]));
 // HTML parsing normalizes source line endings; preserve every other TeX character.
 const lineEndings=value=>value.replace(/\r\n?/g,'\n');
 assert.deepEqual(annotations.map(lineEndings),formulas.map(lineEndings),`${label}: rendered formula text differs from Markdown`);
 return rendered;
}
