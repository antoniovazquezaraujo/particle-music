import base64
import io
import unittest
import wave

import numpy as np

from simulator import LANGUAGES, bend, hz, render, speak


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


if __name__ == '__main__':
    unittest.main()
