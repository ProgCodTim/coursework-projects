init_cms(epsilon=0.01, delta=0.05)
agent_id = "agent_007"

allowed = 0
blocked_rate = 0
blocked_loop = 0

for i in range(20):
    if not allow_request(rate=2.0, capacity=5.0):
        blocked_rate += 1
        continue
        
    if is_looping("search_api", "query='weather'", max_repeats=3, window_seconds=10.0):
        blocked_loop += 1
        continue
        
    allowed += 1
    cms_add(agent_id)
    time.sleep(0.2)

print(f"Разрешено: {allowed}, Заблокировано rate: {blocked_rate}, Заблокировано loop: {blocked_loop}")