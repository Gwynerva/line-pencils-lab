export async function activateDiagrams(){
 const figures=Array.from(document.querySelectorAll<HTMLElement>('.mermaid-figure'));
 if(!figures.length)return;
 let engine:Promise<{mermaid:typeof import('mermaid')['default'],themeSvg:typeof import('../../scripts/svg-colors.mjs')['themeSvg']}>|undefined;
 const load=()=>engine??=(async()=>{
  const [{default:mermaid},{themeSvg}]=await Promise.all([import('mermaid'),import('../../scripts/svg-colors.mjs'),document.fonts.ready]);
  mermaid.initialize({startOnLoad:false,securityLevel:'strict',theme:'base',look:'classic',fontFamily:'system-ui, sans-serif',themeVariables:{primaryColor:'#f0f5f8',primaryTextColor:'#172e3b',primaryBorderColor:'#146b80',lineColor:'#526978',edgeLabelBackground:'#fcfdff'},flowchart:{useMaxWidth:true,htmlLabels:true,nodeSpacing:20,padding:12,wrappingWidth:120}});
  return {mermaid,themeSvg};
 })();
 async function render(figure:HTMLElement){
  const output=figure.querySelector<HTMLElement>('.mermaid-output')!;
  try{
   const {mermaid,themeSvg}=await load();
   const index=figures.indexOf(figure);
   const {svg}=await mermaid.render(`lab-diagram-${index}`,figure.querySelector('code')!.textContent!);
   output.innerHTML=themeSvg(svg);figure.dataset.rendered='true';
  }catch(error){
   figure.querySelector('details')!.open=true;
   output.textContent='Diagram could not be rendered. Its source is shown below.';
   console.error('Mermaid diagram failed',error);
  }
 }
 if(!('IntersectionObserver' in window)){for(const figure of figures)await render(figure);return;}
 const observer=new IntersectionObserver(entries=>{
  for(const entry of entries)if(entry.isIntersecting){observer.unobserve(entry.target);void render(entry.target as HTMLElement);}
 },{rootMargin:'300px'});
 for(const figure of figures)observer.observe(figure);
}
