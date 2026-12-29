import base64
import io
import unittest
import wave

import numpy as np

from simulator import (LANGUAGES, bend, contour, hz, marked_curve, parse_phrase,
                       preview, render, resynthesize, speak)


class ProsodyTests(unittest.TestCase):
    def setUp(self):
        self.text = 'Mañana viene María.'
        self.source = speak(self.text, 'es')

    def test_paired_trials(self):
        for start, end in [(48, 48), (48, 54), (48, 55), (48, 59), (59, 55)]:
            with self.subTest(start=start, end=end):
                result, _, last = bend(self.source, start, end, 380)
                self.assertEqual(self.source.n_samples, result.n_samples)
                pitch = result.to_pitch(0.005, 60, 440)
                times = pitch.xs()
                tail = pitch.selected_array['frequency'][(times > last-.065) & (times < last-.015)]
                self.assertAlmostEqual(np.median(tail), hz(end), delta=hz(end)*0.02)

    def test_curve_changes_interior(self):
        rising, begin, last = bend(self.source, 48, 55, 380, 3)
        falling, _, _ = bend(self.source, 48, 55, 380, -3)
        self.assertFalse(np.array_equal(rising.values, falling.values))
        self.assertAlmostEqual(last - begin, .38)

    def test_same_source_and_valid_wavs(self):
        a = render(self.text, 'es', 48, 54, 380, 0)
        b = render(self.text, 'es', 48, 55, 380, 0)
        self.assertEqual(a['original'], b['original'])
        self.assertNotEqual(a['modified'], b['modified'])
        for key in ('original', 'modified'):
            with wave.open(io.BytesIO(base64.b64decode(a[key]))) as audio:
                self.assertEqual(audio.getnframes(), self.source.n_samples)

    def test_languages(self):
        for language in LANGUAGES:
            with self.subTest(language=language):
                self.assertGreater(speak('María', language).duration, .1)

    def test_input_limits(self):
        for text in ('', '...', '[test]', 'a'*161):
            with self.assertRaises(ValueError):
                speak(text, 'es')
        with self.assertRaises(ValueError):
            bend(self.source, 48, 100, 380)


class AnnotatedPhraseTests(unittest.TestCase):
    example = '(c4)Mañana vi(e4)ene Ma(g5)ría'

    def test_speech_and_word_offsets(self):
        text, marks = parse_phrase(self.example)
        self.assertEqual(text, 'Mañana viene María')
        self.assertEqual(marks, [(0, 60), (9, 64), (15, 79)])
        data = render(self.example, 'es', 48, 55, 380, 0)
        plain = render(text, 'es', 48, 55, 380, 0)
        self.assertEqual(data['original'], plain['original'])
        self.assertAlmostEqual(data['points'][1][0], .605, delta=.025)
        self.assertAlmostEqual(data['points'][2][0], .948, delta=.025)

    def test_frequency_at_all_three_targets(self):
        text, marks = parse_phrase(self.example)
        source, m, tier, points, samples = marked_curve(text, marks, 'es', 0, 80)
        result = resynthesize(source, m, tier, samples)
        self.assertEqual(source.n_samples, result.n_samples)
        pitch = result.to_pitch(.005, 100, 1100)
        for (start, midi), delay in zip(points, [0, .005, .075]):
            times = pitch.xs()
            window = (times >= start + delay) & (times < start + delay + .045)
            actual = np.median(pitch.selected_array['frequency'][window])
            self.assertAlmostEqual(actual, hz(midi), delta=hz(midi)*.025)

    def test_single_mark_and_accidentals(self):
        single = preview('¡Hola, (F#3)María!', 'es', 0, 100)
        self.assertEqual(len(single['points']), 1)
        self.assertGreater(single['points'][0][0], .2)
        self.assertEqual([n for _, n in single['curve']], [54, 54])
        self.assertEqual(parse_phrase('(Bb4)Sí (a♯4)o (G♭3)no')[1],
                         [(0, 70), (3, 70), (5, 54)])

    def test_glide_reaches_each_mark_exactly_once(self):
        points = [(0, 48), (.2, 55), (.6, 51), (.9, 60)]
        for slide in (10, 80, 100):
            samples = contour(points, 3, slide)
            self.assertTrue(all(b[0] > a[0] for a, b in zip(samples, samples[1:])))
            for point in points:
                self.assertIn(point, samples)

    def test_bad_marks(self):
        for text in ['(c4)(d4)Hola', '(c4) (g4)Hola', 'Hola (e4)', '(c7)Sí',
                     '(h5)Sí', '(g)Sí', '()Sí', '(c4Sí', 'Hola)']:
            with self.subTest(text=text), self.assertRaises(ValueError):
                preview(text, 'es', 0, 80)


if __name__ == '__main__':
    unittest.main()
