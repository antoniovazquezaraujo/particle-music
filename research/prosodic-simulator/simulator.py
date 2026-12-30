"""Local listening experiment. Start with python simulator.py."""
import base64
import io
import json
import math
import re
import unicodedata
import wave
from functools import lru_cache
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import numpy as np
from parselmouth.praat import call

LANGUAGES = ('es', 'es-419', 'ca', 'eu', 'pt', 'en', 'fr', 'it', 'de')


@lru_cache(maxsize=4)
def utterance(text, language):
    # Reuse the very same waveform across trials, including unvoiced sounds.
    if language not in LANGUAGES or not 1 <= len(text.strip()) <= 160:
        raise ValueError('Revisa el idioma y escribe entre 1 y 160 caracteres.')
    if not any(c.isalnum() for c in text) or any(c in text for c in '<>[]'):
        raise ValueError('Usa palabras y evita etiquetas o corchetes.')
    voice = call('Create SpeechSynthesizer', language, 'default')
    call(voice, 'Speech output settings', 22050, 0.01, 1, 1, 145, 'IPA')
    grid, source = call(voice, 'To Sound', text, True)
    return source, grid


def speak(text, language):
    return utterance(text, language)[0]


def hz(note):
    return 440 * 2 ** ((note - 69) / 12)


NOTE = re.compile(r'([A-Ga-g])([#♯b♭]?)(\d)')
OFFSETS = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)


def parse_phrase(phrase):
    """Strip marks before speech synthesis, retaining offsets in the plain text."""
    text = ''
    marks = []
    for part in re.split(r'(\([^()]*\))', unicodedata.normalize('NFC', phrase)):
        if '(' not in part and ')' not in part:
            text += part
            continue
        match = NOTE.fullmatch(part[1:-1]) if part.startswith('(') and part.endswith(')') else None
        if not match:
            raise ValueError('Revisa las marcas. Usa (c4), (F#3) o (Bb4).')
        letter, accidental, octave = match.groups()
        shift = {'#': 1, '♯': 1, 'b': -1, '♭': -1, '': 0}[accidental]
        note = 12 * (int(octave) + 1) + OFFSETS[letter.upper()] + shift
        if not 36 <= note <= 84:
            raise ValueError('Elige una nota entre C2 y C6.')
        marks.append((len(text), note))
    return text.rstrip(), marks


def intervals(grid, tier):
    for i in range(1, call(grid, 'Get number of intervals', tier) + 1):
        label = call(grid, 'Get label of interval', tier, i)
        if label.strip():
            yield (label, call(grid, 'Get start time of interval', tier, i),
                   call(grid, 'Get end time of interval', tier, i))


def align(text, marks, grid):
    """Map word offsets to phoneme boundaries, interpolating unmatched spellings."""
    words = []
    cursor = 0
    # The eSpeak TextGrid has sentence, clause, word and phoneme tiers.
    for label, start, _ in intervals(grid, 3):
        at = text.find(label, cursor)
        if at < 0:
            raise ValueError('No se pudo alinear la frase. Prueba a escribir los números con letras.')
        words.append((at, len(label.rstrip('.,;:!?…')), start))
        cursor = at + len(label)

    sounds = list(intervals(grid, 4))
    targets = []
    for offset, note in marks:
        while offset < len(text) and not text[offset].isalnum():
            offset += 1
        word = next((i for i, (at, size, _) in enumerate(words) if at <= offset < at + size), None)
        if word is None:
            raise ValueError('Pon cada nota delante del texto que debe sonar.')
        at, size, start = words[word]
        stop = words[word + 1][2] if word + 1 < len(words) else math.inf
        # A word tier can end before the last vowel after a glottal pause.
        phones = [(a, b) for _, a, b in sounds if start <= (a + b) / 2 < stop]
        if not phones:
            raise ValueError('No se han encontrado sonidos en la palabra marcada.')
        index, fraction = divmod((offset - at) * len(phones), size)
        a, b = phones[index]
        time = a + (b - a) * fraction / size
        if targets and time <= targets[-1][0]:
            raise ValueError('Deja texto entre dos marcas consecutivas.')
        targets.append((time, note))
    return targets


