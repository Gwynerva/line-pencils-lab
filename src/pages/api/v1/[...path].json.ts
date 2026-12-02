import {tagAliases} from '../../../lib/tags.mjs';
import {readCatalog} from '../../../../scripts/catalog.mjs';
export function getStaticPaths(){const entries=readCatalog();const serial=e=>{const {raw,...rest}=e;return rest;};return [{params:{path:'catalog'},props:{value:{schemaVersion:1,tagAliases,entries:entries.map(serial)}}},...entries.map(e=>({params:{path:`${e.kind}/${e.id}`},props:{value:{schemaVersion:1,...serial(e)}}}))];}
export function GET({props}){return new Response(JSON.stringify(props.value,null,2),{headers:{'Content-Type':'application/json; charset=utf-8','Access-Control-Allow-Origin':'*'}});}
