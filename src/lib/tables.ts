export function activateTables(){
 for(const wrapper of document.querySelectorAll<HTMLElement>('.table-scroll')){
  let frame=0;
  const measure=()=>{
   frame=0;const table=wrapper.querySelector('table');if(!table)return;
   // Read all geometry before writing sticky offsets to avoid layout thrashing.
   const rows=Array.from(table.rows).map(row=>({height:row.getBoundingClientRect().height,cells:Array.from(row.cells).map(cell=>({cell,width:cell.getBoundingClientRect().width}))}));
   let top=0;
   for(const row of rows){let left=0;for(const {cell,width} of row.cells){cell.style.setProperty('--freeze-top',top+'px');cell.style.setProperty('--freeze-left',left+'px');left+=width;}top+=row.height;}
   wrapper.classList.add('measured');
  };
  const schedule=()=>{if(!frame)frame=requestAnimationFrame(measure);};
  const observer=new ResizeObserver(schedule);observer.observe(wrapper);
  const table=wrapper.querySelector('table');if(table)observer.observe(table);
  document.fonts.ready.then(schedule);measure();
 }
}
