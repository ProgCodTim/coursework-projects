import time
from token_bucket import token_bucket
from loop_detector import loop_detector
from count_min_sketch import init_cms, cms_add, cms_estimate

def run_simulation():
    # Инициализация CMS
    init_cms(epsilon=0.01, delta=0.05)
    
    agent_id = "agent_007"
    
    allowed = 0
    blocked_rate = 0
    blocked_loop = 0

    print("Старт симуляции...")
    
    for i in range(20):
        # 1. Проверка Rate Limit
        if not token_bucket(rate=10.0, capacity=20.0):
            blocked_rate += 1
            print(f"Запрос {i+1}: Rate limit")
            continue
            
        # 2. Проверка на зацикливание
        if loop_detector("search_api", "query='weather'", max_repeats=3, window_seconds=10.0):
            blocked_loop += 1
            print(f"Запрос {i+1}: Loop Detected")
            continue
            
        # 3. Успешный запрос
        allowed += 1
        cms_add(agent_id)
        print(f"Запрос {i+1}: OK")
        
        time.sleep(0.2)

    print("-" * 30)
    print(f"Разрешено: {allowed}")
    print(f"Заблокировано rate: {blocked_rate}")
    print(f"Заблокировано loop: {blocked_loop}")
    print(f"Итоговый расход (CMS): {cms_estimate(agent_id)}")

if __name__ == "__main__":
    run_simulation()