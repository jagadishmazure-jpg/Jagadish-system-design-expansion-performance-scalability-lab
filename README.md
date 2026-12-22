# Performance and Scalability Lab

By Aventure Cloud

A small, offline, standard-library-only Python lab. No cloud resources are
created and nothing here needs a network connection. Learners work through
our Confluence pages and this portfolio lab together, from basic to expert.

## Run it

```bash
python3 demo.py
python3 eval_gate.py
python3 -m pytest -q
```

## Demo output (real run)

```text
1M requests/day: {'avg_rps': 11.57, 'peak_rps': 115.74}
1M photos/day at 2MB: {'bytes': 2000000000000, 'gb': 2000.0, 'tb': 2.0}
Amdahl 5% serial, 1000 workers: 19.63 x (wall = 20x)
Little's Law 1000 rps x 0.2s: 200.0 in flight
Little's Law 1000 rps x 2s: 2000.0 in flight
Latency budget: {'total_ms': 150.5, 'dominant_hop': 'cross_ocean', 'dominant_share_pct': 99.7}
Batching 100 writes: {'unbatched_per_sec': 166.7, 'batched_per_sec': 952.4, 'first_item_extra_wait_ms': 99.0}
Diagnosis: scalability problem: the work cannot be shared out
```

## Eval gate output (real run)

```text
PASS (rejected): negative traffic
PASS (rejected): zero traffic
PASS (rejected): string traffic
PASS (rejected): bool as number
PASS (rejected): peak factor shrinks load
PASS (rejected): serial fraction above 1
PASS (rejected): serial fraction below 0
PASS (rejected): zero workers
PASS (rejected): zero latency hides queue
PASS (rejected): empty latency budget
PASS (rejected): negative hop
PASS (honest input accepted)
GATE: PASS
```

## Test output (real run)

```text
   Building jagadish-system-design-expansion-performance-scalability-lab @ file:///home/hatch/workspace/github-scaffolds/Jagadish-system-design-expansion-performance-scalability-lab
      Built jagadish-system-design-expansion-performance-scalability-lab @ file:///home/hatch/workspace/github-scaffolds/Jagadish-system-design-expansion-performance-scalability-lab
Installed 1 package in 1ms
..............                                                           [100%]
14 passed in 0.04s
```

## Honest limits

Pure arithmetic models. Real systems have queues, retries, hot keys, and noisy neighbours; measure with load tests before trusting any number here. No cloud resources are created.
