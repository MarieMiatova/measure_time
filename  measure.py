from functools import wraps
from time import perf_counter

def measure_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        result = func(*args, **kwargs)
        end = perf_counter()
        elapsed_ms = (end - start) * 1000.0
        print(f"Время выполнения '{func.__name__}': {elapsed_ms:.3f} мс")
        return result
    return wrapper


@measure_time
def compute_sum(n):
    total = 0
    for i in range(n):
        total += i
    return total


print(compute_sum(1000000))

from datetime import datetime  
now = datetime.now()  
print(f"Текущая дата и время: {now}")