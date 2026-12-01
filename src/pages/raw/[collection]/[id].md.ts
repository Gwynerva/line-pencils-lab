import {readEntries} from '../../../../scripts/catalog.mjs';
export function getStaticPaths(){return readEntries().map(e=>({params:{collection:e.kind,id:e.id},props:{raw:e.raw}}));}
export function GET({props}){return new Response(props.raw,{headers:{'Content-Type':'text/markdown; charset=utf-8'}});}
