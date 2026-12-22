import sys
sys.path.insert(0, "src")
from sd_performance.core import *
print("1M requests/day:", estimate_rps(1_000_000))
print("1M photos/day at 2MB:", storage_per_day(1_000_000, 2_000_000))
print("Amdahl 5% serial, 1000 workers:", amdahl_speedup(0.05, 1000), "x (wall = 20x)")
print("Little's Law 1000 rps x 0.2s:", littles_law(1000, 0.2), "in flight")
print("Little's Law 1000 rps x 2s:", littles_law(1000, 2), "in flight")
print("Latency budget:", latency_budget({"memory":0.0001,"same_building":0.5,"cross_ocean":150}))
print("Batching 100 writes:", batching_tradeoff(100, 1, 5))
print("Diagnosis:", classify_problem(True, False))
