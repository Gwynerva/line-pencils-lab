// Publication guards for repository-authored content, not a sanitizer for
// arbitrary untrusted HTML. SVG assets must be self-contained and non-active.
export function isSafeSvg(svg){
 if(!/^\s*(?:<\?xml[^>]*>\s*)?<svg[\s>]/i.test(svg))return false;
 if(/<!DOCTYPE|<!ENTITY|<\s*(?:[\w.-]+:)?(?:script|foreignObject|iframe|object|embed|link|meta|animate\w*|set)\b|\son[a-z]+\s*=|javascript\s*:|@import|expression\s*\(/i.test(svg))return false;
 for(const match of svg.matchAll(/\b(?:[\w.-]+:)?(?:href|src)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))/gi))if(!/^#[\w:.-]+$/.test(match[1]??match[2]??match[3]))return false;
 for(const match of svg.matchAll(/url\s*\(\s*([^)]*)\)/gi))if(!/^#[\w:.-]+$/.test(match[1].trim().replace(/^(["'])(.*)\1$/,'$2')))return false;
 // CSS escapes can conceal imports or resource URLs; they have no role in the
 // simple, theme-aware artwork accepted by this repository.
 if(/<style\b[^>]*>[\s\S]*?\\[\s\S]*?<\/style>|\bstyle\s*=\s*["'][^"']*\\/i.test(svg))return false;
 return true;
}
export function assertSafeSvg(svg,label='SVG'){
 if(!isSafeSvg(svg))throw new Error(`${label}: unsafe or externally dependent SVG`);
}
export function assertHttpUrl(value,label='URL'){
 let url;try{url=new URL(value);}catch{throw new Error(`${label}: invalid external URL`);}
 if(typeof value!=='string'||value!==value.trim()||!['https:','http:'].includes(url.protocol)||url.username||url.password)throw new Error(`${label}: external URL must use HTTP(S) without credentials`);
}
