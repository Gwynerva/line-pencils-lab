import test from 'node:test';
import assert from 'node:assert/strict';
import {assertSequenceValue, formatSequenceValue} from '../src/lib/sequence-values.mjs';

test('one-sided certificates remain bounds without inventing an opposite endpoint', () => {
  for (const value of [{n: 21, lower: '54331'}, {n: 21, upper: '99999999999999999999999999'}, {n: 21, lower: '54331', upper: '99999999999999999999999999'}, {n: 17, exact: '8733'}]) assertSequenceValue(value);
  assert.equal(formatSequenceValue('c', {n: 21, lower: '54331'}), 'c(21) ≥ 54331');
  assert.equal(formatSequenceValue('c', {n: 21, upper: '99999999999999999999999999'}), 'c(21) ≤ 99999999999999999999999999');
  assert.equal(formatSequenceValue('c', {n: 21, lower: '54331', upper: '60000'}), '54331 ≤ c(21) ≤ 60000');
  assert.equal(formatSequenceValue('b', {n: 17, exact: '8733'}), '8733');
});

test('ambiguous, missing, numeric and reversed sequence bounds reject publication', () => {
  for (const value of [{}, {exact: '4', lower: '3'}, {exact: '4', upper: '5'}, {lower: 54331}, {lower: '5', upper: '4'}, {lower: '-1'}, {upper: 'NaN'}]) assert.throws(() => assertSequenceValue(value));
});
