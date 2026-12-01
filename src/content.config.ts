import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';
const common = { id: z.string(), title: z.string(), description: z.string(), created: z.coerce.date(), updated: z.coerce.date() };
export const collections = {
 research: defineCollection({loader:glob({pattern:'**/*.md',base:'./src/content/research'}),schema:z.object({...common,type:z.enum(['theorem','lemma','conjecture','algorithm','observation','obstruction']),level:z.enum(['fundamental','ordinary','auxiliary']),sequences:z.array(z.enum(['b','c','d'])),tags:z.array(z.string())})}),
 sequences: defineCollection({loader:glob({pattern:'**/*.md',base:'./src/content/sequences'}),schema:z.object({...common,id:z.enum(['b','c','d']),values:z.array(z.union([z.object({n:z.number().int().nonnegative(),exact:z.string()}),z.object({n:z.number().int().nonnegative(),lower:z.string(),upper:z.string()})])).default([])})}),
 sources: defineCollection({loader:glob({pattern:'**/*.md',base:'./src/content/sources'}),schema:z.object({...common,url:z.string().optional(),locator:z.string(),authors:z.union([z.string(),z.array(z.string())]).optional()})})
};
