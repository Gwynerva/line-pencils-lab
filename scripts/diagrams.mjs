import {visit} from 'unist-util-visit';
const escape=value=>value.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
export default function diagrams(){return tree=>{
 visit(tree,'code',node=>{
  if(node.lang!=='mermaid')return;
  const source=escape(node.value);
  node.type='html';
  node.value=`<figure class="mermaid-figure"><div class="mermaid-output" data-pagefind-ignore></div><details class="mermaid-text"><summary>Diagram source</summary><pre><code>${source}</code></pre></details><noscript><p>The diagram source is available above. Enable JavaScript for the graphical view.</p></noscript></figure>`;
 });
};}
