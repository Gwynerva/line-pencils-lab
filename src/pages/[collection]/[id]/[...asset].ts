import fs from 'node:fs';
import {readEntries,moduleAssets} from '../../../../scripts/catalog.mjs';
export function getStaticPaths(){return readEntries().flatMap(entry=>moduleAssets(entry.kind,entry.id).map(asset=>({params:{collection:entry.kind,id:entry.id,asset:asset.path},props:{file:asset.file}})));}
export function GET({props}){const ext=props.file.split('.').pop().toLowerCase();const types={json:'application/json',md:'text/markdown',txt:'text/plain',py:'text/plain',csv:'text/csv',svg:'image/svg+xml',html:'text/html',css:'text/css',js:'text/javascript'};return new Response(new Uint8Array(fs.readFileSync(props.file)),{headers:types[ext]?{'Content-Type':`${types[ext]}; charset=utf-8`}:{}});}
