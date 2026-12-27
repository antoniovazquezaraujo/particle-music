const assert = require('node:assert/strict');
const test = require('node:test');
const { describe } = require('./research-orientation.cjs');

test('WHITE has a major and minor triad at every positive cycle distance from BDF', () => {
  const { stacks } = describe('WHITE');
  const start = stacks.findIndex(s => s.triad === 'BDF');
  assert.equal(stacks[start].shape, '33');
  for (const distance of [1, 2, 3]) {
    const pair = [2 * distance, -2 * distance].map(step => stacks[(start + step + 7) % 7]);
    assert.deepEqual(pair.map(s => s.shape).sort(), ['34', '43']);
    for (const { triad } of pair) {
      assert.equal([...triad].filter(n => 'BDF'.includes(n)).length, 3 - distance);
    }
  }
});

test('directed stacking distinguishes the equally distant C and A in WHITE', () => {
  const { stacks } = describe('WHITE');
  assert.deepEqual(stacks.map(s => s.freePrefix), ['DFACEG', 'EGBD', 'FACEG', 'GBD', 'ACEGBD', 'BD', 'CEGBD']);
});

test('RED contains two tritones without a 33, and all four alternatives have a 44', () => {
  for (const family of ['WHITE', 'BLUE', 'RED', 'GREEN', 'PINK']) {
    const { pairs, stacks, freeMaximum } = describe(family);
    const shapes = stacks.map(s => s.shape);
    const containingPair = shapes.filter(shape => Number(shape[0]) + Number(shape[1]) === 6);
    const expected = { WHITE: ['33'], RED: ['24', '42'] };
    assert.deepEqual(containingPair.sort(), expected[family] ?? ['33', '33']);
    assert.equal(shapes.filter(shape => shape === '44').length, family === 'WHITE' ? 0 : 1);
    assert.equal(pairs.length, family === 'WHITE' ? 1 : 2);
    assert.equal(Math.max(...stacks.map(s => s.freePrefix.length)), freeMaximum);
  }
});
