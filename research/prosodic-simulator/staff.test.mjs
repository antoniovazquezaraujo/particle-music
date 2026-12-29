import test from 'node:test';
import assert from 'node:assert/strict';
import {readScore, writeScore} from './staff.mjs';

const example = '(c4)Ma(d4)ña(c4)na (e4)vie(d4)ne (e4)Ma(g4)rí(e4)a(c4)';

test('one target per syllable plus a distinct ending', () => {
  const score = readScore(example);
  assert.deepEqual(score.cells.map(c=>c.text), ['Ma-', 'ña-', 'na', 'vie-', 'ne', 'Ma-', 'rí-', 'a']);
  assert.deepEqual(score.cells.map(c=>c.midi), [60,62,60,64,62,64,67,64]);
  assert.equal(score.final,60);
  assert.equal(writeScore(score),example);
});

test('moving an individual syllable preserves its neighbours, spaces and punctuation', () => {
  const score = readScore('(c4)¿Ho(g4)la?');
  score.cells[1].midi -= 1;
  score.final = 48;
  assert.equal(writeScore(score),'(c4)¿Ho(gb4)la?(c3)');
  score.final = null;
  assert.equal(writeScore(score),'(c4)¿Ho(gb4)la?');
});

test('unmarked openings, trailing notes, empty drafts and long fragments', () => {
  for (const phrase of ['Hola', '¿Vienes?(e4)', 'Me (c3)gus(d3)ta', '(c4)Mañana vi(e4)ene Ma(g5)ría', '']) {
    assert.equal(writeScore(readScore(phrase)),phrase);
  }
  const score = readScore('(c4)Ho(d4)la');
  score.cells.splice(1,0,{midi:60,text:''});
  assert.equal(writeScore(score),'(c4)Ho(d4)la');
});

test('accidentals, range boundaries and invalid marks', () => {
  assert.deepEqual(readScore('(C2)Un(F#4)do(Bb4)si(C6)').cells.map(c=>c.midi),[36,66,70]);
  for(const phrase of ['(c7)voz','(g)voz','(c4)(d4)voz','(d4','(d3)hola(g3)(e4)']){
    assert.equal(readScore(phrase),null);
  }
});
