export function activateSidebar(){
const narrow=matchMedia('(max-width: 900px)');
const syncSections=()=>document.querySelectorAll<HTMLDetailsElement>('.sidebar-section').forEach(section=>{section.open=!narrow.matches;});
syncSections();narrow.addEventListener('change',syncSections);

// The header scrolls away: measure the space below the sidebar's actual top,
// rather than reserving a permanent header-sized slice of the viewport.
const sidebar=document.querySelector<HTMLElement>('.article-layout>.toc');
if(sidebar){
 let frame=0;
 const measureSidebar=()=>{
  frame=0;
  if(narrow.matches){sidebar.style.removeProperty('--sidebar-available-height');return;}
  const inset=parseFloat(getComputedStyle(sidebar).top)||0;
  const top=Math.max(inset,sidebar.getBoundingClientRect().top);
  const height=`${Math.max(0,window.innerHeight-top-inset)}px`;
  if(sidebar.style.getPropertyValue('--sidebar-available-height')!==height)sidebar.style.setProperty('--sidebar-available-height',height);
 };
 const scheduleSidebar=()=>{if(!frame)frame=requestAnimationFrame(measureSidebar);};
 window.addEventListener('scroll',scheduleSidebar,{passive:true});
 window.addEventListener('resize',scheduleSidebar);
 narrow.addEventListener('change',scheduleSidebar);
 const layoutObserver=new ResizeObserver(scheduleSidebar);
 for(const element of document.querySelectorAll('header,.entity-heading'))layoutObserver.observe(element);
 document.fonts.ready.then(scheduleSidebar);
 measureSidebar();
}

}
