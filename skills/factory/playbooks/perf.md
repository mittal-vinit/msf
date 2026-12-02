---
id: perf
use-when: something is slow or heavy, or a measurable metric must improve
not-for: correctness defects; use bug-fix
needs: [run, drive?]
gates: []
methods: [measure]
rules: [explain-the-number]
proof: before and after numbers with run count, spread, and the named limiter
---
# Perf
**You own:** the measurement story. Tie every change to a measurement. Do not argue from reading code.

## Steps
1. Define the metric, the realistic workload, and the target or budget. A target without a workload is meaningless.
2. Baseline: measure the current state at least five times and record the median and the spread. Capture a profile or trace.
3. Vet the number before you use it. What limits it? Name the resource or code path from a profile, not from a guess. Was the system set up like production? Did anything error, get skipped, or hit a cache? Did the timed region include the work?
4. Order hypotheses cheapest first: remove the work, stop repeating it, do less of it, defer it, and only then make the work itself faster.
5. One change, one measurement, the same method as the baseline. Keep the change if it helps, revert it if not. Never stack untested changes.
6. For sustained improvement, run `long-run` with the metric as the exit condition.
7. Guard the win with a budget check or an alert so it cannot quietly regress.

## Done when
You can show before and after with run counts, spread, and the limiter, and the guard exists. If you cannot name the limiter, the result is inconclusive. Say so.

## Reply
The verdict first (faster, slower, no measurable difference, or inconclusive), then the numbers with units, run count, range, and limiter.
