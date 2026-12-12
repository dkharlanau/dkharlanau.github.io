"""Deterministic sampling experiment; integer times in microseconds."""
import unittest


def detected(pulses, period_us, stable_samples, phase_us):
    """Count accepted rising states, starting from a known idle input."""
    if period_us <= 0 or stable_samples <= 0 or not 0 <= phase_us < period_us:
        raise ValueError('invalid sampling parameters')
    if any(a < period_us or a >= b for a, b in pulses):
        raise ValueError('pulses must be positive and follow an idle interval')
    if any(b > c for (_, b), (c, _) in zip(pulses, pulses[1:])):
        raise ValueError('pulses must be ordered and non-overlapping')
    end = max((b for a, b in pulses), default=0)
    stable = candidate = run = count = 0
    for t in range(phase_us, end + (stable_samples + 1)*period_us, period_us):
        level = int(any(a <= t < b for a, b in pulses))
        if level == candidate:
            run += 1
        else:
            candidate, run = level, 1
        if run >= stable_samples and stable != candidate:
            stable = candidate
            count += stable == 1
    return count


def sweep(pulses, period_us, stable_samples, expected):
    """Count phases with the expected total; not a field probability."""
    return sum(detected(pulses, period_us, stable_samples, phase) == expected
               for phase in range(period_us))


class SamplingTests(unittest.TestCase):
    def test_short_pulse(self):
        self.assertEqual(sweep([(3000, 3400)], 1000, 1, 1), 400)

    def test_phase_dependent_debounce(self):
        self.assertEqual(sweep([(3000, 5500)], 1000, 3, 1), 500)

    def test_all_phases(self):
        self.assertEqual(sweep([(3000, 6000)], 1000, 3, 1), 1000)

    def test_short_gap_merges(self):
        self.assertEqual(sweep([(3000, 7000), (9000, 13000)], 1000, 3, 2), 0)

    def test_wider_gap_separates(self):
        self.assertEqual(sweep([(3000, 7000), (10000, 14000)], 1000, 3, 2), 1000)

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            detected([(3000, 3500)], 0, 1, 0)
        with self.assertRaises(ValueError):
            detected([(3000, 5000), (4000, 6000)], 1000, 1, 0)


if __name__ == '__main__':
    period = 1000
    for width in (400, 1500, 2500, 3000, 4000):
        pulse = [(3000, 3000 + width)]
        print(width, sweep(pulse, period, 1, 1), sweep(pulse, period, 3, 1))
    for gap in (2000, 2500, 3000):
        pulses = [(3000, 7000), (7000 + gap, 11000 + gap)]
        print('gap', gap, sweep(pulses, period, 3, 2))
    unittest.main(verbosity=2)
