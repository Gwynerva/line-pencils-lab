import { defineConfig } from 'astro/config';
import math from 'remark-math';
import katex from 'rehype-katex';
import wiki from './scripts/wiki.mjs';
import searchMath from './scripts/search-math.mjs';
export default defineConfig({ site: 'https://gwynerva.github.io', base: '/line-pencils-lab', output: 'static', markdown: { remarkPlugins: [math, wiki], rehypePlugins: [[katex, {throwOnError: true, strict: 'error', output: 'htmlAndMathml'}], searchMath], shikiConfig: {theme: 'github-dark'} } });
