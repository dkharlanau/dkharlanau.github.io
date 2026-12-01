"""Discrete-event teaching model, not a GPU or LLM benchmark (Python 3.10+)."""
from dataclasses import dataclass
from math import ceil
from statistics import median
import sys
import unittest


@dataclass(frozen=True)
class Request:
    id: str
    arrival: float
    prompt: int
    output: int
    accepted: bool = True  # supplied grader outcome, not predicted by scheduling


def simulate(requests, policy, slots=3, capacity=160):
    if policy not in {'fixed', 'continuous'} or slots < 1 or capacity < 1:
        raise ValueError('invalid scheduler settings')
    if not requests or len({r.id for r in requests}) != len(requests):
        raise ValueError('empty workload or duplicate IDs')
    if any(r.arrival < 0 or min(r.prompt, r.output) < 1 or
           r.prompt + r.output > capacity for r in requests):
        raise ValueError('invalid or oversized request')
    waiting = sorted(requests, key=lambda r: (r.arrival, r.id))
    active, results = [], {}
    now = 0.0
    peak = 0
    while waiting or active:
        if not active and waiting:
            now = max(now, waiting[0].arrival)
        prefill = 0
        if policy == 'continuous' or not active:
            while waiting and waiting[0].arrival <= now and len(active) < slots:
                r = waiting[0]
                reserved = sum(a[0].prompt + a[0].output for a in active)
                if reserved + r.prompt + r.output > capacity:
                    break  # FIFO: no bypass of a large request
                waiting.pop(0)
                active.append([r, r.output, now, None])
                prefill += r.prompt
        peak = max(peak, sum(a[0].prompt + a[0].output for a in active))
        # Invented cost in ms: one shared step, plus new prompt and active lanes.
        now += 1 + 0.05 * prefill + 0.2 * len(active)
        for a in active[:]:
            r = a[0]
            if a[3] is None:
                a[3] = now
            a[1] -= 1
            if a[1] == 0:
                results[r.id] = dict(wait=a[2] - r.arrival, ttft=a[3] - r.arrival,
                                     latency=now - r.arrival, accepted=r.accepted,
                                     tokens=r.output, finished=now)
                active.remove(a)
    return results, now - min(r.arrival for r in requests), peak


def summarize(results, elapsed, peak, slo=25):
    rows = list(results.values())
    latencies = sorted(r['latency'] for r in rows)
    good = sum(r['accepted'] and r['latency'] <= slo for r in rows)
    return dict(elapsed=elapsed, peak=peak, median=median(latencies),
                p95=latencies[ceil(.95 * len(rows)) - 1],
                ttft=median(r['ttft'] for r in rows),
                tokens_per_s=1000 * sum(r['tokens'] for r in rows) / elapsed,
                good=good, goodput=1000 * good / elapsed)


def workload():
    return [Request('A', 0, 40, 30), Request('B', 0, 12, 3),
            Request('C', 0, 12, 3), Request('D', 5, 12, 4),
            Request('E', 5, 12, 4, False), Request('F', 8, 45, 20),
            Request('G', 8, 12, 3), Request('H', 12, 12, 3)]


class Tests(unittest.TestCase):
    def test_conservation(self):
        for policy in ('fixed', 'continuous'):
            rows, elapsed, peak = simulate(workload(), policy)
            self.assertEqual(set(rows), {r.id for r in workload()})
            self.assertEqual(sum(r['tokens'] for r in rows.values()), 70)
            self.assertLessEqual(peak, 160)
            for r in rows.values():
                self.assertTrue(0 <= r['wait'] < r['ttft'] <= r['latency'])

    def test_single_request(self):
        r = [Request('A', 10, 20, 2)]
        rows, elapsed, _ = simulate(r, 'fixed')
        self.assertAlmostEqual(rows['A']['ttft'], 2.2)
        self.assertAlmostEqual(elapsed, 3.4)

    def test_refill(self):
        a, _, _ = simulate(workload(), 'fixed')
        b, _, _ = simulate(workload(), 'continuous')
        self.assertLess(b['D']['wait'], a['D']['wait'])

    def test_memory_and_invalid(self):
        rows, _, peak = simulate(workload(), 'continuous', capacity=80)
        self.assertEqual(len(rows), 8)
        self.assertLessEqual(peak, 80)
        with self.assertRaises(ValueError):
            simulate(workload(), 'continuous', capacity=60)
        with self.assertRaises(ValueError):
            simulate([Request('X', 0, 1, 1)] * 2, 'fixed')

    def test_goodput_not_throughput(self):
        rows, elapsed, peak = simulate(workload(), 'continuous')
        self.assertEqual(summarize(rows, elapsed, peak, slo=1)['good'], 0)
        self.assertEqual(summarize(rows, elapsed, peak, slo=1000)['good'], 7)


if __name__ == '__main__':
    if '--self-test' in sys.argv:
        unittest.main(argv=[sys.argv[0]], verbosity=2)
    else:
        for capacity in (160, 80):
            for policy in ('fixed', 'continuous'):
                rows, elapsed, peak = simulate(workload(), policy, capacity=capacity)
                print(policy, capacity, {k: round(v, 2) for k, v in
                      summarize(rows, elapsed, peak).items()})
                print('  D:', {k: round(v, 2) for k, v in rows['D'].items()})
