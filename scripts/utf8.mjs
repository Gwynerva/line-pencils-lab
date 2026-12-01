import fs from 'node:fs';
import path from 'node:path';
const textTypes=new Set(['.md','.txt','.json','.jsonl','.csv','.tsv','.py','.js','.mjs','.ts','.astro','.css','.html','.svg','.xml','.yml','.yaml','.tex','.sh','.toml','.bib']);
const binaryTypes=new Set(['.zip','.gz','.bz2','.xz','.7z','.pdf','.png','.jpg','.jpeg','.gif','.webp','.avif','.ico','.woff','.woff2','.ttf','.otf','.wasm','.mp3','.mp4','.webm','.ogg','.npy','.parquet']);
export function checkUtf8(root,{moduleFiles=false}={}){
 let count=0;
 function walk(dir){for(const item of fs.readdirSync(dir,{withFileTypes:true})){
  if(item.name.startsWith('.')||item.name==='__pycache__')continue;
  const file=path.join(dir,item.name);
  if(item.isDirectory())walk(file);
  else if((moduleFiles&&!binaryTypes.has(path.extname(file).toLowerCase()))||textTypes.has(path.extname(file).toLowerCase())||/^(?:LICENSE|NOTICE|COPYING)$/.test(item.name)){
   let text;try{text=new TextDecoder('utf-8',{fatal:true}).decode(fs.readFileSync(file));}catch{throw new Error(`Invalid UTF-8: ${file}`);}
   if(text.includes('\uFFFD'))throw new Error(`Unicode replacement character: ${file}`);
   count++;
  }
 }}
 if(fs.existsSync(root))walk(root);return count;
}
