export async function activateDiagrams(){
 const figures=Array.from(document.querySelectorAll<HTMLElement>('.mermaid-figure'));
 if(!figures.length)return;
 const {default:mermaid}=await import('mermaid');
 await document.fonts.ready;
 const {themeSvg}=await import('../../scripts/svg-colors.mjs');
 mermaid.initialize({startOnLoad:false,securityLevel:'strict',theme:'base',look:'classic',fontFamily:'system-ui, sans-serif',themeVariables:{primaryColor:'#f0f5f8',primaryTextColor:'#172e3b',primaryBorderColor:'#146b80',lineColor:'#526978',edgeLabelBackground:'#fcfdff'},flowchart:{useMaxWidth:true,htmlLabels:true,nodeSpacing:20,padding:12,wrappingWidth:120}});
 for(const [index,figure] of figures.entries()){
  const output=figure.querySelector<HTMLElement>('.mermaid-output')!;
  try{
   const {svg}=await mermaid.render(`lab-diagram-${index}`,figure.querySelector('code')!.textContent!);
   output.innerHTML=themeSvg(svg);figure.dataset.rendered='true';
  }catch(error){
   figure.querySelector('details')!.open=true;
   output.textContent='Diagram could not be rendered. Its source is shown below.';
   console.error('Mermaid diagram failed',error);
  }
 }
}
