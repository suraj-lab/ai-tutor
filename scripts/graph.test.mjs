import { test } from 'node:test';
import assert from 'node:assert/strict';
import { parse, add, deps } from './graph.mjs';

const row = (over = {}) => ({
  id: 'a',
  claim: 'a claim',
  premises: [],
  module: 'M',
  topic: 'T',
  source: 'lecture 1.1',
  ...over,
});

test('parse accepts a valid file and skips blanks/comments', () => {
  const rows = parse(['# comment', '', JSON.stringify(row()), JSON.stringify(row({ id: 'b' }))].join('\n'));
  assert.equal(rows.length, 2);
});

test('parse rejects duplicate ids, bad slugs and missing fields', () => {
  assert.throws(() => parse([row(), row()].map((r) => JSON.stringify(r)).join('\n')), /duplicate/);
  assert.throws(() => parse(JSON.stringify(row({ id: 'Not A Slug' }))), /bad id/);
  assert.throws(() => parse(JSON.stringify({ ...row(), source: undefined })), /missing "source"/);
  assert.throws(() => parse('{oops'), /not JSON/);
});

test('add refuses an unknown premise', () => {
  assert.throws(() => add([], row({ premises: ['ghost'] })), /unknown premise/);
  assert.equal(add([], row({ premises: [] })).length, 1);
});

test('deps returns the closure prerequisites-first', () => {
  const rows = add(add([], row({ id: 'root' })), row({ id: 'mid', premises: ['root'] }));
  const all = add(rows, row({ id: 'goal', premises: ['mid'] }));
  assert.deepEqual(deps(all, 'goal').map((r) => r.id), ['root', 'mid', 'goal']);
});

test('deps throws on a cycle rather than returning a partial order', () => {
  // add() cannot build a cycle (a new row's premises must already exist), so
  // this is the hand-edited-file case.
  const rows = parse(
    [row({ id: 'x', premises: ['y'] }), row({ id: 'y', premises: ['x'] })]
      .map((r) => JSON.stringify(r))
      .join('\n'),
  );
  assert.throws(() => deps(rows, 'x'), /cycle/);
});

test('deps rejects an unknown id', () => {
  assert.throws(() => deps(parse(JSON.stringify(row())), 'nope'), /unknown id/);
});