def contour(points, arc, glide):
    """Glide to the next target over the last fraction of each interval."""
    samples = [points[0]]
    for (begin, start), (finish, end) in zip(points, points[1:]):
        length = (finish - begin) * glide / 100
        if glide < 100:
            samples.append((finish - length, start))
        steps = max(4, math.ceil(length / 0.005))
        for i in range(1, steps):
            x = i / steps
            ease = x * x * (3 - 2 * x)
            note = start + (end - start) * ease + arc * math.sin(math.pi * x) ** 2
            samples.append((finish - length * (1 - x), note))
        samples.append((finish, end))
    return samples


def has_terminal(text, marks):
    return bool(marks) and not any(c.isalnum() for c in text[marks[-1][0]:])


def marked_curve(text, marks, language, arc, glide, duration=380):
    if not marks or not (-5 <= arc <= 5 and 10 <= glide <= 100):
        raise ValueError('Revisa las notas, el arco y la duración del glissando.')
    source, grid = utterance(text, language)
    m, tier, first, last = manipulation(source)
    # Punctuation and trailing silence cannot carry the terminal pitch.
    terminal = has_terminal(text, marks)
    inline = marks[:-1] if terminal else marks
    if has_terminal(text, inline):
        raise ValueError('Solo se admite una nota al final de la frase.')
    points = [(max(first, t), note) for t, note in align(text, inline, grid)] if inline else []
    if points and (points[-1][0] >= last or any(b[0] <= a[0] for a, b in zip(points, points[1:]))):
        raise ValueError('Separa las marcas y deja voz antes de la nota final.')
    if inline:
        begin = points[-1][0]
        anchors = points
    else:
        # A lone final mark starts the glide at the speaker's own pitch.
        if not 100 <= duration <= 900:
            raise ValueError('El tramo final debe durar entre 100 y 900 ms.')
        begin = max(first, last - duration / 1000)
        pitch = call(tier, 'Get value at time', begin)
        anchors = [(begin, 69 + 12 * math.log2(pitch / 440))]

    samples = contour(anchors, arc, glide)
    if terminal:
        # Match the preceding glide in milliseconds. Reserve the landing
        # separately so it never consumes part of the transition.
        hold = min(0.090, (last - begin) / 2)
        interval = begin - points[-2][0] if len(points) >= 2 else last - begin - hold
        length = interval * glide / 100
        lead = min(0.030, interval - length)
        arrival = max(last - hold, begin + lead + length)
        final = (arrival, marks[-1][1])
        departure = (arrival - length, anchors[-1][1])
        if departure[0] > begin + 1e-9:
            samples.append(departure)
        samples.extend(contour([departure, final], arc, 100)[1:])
        points.append(final)
        last = arrival + hold
    samples.append((last, points[-1][1]))
    return source, m, tier, points, samples


def manipulation(sound):
    m = call(sound, 'To Manipulation', 0.005, 60, 350)
    tier = call(m, 'Extract pitch tier')
    count = call(tier, 'Get number of points')
    if count < 10:
        raise ValueError('No hay suficiente voz. Prueba una frase más larga.')
    first = call(tier, 'Get time from index', 1)
    last = call(tier, 'Get time from index', count)
    return m, tier, first, last


def resynthesize(sound, m, tier, samples, points):
    if len(points) >= 3:
        last = call(tier, 'Get time from index', call(tier, 'Get number of points'))
        extra = samples[-1][0] - last
        if extra > 1e-9:
            # Stretch only the voiced tail. Praat takes both tiers in source
            # time, whereas the plotted contour uses playback time.
            start = max(points[-2][0], last - .080)
            factor = 1 + extra / (last - start)
            durations = call(m, 'Extract duration tier')
            tick = 1 / sound.sampling_frequency
            for time, rate in [(start - tick, 1), (start, factor), (last, factor), (last + tick, 1)]:
                call(durations, 'Add point', time, rate)
            call([durations, m], 'Replace duration tier')
            samples = [(t if t <= start else start + (t - start) / factor, note)
                       for t, note in samples]

    call(tier, 'Remove points between', max(0, samples[0][0] - 0.065), sound.duration)
    for time, note in samples:
        call(tier, 'Add point', time, hz(note))
    call([tier, m], 'Replace pitch tier')
    return call(m, 'Get resynthesis (overlap-add)')


