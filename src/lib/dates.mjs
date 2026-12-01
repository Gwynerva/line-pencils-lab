const fullDate=new Intl.DateTimeFormat('en-US',{year:'numeric',month:'long',day:'numeric',timeZone:'UTC'});
const relativeDate=new Intl.RelativeTimeFormat('en',{numeric:'auto'});
export function dateKey(value){return new Date(value).toISOString().slice(0,10);}
export function absoluteDate(value){return fullDate.format(new Date(`${dateKey(value)}T00:00:00Z`));}
export function readableDate(value,now=new Date()){
 const key=dateKey(value);
 const currentDay=Date.UTC(now.getFullYear(),now.getMonth(),now.getDate());
 const difference=Math.round((currentDay-Date.parse(`${key}T00:00:00Z`))/86400000);
 return difference>=0&&difference<7?relativeDate.format(-difference,'day'):absoluteDate(value);
}
