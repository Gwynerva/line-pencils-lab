import { visit } from 'unist-util-visit';
import { readEntries, references } from './catalog.mjs';
export default function wiki(){return (tree,file)=>{
 const entries=readEntries();
 visit(tree,'inlineMath',node=>{
  const original=String(file.value).slice(node.position?.start?.offset,node.position?.end?.offset);
  if(original.startsWith('$$')){
   node.type='math';
   node.data={hName:'pre',hChildren:[{type:'element',tagName:'code',properties:{className:['language-math','math-display']},children:[{type:'text',value:node.value}]}]};
  }
 });
 visit(tree,'text',(node,index,parent)=>{
  if(!parent||parent.type==='link')return;
  const regex=/\[\[(research|source):([a-z0-9-]+)(?:#([a-z0-9-]+))?\]\]/g;let match,last=0,parts=[];
  while((match=regex.exec(node.value))){
   if(match.index>last)parts.push({type:'text',value:node.value.slice(last,match.index)});
   const target=entries.find(e=>e.kind===(match[1]==='source'?'sources':'research')&&e.id===match[2]);
   if(!target)throw new Error(`Unknown reference ${match[0]}`);
   parts.push({type:'link',url:target.url+(match[3]?`#${match[3]}`:''),children:[{type:'text',value:target.title}]});last=regex.lastIndex;
  }
  if(parts.length){if(last<node.value.length)parts.push({type:'text',value:node.value.slice(last)});parent.children.splice(index,1,...parts);return index+parts.length;}
 });
};}
