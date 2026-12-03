import {mediaType} from '../../../../scripts/media.mjs';
import fs from 'node:fs';
import path from 'node:path';
import {readEntries} from '../../../../scripts/catalog.mjs';
export function getStaticPaths(){return readEntries().flatMap(entry=>entry.assets.map(asset=>({params:{collection:entry.kind,id:entry.id,asset:asset.path},props:{file:path.join('src/content',entry.kind,entry.id,asset.path)}})));}
export function GET({props}){const ext=props.file.split('.').pop().toLowerCase();const types={json:'application/json',md:'text/markdown',txt:'text/plain',py:'text/plain',csv:'text/csv',svg:'image/svg+xml',html:'text/html',css:'text/css',js:'text/javascript'};const bytes=fs.readFileSync(props.file);const mime=mediaType(bytes)??types[ext];return new Response(new Uint8Array(bytes),{headers:mime?{'Content-Type':`${mime}${mime.startsWith('text/')||mime==='application/json'?'; charset=utf-8':''}`,'X-Content-Type-Options':'nosniff'}:{}});}
