const fs = require('node:fs');
const path = require('node:path');
// Scale degrees in order from D. A lowercase letter denotes a flat.
const scales = {
  WHITE: 'DEFGABC',
  BLUE: 'DEgGAbC',
  RED: 'DegGAbd',
  GREEN: 'DEFaABC',
  PINK: 'DEFGaBC'
};

const names = 'DeEFgGaAbBCd'; // Chromatic order from D.
const spell = notes => notes.map(n => names[n]).join('');
const interval = (a, b) => (b - a + 12) % 12;

function describe(family) {
  const notes = [...scales[family]].map(name => names.indexOf(name));
  const pairs = notes.filter(n => notes.includes(n + 6)).map(n => [n, n + 6]);
  const stacks = notes.map((_, start) => {
    const stack = notes.map((_, i) => notes[(start + 2 * i) % notes.length]);
    const [a, b, c] = stack;
    const first = stack.findIndex((pitch, i) => stack.slice(0, i).includes((pitch + 6) % 12));
    return {
      triad: spell(stack.slice(0, 3)),
      shape: String(interval(a, b)) + interval(b, c),
      freePrefix: spell(stack.slice(0, first))
    };
  });
  return { family, pairs: pairs.map(spell), freeMaximum: notes.length - pairs.length, stacks };
}

function markdown(rows) {
  const lines = [
    '# Tritones and alternating degrees from D', '',
    'Each row lists a triad, its two intervals in semitones and the longest',
    'tritone-free prefix of the ascending stack. Lowercase letters denote flats.',
    'The free maximum allows any subset. See the [method and proof](README.md).', ''
  ];
  for (const { family, pairs, freeMaximum, stacks } of rows) {
    lines.push('## ' + family, '', 'Pairs: ' + pairs.join(', ') + '. Free maximum: ' + freeMaximum + '.', '',
      '| Triad | Shape | Free prefix | Length |', '|---|---|---|---:|');
    for (const { triad, shape, freePrefix } of stacks) {
      lines.push('| ' + [triad, shape, freePrefix, freePrefix.length].join(' | ') + ' |');
    }
    lines.push('');
  }
  return lines.join('\n');
}

if (require.main === module) {
  const rows = Object.keys(scales).map(describe);
  const dir = path.join(__dirname, '../research/particle-orientation');
  fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(path.join(dir, 'orientation.json'), JSON.stringify(rows, null, 2) + '\n');
  fs.writeFileSync(path.join(dir, 'orientation.md'), markdown(rows));
}

module.exports = { describe };
