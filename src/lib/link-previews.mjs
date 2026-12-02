/** One local, noninteractive preview; real anchors remain normal links. */
export function activateLinkPreviews(){
 const selector='.prose a[data-link-title]';
 if(!document.querySelector(selector))return;
 const card=document.createElement('div');card.className='link-preview';card.id='link-preview';card.role='tooltip';card.hidden=true;
 const type=document.createElement('div');type.className='link-preview-type';
 const title=document.createElement('div');title.className='link-preview-title';
 const description=document.createElement('p');description.className='link-preview-description';
 card.append(type,title,description);document.body.append(card);
 let active=null,timer,closing,positionFrame=0;
 const linkFrom=target=>target instanceof Element?target.closest(selector):null;
 function position(){
  if(!active||card.hidden)return;
  const rect=active.getBoundingClientRect(),width=document.documentElement.clientWidth,height=window.innerHeight,gap=10;
  if(rect.bottom<0||rect.top>height){hide();return;}
  card.style.left=`${Math.max(12,Math.min(rect.left,width-card.offsetWidth-12))}px`;
  const above=rect.top-card.offsetHeight-gap;
  card.style.top=`${Math.max(12,Math.min(rect.bottom+gap+card.offsetHeight>height-12&&above>=12?above:rect.bottom+gap,height-card.offsetHeight-12))}px`;
 }
 function hide(){clearTimeout(timer);clearTimeout(closing);if(active){const ids=(active.getAttribute('aria-describedby')??'').split(' ').filter(id=>id&&id!==card.id);if(ids.length)active.setAttribute('aria-describedby',ids.join(' '));else active.removeAttribute('aria-describedby');}card.hidden=true;active=null;}
 function show(link,delay){
  clearTimeout(closing);if(active===link&&!card.hidden)return;
  hide();active=link;
  timer=setTimeout(()=>{
   if(active!==link||!link.isConnected)return;
   type.replaceChildren();const icon=link.querySelector('svg')?.cloneNode(true);if(icon)type.append(icon);type.append(document.createTextNode(link.dataset.linkType??''));
   title.textContent=link.dataset.linkTitle;description.textContent=link.dataset.linkDescription;
   card.hidden=false;link.setAttribute('aria-describedby',[link.getAttribute('aria-describedby'),card.id].filter(Boolean).join(' '));position();
  },delay);
 }
 function scheduleHide(){clearTimeout(timer);clearTimeout(closing);closing=setTimeout(()=>{if(!card.matches(':hover')&&active!==document.activeElement)hide();},140);}
 document.addEventListener('pointerover',event=>{if(event.pointerType==='touch')return;const link=linkFrom(event.target);if(link&&!link.contains(event.relatedTarget))show(link,260);});
 document.addEventListener('pointerout',event=>{const link=linkFrom(event.target);if(!link||link.contains(event.relatedTarget))return;if(card.contains(event.relatedTarget))return;scheduleHide();});
 document.addEventListener('focusin',event=>{const link=linkFrom(event.target);if(link)show(link,120);});
 document.addEventListener('focusout',event=>{if(linkFrom(event.target)){scheduleHide();}});
 card.addEventListener('pointerenter',()=>clearTimeout(closing));card.addEventListener('pointerleave',scheduleHide);
 document.addEventListener('keydown',event=>{if(event.key==='Escape'&&active){hide();}});
 document.addEventListener('click',event=>{if(linkFrom(event.target))hide();});
 const schedulePosition=()=>{if(!positionFrame)positionFrame=requestAnimationFrame(()=>{positionFrame=0;position();});};
 window.addEventListener('resize',schedulePosition);document.addEventListener('scroll',schedulePosition,{capture:true,passive:true});
}
