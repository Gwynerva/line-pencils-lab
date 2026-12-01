import {visit} from 'unist-util-visit';
export default function searchMath(){return tree=>{
 visit(tree,'element',(node,index,parent)=>{
  if(!node.properties?.className?.includes('katex')||!parent)return;
  let tex='';visit(node,'element',child=>{if(child.tagName==='annotation'&&child.properties?.encoding==='application/x-tex')tex=child.children?.map(c=>c.value??'').join('')??'';});
  node.properties['data-pagefind-ignore']='';
  if(tex){parent.children.splice(index+1,0,{type:'element',tagName:'span',properties:{className:['search-math'],'aria-hidden':'true'},children:[{type:'text',value:tex}]});return index+2;}
 });
};}
