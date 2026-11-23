import math
import hashlib

cms_table = []
cms_width = 0
cms_depth = 0

def init_cms(epsilon: float, delta: float):
    global cms_table, cms_width, cms_depth
    cms_width = math.ceil(math.e / epsilon)
    cms_depth = math.ceil(math.log(1 / delta))
    cms_table = [[0] * cms_width for _ in range(cms_depth)]

def cms_add(item: str, count: float = 1.0):
    for i in range(cms_depth):
        h = hashlib.md5(f"{i}:{item}".encode()).hexdigest()
        col = int(h, 16) % cms_width
        cms_table[i][col] += count

def cms_estimate(item: str) -> float:
    min_count = float('inf')
    for i in range(cms_depth):
        h = hashlib.md5(f"{i}:{item}".encode()).hexdigest()
        col = int(h, 16) % cms_width
        min_count = min(min_count, cms_table[i][col])
    return min_count