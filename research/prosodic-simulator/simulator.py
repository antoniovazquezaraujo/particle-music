"""Local listening experiment. Start with python simulator.py."""
import base64
import io
import json
import math
import wave
from functools import lru_cache
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import numpy as np
from parselmouth.praat import call

LANGUAGES = ('es', 'es-419', 'ca', 'eu', 'pt', 'en', 'fr', 'it', 'de')


@lru_cache(maxsize=4)
def speak(text, language):
    # Reuse the very same waveform across trials, including unvoiced sounds.
    if language not in LANGUAGES or not 1 <= len(text.strip()) <= 160:
        raise ValueError('Revisa el idioma y escribe entre 1 y 160 caracteres.')
    if not any(c.isalnum() for c in text) or any(c in text for c in '<>[]'):
        raise ValueError('Usa palabras y evita etiquetas o corchetes.')
    voice = call('Create SpeechSynthesizer', language, 'default')
    call(voice, 'Speech output settings', 22050, 0.01, 1, 1, 145, 'IPA')
    return call(voice, 'To Sound', text, False)[0]


def hz(note):
    return 440 * 2 ** ((note - 69) / 12)


def bend(sound, start, end, duration, arc=0):
    """Replace the last part of the pitch tier. Times are anchored to voicing."""
    if not (41 <= start <= 64 and 41 <= end <= 64 and 100 <= duration <= 900
            and -5 <= arc <= 5):
        raise ValueError('Parámetros fuera de rango.')
    m = call(sound, 'To Manipulation', 0.005, 60, 350)
    tier = call(m, 'Extract pitch tier')
    count = call(tier, 'Get number of points')
    if count < 10:
        raise ValueError('No hay suficiente voz. Prueba una frase más larga.')
    first = call(tier, 'Get time from index', 1)
    last = call(tier, 'Get time from index', count)
    begin = max(first, last - duration / 1000)
    # Blend in from the original voice, then hold the target for the final 20%.
    call(tier, 'Remove points between', max(0, begin - 0.065), sound.duration)
    grid = np.linspace(begin, last, math.ceil((last - begin) / 0.005) + 1)
    for time in grid:
        x = min(1.0, (time - begin) / (0.8 * (last - begin)))
        ease = x * x * (3 - 2 * x)
        note = start + (end - start) * ease + arc * math.sin(math.pi * x) ** 2
        call(tier, 'Add point', float(time), hz(note))
    call([tier, m], 'Replace pitch tier')
    return call(m, 'Get resynthesis (overlap-add)'), begin, last


def wav(sound):
    output = io.BytesIO()
    with wave.open(output, 'wb') as stream:
        stream.setparams((1, 2, int(sound.sampling_frequency), 0, 'NONE', ''))
        stream.writeframes((sound.values[0].clip(-1, 1) * 32767).astype('<i2').tobytes())
    return base64.b64encode(output.getvalue()).decode('ascii')


def render(text, language, start, end, duration, arc):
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
        if self.path != '/':
            return self.send_error(404)
        self.reply(Path(__file__).with_name('index.html').read_bytes(), 'text/html')

    def do_POST(self):
        if (self.path != '/audio' or self.headers.get_content_type() != 'application/json'
                or self.headers.get('Host') != f'127.0.0.1:{self.server.server_port}'):
            return self.send_error(403)
        try:
            size = int(self.headers.get('Content-Length', '0'))
            if not 0 < size <= 4096:
                return self.send_error(413)
            data = json.loads(self.rfile.read(size))
            if not isinstance(data['text'], str):
                raise TypeError
            result = render(**data)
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
