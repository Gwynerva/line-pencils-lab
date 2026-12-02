import {visit} from 'unist-util-visit';
// Markdown paragraph immediately before a table: [table rows=1 cols=1 height=28rem]
export default function tables(){return tree=>{
 visit(tree,'element',(node,index,parent)=>{
  if(node.tagName!=='table'||!parent)return;
  let rows=1,cols=0,height='32rem';
  // Whitespace between block nodes is optional in HAST.
  let markerIndex=index-1;while(parent.children[markerIndex]?.type==='text'&&!parent.children[markerIndex].value.trim())markerIndex--;
  const marker=parent.children[markerIndex];const text=marker?.tagName==='p'&&marker.children?.map(n=>n.value??'').join('');
  const match=typeof text==='string'&&text.match(/^\[table rows=(\d+) cols=(\d+) height=(\d+(?:\.\d+)?(?:rem|px|vh))\]$/);
  if(match){if(parseFloat(match[3])<=0)throw new Error('Table height must be positive');rows=Math.min(20,Number(match[1]));cols=Math.min(20,Number(match[2]));height=match[3];parent.children.splice(markerIndex,1);index--;}
  let r=0;visit(node,'element',tr=>{if(tr.tagName!=='tr')return;let c=0;for(const cell of tr.children.filter(n=>['td','th'].includes(n.tagName))){const header=cell.tagName==='th';if(header)cell.properties.scope='col';else if(c<cols){cell.tagName='th';cell.properties.scope='row';}
   cell.properties={...cell.properties,'data-table-row':r,'data-table-col':c};if(r<rows)cell.properties['data-frozen-row']='';if(c<cols)cell.properties['data-frozen-col']='';c++;}r++;});
  parent.children[index]={type:'element',tagName:'div',properties:{className:['table-scroll'],tabIndex:0,role:'region','aria-label':'Scrollable data table',style:`max-height:${height}`},children:[node]};return index+1;
 });
};}
