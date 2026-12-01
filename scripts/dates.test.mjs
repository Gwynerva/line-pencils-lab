import test from 'node:test';
import assert from 'node:assert/strict';
import {readableDate,absoluteDate,dateKey} from '../src/lib/dates.mjs';
const now=new Date(2026,11,2,12);
test('recent calendar dates use natural English, with a strict one-week boundary',()=>{
assert.equal(readableDate('2026-12-02',now),'today');assert.equal(readableDate('2026-12-01',now),'yesterday');assert.equal(readableDate('2026-11-29',now),'3 days ago');assert.equal(readableDate('2026-11-26',now),'6 days ago');assert.equal(readableDate('2026-11-25',now),'November 25, 2026');
});
test('older and future dates retain full month names; ISO values are untouched',()=>{
assert.equal(readableDate('2026-12-03',now),'December 3, 2026');assert.equal(absoluteDate('2026-01-03'),'January 3, 2026');assert.equal(dateKey('2026-12-02'),'2026-12-02');
});
