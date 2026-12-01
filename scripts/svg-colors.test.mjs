import test from 'node:test';
import assert from 'node:assert/strict';
import {themeSvg} from './svg-colors.mjs';
test('one SVG maps literal paint to inherited theme colors without altering identifiers',()=>{
 const result=themeSvg('<svg><style>rect{fill:#f0f5f8;stroke:#146b80}</style><path id="abc" fill="url(#abc)"/><text fill="black">x</text></svg>');
 assert(result.includes('fill:var(--figure-surface)'));
 assert(result.includes('stroke:var(--figure-cyan)'));
 assert(result.includes('fill="url(#abc)"'));
 assert(result.includes('fill="var(--figure-ink)"'));
 assert.equal((result.match(/<svg>/g)??[]).length,1);
});
