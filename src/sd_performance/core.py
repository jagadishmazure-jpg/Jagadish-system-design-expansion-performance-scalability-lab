"""Estimation, Amdahl, Little's Law, latency budgets, batching. Stdlib only."""
import math

def _positive(name, value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a number")
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name} must be positive and finite")
    return float(value)

def estimate_rps(requests_per_day, peak_factor=10.0):
    rpd = _positive("requests_per_day", requests_per_day)
    peak = _positive("peak_factor", peak_factor)
    if peak < 1:
        raise ValueError("peak_factor must be >= 1")
    avg = rpd / 86400.0
    return {"avg_rps": round(avg, 2), "peak_rps": round(avg * peak, 2)}

def storage_per_day(records_per_day, bytes_each):
    total = _positive("records_per_day", records_per_day) * _positive("bytes_each", bytes_each)
    return {"bytes": int(total), "gb": round(total / 1e9, 3), "tb": round(total / 1e12, 4)}

def amdahl_speedup(serial_fraction, workers):
    if isinstance(serial_fraction, bool) or not isinstance(serial_fraction, (int, float)):
        raise TypeError("serial_fraction must be a number")
    if not 0 <= serial_fraction <= 1:
        raise ValueError("serial_fraction must be between 0 and 1")
    w = _positive("workers", workers)
    if serial_fraction == 0:
        return float(w)
    return round(1.0 / (serial_fraction + (1 - serial_fraction) / w), 2)

def littles_law(arrival_rps, latency_seconds):
    return round(_positive("arrival_rps", arrival_rps) * _positive("latency_seconds", latency_seconds), 2)

def latency_budget(hops_ms):
    if not isinstance(hops_ms, dict) or not hops_ms:
        raise ValueError("hops_ms must be a non-empty dict")
    clean = {k: _positive(k, v) for k, v in hops_ms.items()}
    total = sum(clean.values()); worst = max(clean, key=clean.get)
    return {"total_ms": round(total, 2), "dominant_hop": worst,
            "dominant_share_pct": round(100 * clean[worst] / total, 1)}

def batching_tradeoff(batch_size, per_item_ms, fixed_ms):
    n = _positive("batch_size", batch_size); per = _positive("per_item_ms", per_item_ms)
    fixed = _positive("fixed_ms", fixed_ms)
    return {"unbatched_per_sec": round(1000.0 / (per + fixed), 1),
            "batched_per_sec": round(1000.0 * n / (n * per + fixed), 1),
            "first_item_extra_wait_ms": round((n - 1) * per, 2)}

def classify_problem(single_user_fast, many_users_fast):
    if not isinstance(single_user_fast, bool) or not isinstance(many_users_fast, bool):
        raise TypeError("flags must be bool")
    if not single_user_fast:
        return "performance problem: the work itself is slow"
    if not many_users_fast:
        return "scalability problem: the work cannot be shared out"
    return "healthy at this load; keep measuring"
