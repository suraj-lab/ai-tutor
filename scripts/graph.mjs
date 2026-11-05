#!/usr/bin/env node
// Dependency structure for taught propositions.
//
// Structure only: id, claim, premises, module, topic, source. Status (taught,
// practised, shaky) deliberately lives in the Obsidian notes' 00 Progress.md —
// one record per fact, not two that disagree. See graph/README.md.
import { readFileSync, appendFileSync, existsSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const DEFAULT_FILE = resolve(
  dirname(fileURLToPath(import.meta.url)),
  '..',
  'graph',
  'propositions.jsonl',
);

const REQUIRED = ['id', 'claim', 'premises', 'module', 'topic', 'source'];
const SLUG = /^[a-z0-9][a-z0-9_-]*$/;

export function parse(text) {
  const rows = [];
  const ids = new Set();
  text.split('\n').forEach((line, i) => {
    if (!line.trim() || line.startsWith('#')) return;
    let row;
    try {
      row = JSON.parse(line);
    } catch {
      throw new Error(`line ${i + 1}: not JSON`);
    }
    for (const k of REQUIRED) if (!(k in row)) throw new Error(`line ${i + 1}: missing "${k}"`);
    if (!SLUG.test(row.id)) throw new Error(`line ${i + 1}: bad id "${row.id}"`);
    if (!Array.isArray(row.premises)) throw new Error(`line ${i + 1}: premises must be an array`);
    if (ids.has(row.id)) throw new Error(`line ${i + 1}: duplicate id "${row.id}"`);
    ids.add(row.id);
    rows.push(row);
  });
  return rows;
}

// Re-parses the whole set so every rule above applies to the new row too.
export function add(rows, row) {
  const next = parse([...rows, row].map((r) => JSON.stringify(r)).join('\n'));
  for (const p of row.premises) {
    if (!next.some((r) => r.id === p)) throw new Error(`unknown premise "${p}"`);
  }
  return rows.concat([row]);
}

// Dependency closure, prerequisites first. Throws on a cycle rather than
// returning a partial order that would silently teach a fact before its ground.
export function deps(rows, id) {
  const byId = new Map(rows.map((r) => [r.id, r]));
  const state = new Map();
  const out = [];
  const visit = (cur, path) => {
    if (state.get(cur) === 'done') return;
    if (state.get(cur) === 'open') throw new Error(`cycle: ${[...path, cur].join(' -> ')}`);
    const row = byId.get(cur);
    if (!row) throw new Error(`unknown id "${cur}"`);
    state.set(cur, 'open');
    for (const p of row.premises) visit(p, [...path, cur]);
    state.set(cur, 'done');
    out.push(row);
  };
  visit(id, []);
  return out;
}

function usage() {
  console.error(`usage:
  graph.mjs add '<json>'      append a proposition (or '-' for stdin)
  graph.mjs list [--module M] [--topic T] [--roots]
  graph.mjs deps <id>         closure, prerequisites first`);
  return 2;
}

function main(argv) {
  const [cmd, ...rest] = argv;
  const file = process.env.GRAPH_FILE || DEFAULT_FILE;
  const rows = parse(existsSync(file) ? readFileSync(file, 'utf8') : '');

  if (cmd === 'add') {
    const raw = !rest[0] || rest[0] === '-' ? readFileSync(0, 'utf8') : rest[0];
    const next = add(rows, JSON.parse(raw));
    appendFileSync(file, JSON.stringify(next[next.length - 1]) + '\n');
    console.log(`added ${next[next.length - 1].id}`);
    return 0;
  }

  if (cmd === 'list') {
    const flag = (name) => {
      const i = rest.indexOf(name);
      return i === -1 ? null : rest[i + 1];
    };
    const mod = flag('--module');
    const topic = flag('--topic');
    const hits = rows.filter(
      (r) =>
        (!mod || r.module === mod) &&
        (!topic || r.topic.includes(topic)) &&
        (!rest.includes('--roots') || r.premises.length === 0),
    );
    for (const r of hits) console.log(`${r.id}  ${r.claim}\n  ${r.topic} · ${r.source}`);
    console.log(`${hits.length} of ${rows.length}`);
    return 0;
  }

  if (cmd === 'deps') {
    if (!rest[0]) return usage();
    for (const r of deps(rows, rest[0])) console.log(`${r.id}  ${r.claim}`);
    return 0;
  }

  return usage();
}

const isMain = process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url);
if (isMain) {
  try {
    process.exit(main(process.argv.slice(2)));
  } catch (e) {
    console.error(e.message);
    process.exit(1);
  }
}
