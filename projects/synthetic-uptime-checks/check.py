def verdict(status, latency_ms, budget_ms=2000):
    return status==200 and latency_ms<=budget_ms
