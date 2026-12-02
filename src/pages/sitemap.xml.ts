import {readEntries} from '../../scripts/catalog.mjs';
import {siteOrigin,base,collections} from '../lib/site.mjs';
export function GET(){
 const urls=[base+'/',...collections.map(kind=>base+'/'+kind+'/'),base+'/search/',base+'/access/',...readEntries().map(e=>e.url)];
 return new Response('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+urls.map(url=>'<url><loc>'+siteOrigin+url+'</loc></url>').join('')+'</urlset>',{headers:{'Content-Type':'application/xml; charset=utf-8'}});
}
