// The text box remains the score sent to Praat. A trailing hyphen joins
// neighbouring cells in the editor only, never in the spoken words.
const names = ['c','db','d','eb','e','f','gb','g','ab','a','bb','b'];
const low = 36, high = 84, rowHeight = 28;
const clamp = n => Math.max(low, Math.min(high, n));
const mark = n => '(' + names[n % 12] + (Math.floor(n / 12) - 1) + ')';

export function readScore(text) {
  const pattern = /\(([a-g])([#♯b♭]?)(\d)\)/gi;
  const matches = [...text.matchAll(pattern)];
  if (/[()]/.test(text.replace(pattern, ''))) return null;
  const cells = [];
  let final = null;
  let joinPrevious = false;
  let prefix = text.slice(0, matches[0]?.index ?? text.length);
  for (const [i, match] of matches.entries()) {
    const [, name, accidental, octave] = match;
    const shift = !accidental ? 0 : '#♯'.includes(accidental) ? 1 : -1;
    const midi = 12 * (+octave + 1) + names.indexOf(name.toLowerCase()) + shift;
    if (clamp(midi) !== midi) return null;
    const next = matches[i + 1];
    const part = text.slice(match.index + match[0].length, next?.index ?? text.length);
    if (!/[\p{L}\p{N}]/u.test(part)) {
      if (next) return null;
      final = midi;
      if (cells.length) cells.at(-1).text += part.trim();
      else prefix += part;
    } else {
      if (joinPrevious && !/^\s/.test(part)) cells.at(-1).text += '-';
      cells.push({midi, text:part.trim()});
      joinPrevious = !/\s$/.test(part);
    }
  }
  return {prefix, cells, final};
}

export function writeScore({prefix, cells, final}) {
  let text = prefix;
  let separator = '';
  for (const cell of cells) {
    const value = cell.text.trim();
    if (!value || value === '-') continue;
    text += separator + mark(cell.midi) + value.replace(/-$/, '');
    separator = value.endsWith('-') ? '' : ' ';
  }
  return text + (final === null ? '' : mark(final));
}

export function mountStaff(phrase, note, update) {
  const get = id => document.getElementById(id);
  const viewport = get('staff');
  const board = get('board');
  const labels = get('pitchNames');
  let score, selected, columns = [];
  const top = midi => (high - midi) * rowHeight;
  const label = midi => note(midi) + ' · ' + mark(midi).slice(1,-1);
  board.style.setProperty('--step', rowHeight + 'px');
  board.style.height = top(low - 1) + 'px';
  for (let midi = high; midi >= low; midi--) {
    const line = document.createElement('div');
    line.textContent = note(midi);
    if (midi % 12 === 0) line.className = 'tonic';
    labels.append(line);
  }

  function publish() {
    phrase.value = writeScore(score);
    get('clearFinal').disabled = score.final === null;
    update();
  }

  function position(col, midi) {
    const control = col.firstElementChild;
    control.style.top = top(midi) + 'px';
    control.setAttribute('aria-label', col.title + ' · ' + label(midi));
    control.title = label(midi);
  }

  function focusColumn(index) {
    const control = columns[index].firstElementChild;
    control.focus({preventScroll:true});
    control.scrollIntoView({block:'nearest',inline:'nearest'});
    control.select?.();
  }

  function move(column, midi) {
    if (column.final) {
      score.final = midi;
      column.firstElementChild.textContent = 'Fin';
    } else {
      column.cell.midi = midi;
    }
    position(column, midi);
    publish();
  }

  function select(index) {
    selected = index;
    columns.forEach((column, i) => column.classList.toggle('selected', i === index));
    get('removeCell').disabled = index >= score.cells.length;
  }

  function makeColumn(cell, index, final = false) {
    const col = document.createElement('div');
    col.className = 'staffColumn';
    col.title = final ? 'Final' : 'Sílaba ' + (index + 1);
    col.cell = cell;
    col.final = final;
    const field = document.createElement(final ? 'button' : 'input');
    if (final) {
      col.classList.add('ending');
      field.textContent = score.final === null ? '+ Fin' : 'Fin';
      field.onclick = () => move(col, score.final ?? cell.midi);
    } else {
      field.value = cell.text;
      field.placeholder = '+';
      field.autocomplete = 'off';
      field.spellcheck = false;
      field.maxLength = 160;
      field.oninput = event => {
        event.stopPropagation();
        cell.text = field.value;
        publish();
      };
    }
    field.onfocus = () => select(index);
    col.append(field);
    position(col, cell.midi);
    const rowPitch = event => clamp(high - Math.floor((event.clientY - col.getBoundingClientRect().top) / rowHeight));
    col.onpointermove = event => {
      col.style.setProperty('--hover-top', top(rowPitch(event)) + 'px');
    };
    col.onclick = event => {
      if (event.target !== col) return;
      move(col, rowPitch(event));
      focusColumn(index);
    };
    field.onkeydown = event => {
      if (event.isComposing) return;
      if (['ArrowUp','ArrowDown'].includes(event.key)) {
        const pitch = final ? score.final ?? cell.midi : cell.midi;
        move(col, clamp(pitch + (event.key === 'ArrowUp' ? 1 : -1)));
        field.scrollIntoView({block:'nearest',inline:'nearest'});
      } else if (final) {
        if (event.key !== 'Delete' && event.key !== 'Backspace') return;
        clearFinal();
      } else if (event.key === 'Enter' || event.key === ' ') {
        if (event.shiftKey || index === score.cells.length - 1) insert(index + 1);
        else focusColumn(index + 1);
      } else if (event.key === 'Backspace' && !field.value && score.cells.length > 1) {
        remove(index);
      } else return;
      event.preventDefault();
    };
    return col;
  }

  function paint() {
    columns = score.cells.map((cell, i) => makeColumn(cell, i));
    columns.push(makeColumn({midi:score.final ?? score.cells.at(-1).midi}, columns.length, true));
    board.style.minWidth = "max(100%, " + (62 + columns.length * 74) + "px)";
    board.replaceChildren(labels, ...columns);
    select(selected);
    get('clearFinal').disabled = score.final === null;
  }

  function insert(index) {
    const midi = score.cells[Math.max(0, index - 1)].midi;
    score.cells.splice(index, 0, {midi, text:''});
    paint();
    focusColumn(index);
  }

  function remove(index) {
    if (index >= score.cells.length) return;
    if (score.cells.length === 1) score.cells[0].text = '';
    else score.cells.splice(index, 1);
    paint();
    publish();
    focusColumn(Math.max(0, index - 1));
  }

  function clearFinal() {
    score.final = null;
    paint();
    publish();
    focusColumn(score.cells.length - 1);
  }

  function load() {
    score = readScore(phrase.value);
    get('staffTools').hidden = viewport.hidden = !score;
    get('staffHint').textContent = !score ? 'Revisa las marcas del texto para editar los renglones.'
      : score.prefix.trim() ? 'El comienzo sin marcas se conserva en el texto. Las columnas corresponden a las marcas.'
      : 'Cada columna es una sílaba. Pulsa en su renglón y escribe. Usa ↑ ↓ para cambiar de nota y Enter para avanzar.';
    if (!score) return;
    if (!score.cells.length) {
      if (score.prefix.trim()) score.prefix = score.prefix.trimEnd() + ' ';
      score.cells.push({midi:60, text:''});
    }
    selected = 0;
    paint();
    viewport.scrollLeft = 0;
    const notes = score.cells.map(cell => cell.midi);
    if (score.final !== null) notes.push(score.final);
    const middle = (Math.min(...notes) + Math.max(...notes)) / 2;
    const center = top(Math.min(...notes)) - top(Math.max(...notes)) < viewport.clientHeight
      ? middle : notes[0];
    viewport.scrollTop = top(center) - (viewport.clientHeight - rowHeight) / 2;
  }

  get('appendCell').onclick = () => insert(score.cells.length);
  get('insertCell').onclick = () => insert(Math.min(selected + 1, score.cells.length));
  get('removeCell').onclick = () => remove(selected);
  get('clearFinal').onclick = clearFinal;
  get('newScore').onclick = () => {
    phrase.value = '';
    load();
    publish();
    focusColumn(0);
  };
  // Highlight the syllable currently sounding, using the same timings as Praat.
  const player = get('audio');
  let active;
  function highlight() {
    const time = player.currentTime;
    const playing = !player.paused && time < player.duration;
    const current = playing ? columns.find(col => col.from <= time && time < col.to) : null;
    if (active !== current) {
      active?.classList.remove('sounding');
      if (current) current.classList.add('sounding');
      active = current || null;
    }
    if (playing) requestAnimationFrame(highlight);
  }
  player.addEventListener('playing', highlight);
  player.addEventListener('pause', highlight);
  phrase.addEventListener('input', load);
  load();
  function setTiming(points = [], end = Infinity, terminal = false) {
    let i = 0;
    for (const col of columns) {
      col.from = col.to = 0;
      if (col.final) {
        if (terminal) {
          col.from = points.at(-1)[0];
          col.to = end;
        }
        continue;
      }
      if (!col.cell.text.trim() || col.cell.text.trim() === '-') continue;
      col.from = points[i]?.[0] ?? 0;
      i++;
      col.to = !terminal && score.final !== null && i === points.length - 1
        ? end : points[i]?.[0] ?? end;
    }
  }
  return {load, setTiming};
}
