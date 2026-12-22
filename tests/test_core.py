import pytest
from sd_performance.core import (estimate_rps, storage_per_day, amdahl_speedup,
    littles_law, latency_budget, batching_tradeoff, classify_problem)

def test_estimate_million_a_day():
    r = estimate_rps(1_000_000)
    assert r["avg_rps"] == pytest.approx(11.57, abs=0.01)
    assert r["peak_rps"] == pytest.approx(115.74, abs=0.1)

def test_storage():
    assert storage_per_day(1_000_000, 1000)["gb"] == 1.0
    assert storage_per_day(1_000_000, 2_000_000)["tb"] == 2.0

def test_amdahl_wall():
    assert amdahl_speedup(0.05, 1000) == pytest.approx(19.63, abs=0.05)
    assert amdahl_speedup(0.05, 10**9) == pytest.approx(20.0, abs=0.01)

def test_littles_law():
    assert littles_law(1000, 0.2) == 200
    assert littles_law(1000, 2) == 2000

def test_latency_budget():
    r = latency_budget({"memory": 0.0001, "same_building": 0.5, "cross_ocean": 150})
    assert r["dominant_hop"] == "cross_ocean" and r["dominant_share_pct"] > 99

def test_batching_and_classify():
    r = batching_tradeoff(100, 1, 5)
    assert r["batched_per_sec"] > r["unbatched_per_sec"]
    assert r["first_item_extra_wait_ms"] == 99
    assert "performance" in classify_problem(False, False)
    assert "scalability" in classify_problem(True, False)

@pytest.mark.parametrize("fn,args", [(estimate_rps,(0,)),(estimate_rps,(-5,)),
    (estimate_rps,("many",)),(amdahl_speedup,(1.5,4)),(amdahl_speedup,(-0.1,4)),
    (littles_law,(100,0)),(storage_per_day,(10,-1))])
def test_rejects(fn, args):
    with pytest.raises((TypeError, ValueError)):
        fn(*args)

def test_peak_factor():
    with pytest.raises(ValueError):
        estimate_rps(1000, peak_factor=0.5)
