"""Dramatic procedural recipes: deterministic, finite, correctly shaped."""
import math, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import sfx_families as F  # noqa: E402
import sfx  # noqa: E402


def rms(x):
    return math.sqrt(sum(v * v for v in x) / max(1, len(x)))


class DramaRecipes(unittest.TestCase):
    def test_registered_with_duration(self):
        for name in ('impact', 'riser', 'pulse'):
            self.assertIn(name, sfx.RECIPES)

    def test_deterministic_and_finite(self):
        for fn in (F.impact, F.riser, F.pulse):
            a, b = fn(7, dur=1.0), fn(7, dur=1.0)
            self.assertEqual(a, b)
            self.assertTrue(all(math.isfinite(v) for v in a))

    def test_impact_front_loaded_and_riser_back_loaded(self):
        q = F.n(0.25)
        hit = F.impact(3, dur=1.6)
        self.assertGreater(rms(hit[:q]), 3 * rms(hit[-q:]))
        up = F.riser(3, dur=2.0)
        self.assertGreater(rms(up[-q:]), 3 * rms(up[:q]))

    def test_micro_sounds_registered_and_shaped(self):
        for name in ('air_pass', 'soft_pop', 'tick_run'):
            self.assertIn(name, sfx.RECIPES)
        self.assertEqual(F.air_pass(2, dur=.4), F.air_pass(2, dur=.4))
        x = F.air_pass(2, dur=.4); q = F.n(.05)
        self.assertGreater(rms(x[len(x) // 2 - q:len(x) // 2 + q]), 3 * rms(x[:q]))
        self.assertLess(len(F.soft_pop(1)), F.n(.2))
        run = F.tick_run(1, dur=1.0, count=5); win = F.n(.02)
        lv = [rms(run[i:i + win]) for i in range(0, len(run) - win, win)]
        self.assertGreaterEqual(sum(1 for i in range(1, len(lv) - 1) if lv[i] > lv[i - 1] and lv[i] >= lv[i + 1] and lv[i] > .3 * max(lv)), 4)

    def test_pulse_has_separate_beats(self):
        x = F.pulse(1, dur=2.4, spacing=0.8)
        win = F.n(0.05)
        levels = [rms(x[i:i + win]) for i in range(0, len(x) - win, win)]
        peaks = sum(1 for i in range(1, len(levels) - 1) if levels[i] > levels[i - 1] and levels[i] >= levels[i + 1] and levels[i] > 0.3 * max(levels))
        self.assertGreaterEqual(peaks, 3)


if __name__ == '__main__':
    unittest.main()
