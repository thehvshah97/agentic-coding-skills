---
name: performance-profiling
description: >-
  Optimizes latency, throughput, memory, bundle size, or query performance using
  a strict measure-first loop: baseline, profile, hypothesize, single change,
  and re-measure. Use when asked to speed up code, cut memory/CPU usage, fix
  slow queries, reduce bundle size, or investigate performance regressions.
---

# Performance Profiling

Optimize the measured bottleneck, never your intuition. Keep changes only when fresh numbers prove they improved the target metric without breaking correctness.

## Core Rule

No optimization edits before you have a reproducible baseline and profiler/query-plan evidence pointing to the hot path.

## Procedure

1. **Define the target metric and workload**
   - Pin down *what* is slow (p50/p95 latency, throughput, peak RAM, CPU time, SQL query time, render frames, or bundle size) and under *what* realistic input/data size.
   - Establish an explicit target or budget (e.g., `p95 < 150ms on 10k rows`) and confirm correctness invariants that must stay identical.

2. **Capture a reproducible baseline**
   - Run a repeatable benchmark/command (ideally multiple runs after warmup to reduce noise).
   - Record exact hardware/runtime context, command, input size, and baseline numbers (e.g., median + p95 or min/max, not a single lucky run).

3. **Profile to find the real bottleneck**
   - Use the right measurement tool for the layer:
     - CPU / wall time: profiler or flamegraph (`cProfile`/`py-spy`, Node `--prof`/clinic, `pprof`, `perf`, `cargo flamegraph`).
     - Memory: heap snapshot / allocation profiler (`tracemalloc`, heapdump, `pprof` allocs).
     - Database: `EXPLAIN (ANALYZE, BUFFERS)` / slow-query log / query count (check N+1, sequential scans, missing indexes, over-fetching).
     - Frontend: browser performance trace, React/framework profiler, bundle analyzer.
   - Identify the top 1–2 dominant cost centers (typically >20% of total cost). Ignore micro-optimizations outside the hot path.

4. **Make ONE targeted hypothesis and change**
   - State: *"Changing X should reduce Y by ~Z because the profile shows W."*
   - Apply one cohesive change (algorithm/complexity fix, batching/N+1 removal, index, caching with clear invalidation, streaming instead of loading all in memory, avoiding redundant work).
   - Do not stack multiple unrelated tweaks before re-measuring.

5. **Re-measure and verify correctness**
   - Re-run the exact same benchmark and compare before vs. after numbers.
   - Run the relevant tests to verify outputs, edge cases, and ordering are unchanged.
   - **If the delta is negligible or noise, revert the change** — do not keep extra complexity for unmeasured wins.

6. **Repeat or stop**
   - Stop once you hit the target budget or remaining gains are outweighed by added complexity/maintenance cost.
   - Add a regression guard (benchmark script, query-count assertion, or bundle budget check) where worthwhile.

## Output Summary

Report a crisp before/after table: metric, baseline, after, % delta, exact benchmark command, bottleneck identified, change kept (or reverted), and test verification.

## Guardrails

- Never benchmark unrepresentative toy inputs (e.g., 5 rows) when the bottleneck only appears at scale.
- Account for caching/cold-vs-warm differences so comparisons are apples-to-apples.
- Do not trade away correctness, error handling, or memory safety for speed without explicit approval.
