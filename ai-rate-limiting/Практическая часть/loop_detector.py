import hashlib
import time

loop_history = {}

def loop_detector(tool_name: str, args: str, max_repeats: int, window_seconds: float) -> bool:
    now = time.monotonic()
    fp = hashlib.md5(f"{tool_name}:{args}".encode()).hexdigest()   
    if fp not in loop_history:
        loop_history[fp] = []
        
    # Удалить старые метки
    loop_history[fp] = [t for t in loop_history[fp] if now - t <= window_seconds]
    
    loop_history[fp].append(now)
    
    if len(loop_history[fp]) > max_repeats:
        return True
    return False

def reset_loop_history():
    loop_history.clear()