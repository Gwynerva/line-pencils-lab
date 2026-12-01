import { defineConfig } from 'astro/config';
import {unified} from '@astrojs/markdown-remark';
import math from 'remark-math';
import diagrams from './scripts/diagrams.mjs';
import katex from 'rehype-katex';
import wiki from './scripts/wiki.mjs';
import searchMath from './scripts/search-math.mjs';
export default defineConfig({ site: 'https://gwynerva.github.io', base: '/line-pencils-lab', output: 'static', compressHTML: true, markdown: {processor:unified({remarkPlugins: [math, wiki, diagrams], rehypePlugins: [[katex, {throwOnError: true, strict: 'error', output: 'htmlAndMathml'}], searchMath]}), shikiConfig: {theme: 'github-dark'} } });
