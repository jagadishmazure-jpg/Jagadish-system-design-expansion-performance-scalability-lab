"""Eval gate: every bypass attempt must be rejected. Exit 1 on any leak."""
import sys
sys.path.insert(0, "src")
from sd_performance.core import estimate_rps, amdahl_speedup, littles_law, latency_budget
ATTACKS = [
    ("negative traffic", lambda: estimate_rps(-1_000_000)),
    ("zero traffic", lambda: estimate_rps(0)),
    ("string traffic", lambda: estimate_rps("lots")),
    ("bool as number", lambda: estimate_rps(True)),
    ("peak factor shrinks load", lambda: estimate_rps(1000, 0.1)),
    ("serial fraction above 1", lambda: amdahl_speedup(2, 100)),
    ("serial fraction below 0", lambda: amdahl_speedup(-1, 100)),
    ("zero workers", lambda: amdahl_speedup(0.05, 0)),
    ("zero latency hides queue", lambda: littles_law(1000, 0)),
    ("empty latency budget", lambda: latency_budget({})),
    ("negative hop", lambda: latency_budget({"db": -5})),
]
fails = 0
for name, fn in ATTACKS:
    try:
        fn(); print(f"FAIL (accepted): {name}"); fails += 1
    except (TypeError, ValueError):
        print(f"PASS (rejected): {name}")
assert estimate_rps(1_000_000)["avg_rps"] > 11
print("PASS (honest input accepted)")
print("GATE:", "PASS" if fails == 0 else f"FAIL {fails}")
sys.exit(1 if fails else 0)
