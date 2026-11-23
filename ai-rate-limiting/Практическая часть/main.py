# main.py
import time
from token_bucket import token_bucket, reset_bucket
from loop_detector import loop_detector, reset_loop_history
from count_min_sketch import init_cms, cms_add, cms_estimate

AGENT_ID = "agent_007"
TOOL = "search_api"
ARGS = "query='weather'"


def run_scenario(name, rate, capacity, max_repeats, window, n_requests, sleep_s, init_tokens):
    # сброс глобального состояния между сценариями
    reset_bucket(initial_tokens=init_tokens)
    reset_loop_history()
    init_cms(epsilon=0.01, delta=0.05)

    allowed = blocked_rate = blocked_loop = 0
    t_rate = t_loop = t_cms = 0.0

    for i in range(n_requests):
        # 1. rate limit
        t0 = time.perf_counter()
        ok_rate = token_bucket(rate=rate, capacity=capacity)
        t_rate += time.perf_counter() - t0
        if not ok_rate:
            blocked_rate += 1
            continue

        # 2. loop detector
        t0 = time.perf_counter()
        is_loop = loop_detector(TOOL, ARGS, max_repeats=max_repeats,
                                window_seconds=window)
        t_loop += time.perf_counter() - t0
        if is_loop:
            blocked_loop += 1
            continue

        # 3. успешный запрос
        allowed += 1
        t0 = time.perf_counter()
        cms_add(AGENT_ID)
        t_cms += time.perf_counter() - t0

        if sleep_s > 0:
            time.sleep(sleep_s)

    total = n_requests
    return {
        "name": name,
        "allowed": allowed,
        "blocked_rate": blocked_rate,
        "blocked_loop": blocked_loop,
        "cms": cms_estimate(AGENT_ID),
        "t_rate_us": t_rate / total * 1e6,
        "t_loop_us": t_loop / total * 1e6,
        "t_cms_us":  t_cms  / max(allowed, 1) * 1e6,
    }


def main():
    scenarios = [
    # name,            rate, cap,  max_rep, window, n,  sleep, init_tokens
    ("Низкий лимит",   2.0,  5.0,  3,       10.0,   20, 0.2,   5.0),
    ("Высокий лимит", 10.0, 20.0,  3,       10.0,   20, 0.2,   5.0),
    ("Всплеск",       10.0, 20.0, 100,      10.0,   50, 0.0,   20.0),
    ]
    results = [run_scenario(*s) for s in scenarios]

    print(f"{'Сценарий':<16} {'OK':>3} {'Rate':>5} {'Loop':>5} {'CMS':>6} "
          f"{'t_rate,мкс':>11} {'t_loop,мкс':>11} {'t_cms,мкс':>10}")
    print("-" * 80)
    for r in results:
        print(f"{r['name']:<16} {r['allowed']:>3} {r['blocked_rate']:>5} "
              f"{r['blocked_loop']:>5} {r['cms']:>6.1f} "
              f"{r['t_rate_us']:>11.3f} {r['t_loop_us']:>11.3f} "
              f"{r['t_cms_us']:>10.3f}")


if __name__ == "__main__":
    main()