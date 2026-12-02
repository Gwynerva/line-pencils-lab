import assert from 'node:assert/strict';

export function assertSequenceValue(value, label = 'sequence') {
  const exact = value.exact !== undefined;
  const lower = value.lower !== undefined;
  const upper = value.upper !== undefined;
  assert(exact ? !lower && !upper : lower || upper, `${label}: exact/bound distinction`);
  for (const key of ['exact', 'lower', 'upper']) {
    if (value[key] !== undefined) assert(typeof value[key] === 'string' && /^\d+$/.test(value[key]), `${label}: ${key} must be a decimal string`);
  }
  if (lower && upper) assert(BigInt(value.lower) <= BigInt(value.upper), `${label}: reversed bounds`);
}

export function formatSequenceValue(sequence, value) {
  const name = `${sequence}(${value.n})`;
  if (value.exact !== undefined) return value.exact;
  if (value.lower !== undefined && value.upper !== undefined) return `${value.lower} ≤ ${name} ≤ ${value.upper}`;
  return value.lower !== undefined ? `${name} ≥ ${value.lower}` : `${name} ≤ ${value.upper}`;
}
