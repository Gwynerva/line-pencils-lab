import {defineCollection} from 'astro:content';
import {z} from 'astro/zod';
import { glob } from 'astro/loaders';
const common = { id: z.string(), title: z.string(), seoTitle:z.string().optional(), description: z.string(), created: z.coerce.date(), updated: z.coerce.date(),issued:z.coerce.date().optional(),credits:z.array(z.object({id:z.string(),role:z.enum(['author','contributor']),scope:z.enum(['work','presentation'])})).default([]) };
export const collections = {
 research: defineCollection({loader:glob({pattern:'*/index.md',base:'./src/content/research'}),schema:z.object({...common,type:z.enum(['theorem','lemma','conjecture','algorithm','observation','obstruction']),level:z.enum(['fundamental','ordinary','auxiliary']),sequences:z.array(z.enum(['b','c','d'])),tags:z.array(z.string())})}),
 sequences: defineCollection({loader:glob({pattern:'*/index.md',base:'./src/content/sequences'}),schema:z.object({...common,id:z.enum(['b','c','d']),values:z.array(z.union([z.object({n:z.number().int().nonnegative(),exact:z.string()}).strict(),z.object({n:z.number().int().nonnegative(),lower:z.string().optional(),upper:z.string().optional()}).strict().refine(value=>value.lower!==undefined||value.upper!==undefined)])).default([])})}),
 sources: defineCollection({loader:glob({pattern:'*/index.md',base:'./src/content/sources'}),schema:z.object({...common,authors:z.array(z.string().min(1).refine(name=>name===name.trim()&&name.length>0)).default([]),sourceType:z.enum(['website','article','book','other']),url:z.string().optional(),locator:z.string()})}),
 contributors: defineCollection({loader:glob({pattern:'*/index.md',base:'./src/content/contributors'}),schema:z.object({...common,avatar:z.object({path:z.string(),type:z.string().optional(),poster:z.string().optional()}).optional(),authorType:z.enum(['person','ai','organization']),url:z.string().url().optional(),orcid:z.string().regex(/^\d{4}-\d{4}-\d{4}-\d{3}[\dX]$/).optional()})})
};
