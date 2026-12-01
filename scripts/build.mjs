import {spawnSync} from 'node:child_process';
for(const [file,args] of [['node_modules/astro/astro.js',['build']],['node_modules/pagefind/lib/runner/bin.cjs',['--site','dist']]]){
 const result=spawnSync(process.execPath,[file,...args],{stdio:'inherit',env:{...process.env,ASTRO_TELEMETRY_DISABLED:'1'}});
 if(result.status!==0)process.exit(result.status??1);
}