def bend(sound, start, end, duration, arc=0):
    """Replace the last part of the pitch tier. Times are anchored to voicing."""
    if not (41 <= start <= 64 and 41 <= end <= 64 and 100 <= duration <= 900
            and -5 <= arc <= 5):
        raise ValueError('Parámetros fuera de rango.')
    m, tier, first, last = manipulation(sound)
    begin = max(first, last - duration / 1000)
    samples = contour([(begin, start), (begin + 0.8 * (last - begin), end)], arc, 100)
    samples.append((last, end))
    return resynthesize(sound, m, tier, samples, []), begin, last


def wav(sound):
    output = io.BytesIO()
    with wave.open(output, 'wb') as stream:
        stream.setparams((1, 2, int(sound.sampling_frequency), 0, 'NONE', ''))
        stream.writeframes((sound.values[0].clip(-1, 1) * 32767).astype('<i2').tobytes())
    return base64.b64encode(output.getvalue()).decode('ascii')


def preview(text, language, arc, glide, duration=380):
    text, marks = parse_phrase(text)
    _, _, _, points, samples = marked_curve(text, marks, language, arc, glide, duration)
    return dict(points=points, curve=samples, terminal=has_terminal(text, marks))


def render(text, language, start, end, duration, arc, glide=80):
    text, marks = parse_phrase(text)
    if marks:
        source, m, tier, points, samples = marked_curve(text, marks, language, arc, glide, duration)
        original_end = call(tier, 'Get time from index', call(tier, 'Get number of points'))
        result = resynthesize(source, m, tier, samples, points)
        return dict(original=wav(source), modified=wav(result), originalEnd=original_end,
                    points=points, curve=samples, terminal=has_terminal(text, marks),
                    target=round(hz(points[-1][1]), 1))
    source = speak(text, language)
    result, begin, last = bend(source, start, end, duration, arc)
    return dict(original=wav(source), modified=wav(result),
                duration=round((last - begin) * 1000), target=round(hz(end), 1))


class Handler(BaseHTTPRequestHandler):
    def reply(self, body, kind, status=200):
        self.send_response(status)
        self.send_header('Content-Type', kind + '; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == '/':
            self.reply(Path(__file__).with_name('index.html').read_bytes(), 'text/html')
        elif self.path == '/staff.mjs':
            self.reply(Path(__file__).with_name('staff.mjs').read_bytes(), 'text/javascript')
        else:
            self.send_error(404)

    def do_POST(self):
        if (self.path not in ('/audio', '/preview') or self.headers.get_content_type() != 'application/json'
                or self.headers.get('Host') != f'127.0.0.1:{self.server.server_port}'):
            return self.send_error(403)
        try:
            size = int(self.headers.get('Content-Length', '0'))
            if not 0 < size <= 4096:
                return self.send_error(413)
            data = json.loads(self.rfile.read(size))
            if not isinstance(data['text'], str):
                raise TypeError
            result = preview(**data) if self.path == '/preview' else render(**data)
        except (ValueError, KeyError, TypeError, RuntimeError, OverflowError) as error:
            message = str(error) if type(error) is ValueError else 'Prueba otra frase.'
            return self.reply(json.dumps(dict(error=message)).encode(), 'application/json', 400)
        self.reply(json.dumps(result).encode(), 'application/json')


if __name__ == '__main__':
    with HTTPServer(('127.0.0.1', 4402), Handler) as server:
        print('Prosodic Simulator · http://127.0.0.1:4402/ · Ctrl+C para terminar', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
