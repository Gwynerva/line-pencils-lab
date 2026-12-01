// Preserve a single SVG; semantic CSS colors follow the selected page theme.
function colorRole(color){
 const name=color.toLowerCase();
 if(name==='white')return 'bg';if(name==='black')return 'ink';
 let hex=name.slice(1);if(hex.length===3||hex.length===4)hex=hex.split('').map(x=>x+x).join('');
 const rgb=[0,2,4].map(i=>parseInt(hex.slice(i,i+2),16)/255);
 const max=Math.max(...rgb),min=Math.min(...rgb),chroma=max-min,light=(max+min)/2;
 if(chroma<.12)return light>.98?'bg':light>.65?'surface':light>.35?'muted':'ink';
 let hue=max===rgb[0]?(rgb[1]-rgb[2])/chroma:max===rgb[1]?(rgb[2]-rgb[0])/chroma+2:(rgb[0]-rgb[1])/chroma+4;
 hue=(hue*60+360)%360;
 const role=hue<20||hue>=340?'red':hue<75?'orange':hue<165?'green':hue<205?'cyan':hue<265?'blue':'purple';
 return role+(light>.72?'-soft':'');
}
export function themeSvg(svg){
 return svg.replace(/((?:fill|stroke|color|stop-color|flood-color)\s*[:=]\s*["']?)(#[0-9a-f]{3,8}\b|white\b|black\b)/gi,(_,prefix,color)=>`${prefix}var(--figure-${colorRole(color)})`);
}
