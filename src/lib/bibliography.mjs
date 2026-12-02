// Bibliographic names describe a cited work, independently of Lab participation.
export function sourceAuthors(authors,id='source'){
 if(authors===undefined)return [];
 if(!Array.isArray(authors)||authors.some(name=>typeof name!=='string'||!name.trim()||name!==name.trim()))throw new Error(`${id}: source authors must be an array of nonempty names without surrounding whitespace`);
 return [...authors];
}
