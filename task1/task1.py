import random
import timeit

from LRUCache import LRUCache


# No cache
def range_sum_no_cache(array, left, right):
    return sum(array[left:(right + 1)])


def update_no_cache(array, index, value):
    array[index] = value


def process_queries_no_cache(array, queries):
    for query in queries:
        if query[0] == "Update":
            idx = query[1]
            val = query[2]
            update_no_cache(array, idx, val)
        elif query[0] == "Range":
            left = query[1]
            right = query[2]
            range_sum_no_cache(array, left, right)


# LRU Cach
def range_sum_with_cache(array, left, right, lru_cache):
    key = (left, right)

    result = lru_cache.get(key)

    if result == -1:
        result = range_sum_no_cache(array, left, right)
        lru_cache.put(key, result)

    return result


def update_with_cache(array, index, value, lru_cache):
    array[index] = value

    cache_dict = lru_cache.cache

    for key in list(cache_dict.keys()):
        left = key[0]
        right = key[1]

        if left <= index <= right:
            del cache_dict[key]


def process_queries_with_cache(array, queries):
    lru_cache = LRUCache(capacity=1000)

    for query in queries:
        if query[0] == "Update":
            idx = query[1]
            val = query[2]
            update_with_cache(array, idx, val, lru_cache)
        elif query[0] == "Range":
            left = query[1]
            right = query[2]
            range_sum_with_cache(array, left, right, lru_cache)


def make_queries(n, q, hot_pool=30, p_hot=0.95, p_update=0.03):
    hot = [(random.randint(0, n // 2), random.randint(n // 2, n - 1))
           for _ in range(hot_pool)]
    queries = []

    for _ in range(q):
        if random.random() < p_update:  # ~3% запитів — Update
            idx = random.randint(0, n - 1)
            val = random.randint(1, 100)
            queries.append(("Update", idx, val))
        else:  # ~97% — Range
            if random.random() < p_hot:  # 95% — «гарячі» діапазони
                left, right = random.choice(hot)
            else:  # 5% — випадкові діапазони
                left = random.randint(0, n - 1)
                right = random.randint(left, n - 1)
            queries.append(("Range", left, right))

    return queries


def main():
    n = 100_000
    q = 50_000

    array = [random.randint(1, n) for _ in range(n)]

    queries = make_queries(n, q)

    time_no_cache = timeit.timeit(lambda: process_queries_no_cache(array[:], queries), number=1)

    time_with_cache = timeit.timeit(lambda: process_queries_with_cache(array[:], queries), number=1)

    print(f"Time without cache: {time_no_cache:.4f} seconds")
    print(f"Time with cache: {time_with_cache:.4f} seconds")
    print(f"Speedup: {time_no_cache / time_with_cache:.2f}x")


if __name__ == "__main__":
    main()
