import {visit,SKIP} from 'unist-util-visit';
import {entityIconKey,iconNodes} from './icons.mjs';
import {readEntries,catalogIndex} from './catalog.mjs';
import {referenceTarget} from './reference-targets.mjs';
export default function contentLinks(){return tree=>{
 const targets=catalogIndex(readEntries());
 visit(tree,'element',node=>{
  if(['pre','code','math'].includes(node.tagName)||(node.properties?.className??[]).includes('katex'))return SKIP;
  if(node.tagName!=='a'||node.properties?.['data-destination-icon'])return;
  const ref=referenceTarget(node.properties?.href??'');if(!ref)return;
  const target=targets.get(`${ref.kind}:${ref.id}`);
  const iconKey=entityIconKey(target??{kind:ref.kind});
  node.properties['data-destination-icon']=ref.kind;
  if(target){
   node.properties['data-link-title']=target.title;
   node.properties['data-link-description']=target.description;
   node.properties['data-link-type']=ref.kind==='sources'?({website:'Website',article:'Article',book:'Book',other:'Source'}[target.sourceType]):ref.kind==='contributors'?'Contributor':ref.kind==='sequences'?'Sequence':'Research';
  }
  const decoration={type:'element',tagName:'span',properties:{className:['destination-mark'],'aria-hidden':'true'},children:[{type:'element',tagName:'svg',properties:{className:['destination-icon'],viewBox:'0 0 24 24',fill:'none',stroke:'currentColor',strokeWidth:1.7,strokeLinecap:'round',strokeLinejoin:'round','aria-hidden':'true',focusable:'false'},children:iconNodes(iconKey).map(([tagName,properties])=>({type:'element',tagName,properties:{...properties},children:[]}))}]};
  // Bind only the first short word to the icon, leaving long links free to wrap.
  let first=null;
  function firstText(parent){for(let i=0;i<parent.children.length;i++){
   const child=parent.children[i];
   if(child.type==='text'&&/\S/.test(child.value)){first={parent,index:i,node:child};return true;}
   if(child.type==='element'&&(['code','math','svg'].includes(child.tagName)||(child.properties?.className??[]).includes('katex')))return true;
   if(child.type==='element'&&child.children&&firstText(child))return true;
  }return false;}
  firstText(node);
  if(first){const match=first.node.value.match(/^(\s*)(\S+)/u);const chars=Array.from(match[2]);const length=chars.slice(0,8).join('').length;const end=match[1].length+length;
   first.parent.children.splice(first.index,1,{type:'text',value:match[1]},{type:'element',tagName:'span',properties:{className:['destination-start']},children:[decoration,{type:'text',value:first.node.value.slice(match[1].length,end)}]},{type:'text',value:first.node.value.slice(end)});
  }else node.children.unshift(decoration);
 });
};}
