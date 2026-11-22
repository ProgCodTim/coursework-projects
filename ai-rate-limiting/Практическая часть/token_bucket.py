import time

# Глобальный словарь для хранения состояний
bucket_state = {
    "tokens": 5.0,
    "last_refill": time.monotonic()
}

def allow_request(rate: float, capacity: float, cost: float = 1.0) -> bool:
    now = time.monotonic()
    elapsed = now - bucket_state["last_refill"]
    
    bucket_state["tokens"] = min(capacity, bucket_state["tokens"] + elapsed * rate)
    bucket_state["last_refill"] = now
    
    if bucket_state["tokens"] >= cost:
        bucket_state["tokens"] -= cost
        return True
    return False