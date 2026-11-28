import random
import statistics
import time

def insertion_sort(values):
    a = list(values)
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

if __name__ == '__main__':
    rng = random.Random(42)
    print('size,distribution,algorithm,median_ms')
    for n in (100, 500, 1000):
        base = [rng.randrange(n) for _ in range(n)]
        for label, values in [('random', base), ('sorted', sorted(base)), ('reverse', sorted(base, reverse=True))]:
            for fn in (insertion_sort, sorted):
                times = []
                for _ in range(5):
                    start = time.perf_counter()
                    result = fn(values)
                    times.append((time.perf_counter() - start) * 1000)
                    assert result == sorted(values)
                print(f'{n},{label},{fn.__name__},{statistics.median(times):.4f}')
