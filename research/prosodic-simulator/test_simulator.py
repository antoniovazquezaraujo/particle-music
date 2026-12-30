import base64
import io
import unittest
import wave

import numpy as np
from parselmouth import Sound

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
        result = resynthesize(source, m, tier, samples, points)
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

    def test_staff_syllables_keep_their_pitch_before_each_glide(self):
        text, marks = parse_phrase('(c4)Ma(d4)ña(c4)na (e4)vie(d4)ne (e4)Ma(g4)rí(e4)a(c4)')
        self.assertEqual(text, 'Mañana viene María')
        source, m, tier, points, curve = marked_curve(text, marks, 'es', 0, 35)
        result = resynthesize(source, m, tier, curve, points)
        pitch = result.to_pitch(.005, 100, 900)
        times = pitch.xs()
        for (start, midi), (end, _) in zip(points, points[1:]):
            sustained = (times >= start) & (times < start + .65 * (end - start))
            frequencies = pitch.selected_array['frequency'][sustained]
            voiced = frequencies[frequencies > 0]
            self.assertGreater(len(voiced), 0)
            self.assertAlmostEqual(np.median(voiced), hz(midi), delta=hz(midi)*.025)

    def test_short_ending_extends_only_as_needed(self):
        text, marks = parse_phrase(self.example + '(c4)')
        source, m, tier, points, curve = marked_curve(text, marks, 'es', 0, 80)
        self.assertEqual(points[:-1], preview(self.example, 'es', 0, 80)['points'])
        self.assertEqual(points[-1], curve[-2])
        self.assertAlmostEqual(curve[-1][0] - points[-1][0], .090)
        self.assertEqual(points[-1][1], 60)
        self.assertGreater(curve[-1][0], preview(self.example, 'es', 0, 80)['curve'][-1][0])
        self.assertTrue(all(b[0] > a[0] for a, b in zip(curve, curve[1:])))
        result = resynthesize(source, m, tier, curve, points)
        original_end = preview(self.example, 'es', 0, 80)['curve'][-1][0]
        self.assertAlmostEqual(result.duration - source.duration, curve[-1][0] - original_end, delta=.001)
        pitch = result.to_pitch(.005, 100, 1100)
        final = points[-1][0]
        window = (pitch.xs() >= final+.015) & (pitch.xs() <= final+.065)
        actual = np.median(pitch.selected_array['frequency'][window])
        self.assertAlmostEqual(actual, hz(60), delta=hz(60)*.035)

    def test_equal_final_arcs_with_different_glide_settings(self):
        phrase = '(c4)Ma(d4)ña(c4)na (e4)vie(d4)ne (e4)Ma(g4)rí(e4)a(c4)'
        for glide in (10, 35, 80, 100):
            with self.subTest(glide=glide):
                data = preview(phrase, 'es', 2, glide)
                points, samples = data['points'], data['curve']
                lengths = []
                for start, finish in zip(points[-3:], points[-2:]):
                    i = samples.index(start)
                    if glide < 100:
                        i += 1
                        self.assertEqual(samples[i][1], start[1])
                    lengths.append(finish[0] - samples[i][0])
                self.assertAlmostEqual(lengths[0], lengths[1])
                self.assertGreater(samples[-1][0] - points[-1][0], .025)

    def test_long_last_syllable_needs_no_extension(self):
        data = render(self.example + '(c4)', 'es', 48, 55, 380, 0, 35)
        self.assertAlmostEqual(data['curve'][-1][0], data['originalEnd'])
        self.assertEqual(len(data['modified']), len(data['original']))

    def test_terminal_only_and_punctuation(self):
        for phrase in ('¿Vienes?(e4)', '¿Vienes(e4)?', '¿Vienes? (e4) '):
            with self.subTest(phrase=phrase):
                data = preview(phrase, 'es', 0, 100, 180)
                self.assertEqual(len(data['points']), 1)
                self.assertEqual(data['points'][0], data['curve'][-2])
                self.assertTrue(data['terminal'])
                self.assertAlmostEqual(data['curve'][-1][0]-data['curve'][0][0], .18)
                audio = render(phrase, 'es', 48, 55, 180, 0, 100)
                self.assertEqual(audio['curve'], data['curve'])
                self.assertEqual(audio['target'], round(hz(64), 1))
                self.assertLess(data['points'][0][0], speak('¿Vienes?', 'es').duration)

    def test_staff_final_is_audible_in_the_rendered_wav(self):
        phrase = '(c4)Ma(d4)ña(c4)na (e4)vie(d4)ne (e4)Ma(g4)rí(e4)a'
        plain = render(phrase, 'es', 48, 55, 380, 0, 35)
        self.assertFalse(plain['terminal'])
        for suffix, midi in [('(c4)', 60), ('(b4)', 71)]:
            with self.subTest(suffix=suffix):
                data = render(phrase + suffix, 'es', 48, 55, 380, 0, 35)
                self.assertTrue(data['terminal'])
                self.assertEqual(data['original'], plain['original'])
                self.assertEqual(data['points'][:-1], plain['points'])
                arrival = data['points'][-1][0]
                end = data['curve'][-1][0]
                self.assertGreater(end - arrival, .025)
                length = (data['points'][-2][0] - data['points'][-3][0]) * .35
                with wave.open(io.BytesIO(base64.b64decode(data['modified']))) as audio:
                    samples = np.frombuffer(audio.readframes(audio.getnframes()), dtype='<i2')
                    sound = Sound(samples / 32768, audio.getframerate())
                pitch = sound.to_pitch(.002, 100, 900)
                # Check that the *audio* is halfway through the glide at
                # the expected time, not merely that the graph has moved.
                halfway = np.abs(pitch.xs() - (arrival - length / 2)) < .004
                mid_hz = np.median(pitch.selected_array['frequency'][halfway])
                expected = hz((64 + midi) / 2)
                self.assertAlmostEqual(mid_hz, expected, delta=expected * .05)
                inside = (pitch.xs() > arrival + .005) & (pitch.xs() < end - .005)
                f0 = pitch.selected_array['frequency'][inside]
                self.assertGreater(len(f0), 5)
                self.assertGreater(np.mean(np.abs(f0 - hz(midi)) < hz(midi)*.035), .75)

    def test_bad_marks(self):
        for text in ['(c4)(d4)Hola', '(c4) (g4)Hola', 'Hola (e4)(f4)', '(c7)Sí',
                     '(h5)Sí', '(g)Sí', '()Sí', '(c4Sí', 'Hola)']:
            with self.subTest(text=text), self.assertRaises(ValueError):
                preview(text, 'es', 0, 80)


if __name__ == '__main__':
    unittest.main()
