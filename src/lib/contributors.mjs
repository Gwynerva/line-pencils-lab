export const authorTypes=['person','ai','organization'];
export const creditRoles=['author','contributor'];
export const creditScopes=['work','presentation'];
export const authorTypeLabel=type=>({person:'Person',ai:'AI system',organization:'Organization'}[type]);
export function creditLabel(role,scope='work',kind='research'){
 if(scope==='presentation')return {author:'Lab text author',contributor:'Lab contributor'}[role];
 return {author:'Author',contributor:'Contributor'}[role];
}
export function resolveCredits(entry,entries,authorsById){
 const seen=new Set();
 return (entry.credits??[]).map(ref=>{
  const {id,role,scope}=ref;
  if(!creditRoles.includes(role)||!creditScopes.includes(scope))throw new Error(`${entry.id}: invalid credit role or scope`);
  const key=`${id}:${role}:${scope}`;
  if(seen.has(key))throw new Error(`${entry.id}: duplicate credit ${key}`);seen.add(key);
  const author=authorsById?authorsById.get(id):entries.find(e=>e.kind==='contributors'&&e.id===id);
  if(!author||!authorTypes.includes(author.authorType))throw new Error(`${entry.id}: unknown author profile ${id}`);
  return {id,...(author.avatar?{avatar:author.avatar}:{}),name:author.title,authorType:author.authorType,role,scope,url:author.url,...(author.externalUrl?{externalUrl:author.externalUrl}:{}),...(author.orcid?{orcid:author.orcid}:{})};
 });
}
