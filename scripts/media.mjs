import fs from 'node:fs';
import path from 'node:path';
export function mediaType(bytes){
 if(bytes.subarray(0,8).equals(Buffer.from([137,80,78,71,13,10,26,10])))return 'image/png';
 if(bytes[0]===255&&bytes[1]===216&&bytes[2]===255)return 'image/jpeg';
 if(/^GIF8[79]a/.test(bytes.toString('ascii',0,6)))return 'image/gif';
 if(bytes.toString('ascii',0,4)==='RIFF'&&bytes.toString('ascii',8,12)==='WEBP')return 'image/webp';
 if(bytes.toString('ascii',4,8)==='ftyp'){const brands=bytes.toString('ascii',8,64);if(/avif|avis/.test(brands))return 'image/avif';if(/isom|iso[2-9]|mp4[12]|avc1|M4V /.test(brands))return 'video/mp4';}
 if(bytes.subarray(0,4).equals(Buffer.from([26,69,223,163]))&&bytes.subarray(0,4096).includes(Buffer.from('webm')))return 'video/webm';
 if(bytes.toString('ascii',0,4)==='OggS')return 'video/ogg';
 if(bytes.toString('ascii',0,2)==='BM')return 'image/bmp';
 if(bytes.subarray(0,4).equals(Buffer.from([0,0,1,0])))return 'image/x-icon';
 const text=bytes.toString('utf8');if(/^\s*(?:<\?xml[^>]*>\s*)?<svg[\s>]/i.test(text)&&!/<script\b|\son[a-z]+\s*=|(?:href\s*=\s*["']\s*(?!#)|javascript:|<foreignObject)/i.test(text))return 'image/svg+xml';
 return null;
}
export function resolveAvatar(avatar,kind,id,assets,root){
 if(!avatar)return undefined;if(kind!=='contributors'||typeof avatar!=='object')throw new Error(`${id}: avatar belongs to a contributor`);
 function resolve(relative,imageOnly=false){
  if(typeof relative!=='string'||relative.includes('\\')||relative.startsWith('/')||relative.split('/').some(s=>!s||s==='.'||s==='..')||/[?#:%]/.test(relative))throw new Error(`${id}: unsafe avatar path`);
  const asset=assets.find(a=>a.path===relative);if(!asset)throw new Error(`${id}: missing avatar file`);
  const type=mediaType(fs.readFileSync(path.join(root,'src/content',kind,id,relative)));if(!type||(imageOnly&&!type.startsWith('image/')))throw new Error(`${id}: unsupported avatar media`);
  return {path:relative,url:asset.url,type};
 }
 const media=resolve(avatar.path);if(avatar.type&&avatar.type!==media.type)throw new Error(`${id}: avatar MIME mismatch`);
 return {...media,...(avatar.poster?{poster:resolve(avatar.poster,true)}:{})};
}
const avatarPalettes=[['#153e56','#376e8b'],['#33234f','#75609c'],['#4d233c','#9c4a71'],['#163e36','#347867'],['#54301e','#986035'],['#283159','#546bad'],['#48273e','#865576'],['#263d30','#58744c']];
export function avatarGradient(id){let hash=2166136261;for(const c of String(id)){hash^=c.codePointAt(0);hash=Math.imul(hash,16777619);}return [...avatarPalettes[(hash>>>0)%avatarPalettes.length]];}
// Retained for consumers of the original deterministic-color helper.
export const avatarPattern=avatarGradient;
export function avatarInitials(name,id='?'){
 const words=String(name??'').normalize('NFC').trim().split(/\s+/u).filter(Boolean);
 const graphemes=text=>Array.from(new Intl.Segmenter('en',{granularity:'grapheme'}).segment(text),part=>part.segment);
 const letters=words.length>1?words.slice(0,2).map(word=>graphemes(word)[0]):graphemes(words[0]??String(id)).slice(0,2);
 return letters.join('').toLocaleUpperCase('en');
}
