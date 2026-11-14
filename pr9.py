import random
import time

SIZES = (10_000, 100_000, 1_000_000, 10_000_000, 100_000_000)
RUNS = 3
LOWEST = -10**9


def generate(n):
    pool = list(range(-10_000, 10_001))
    return random.choices(pool, k=n)


def quick_sort(a):
    if len(a) < 2:
        return a
    pivot = a[len(a) // 2]
    less = [x for x in a if x < pivot]
    equal = [x for x in a if x == pivot]
    greater = [x for x in a if x > pivot]
    return quick_sort(less) + equal + quick_sort(greater)


def by_sorting(a):
    return quick_sort(a)[-6]


def by_top6(a):
    top = [LOWEST] * 6
    low = top[0]

    for x in a:
        if x > low:
            i = 1
            while i < 6 and top[i] < x:
                top[i - 1] = top[i]
                i += 1
            top[i - 1] = x
            low = top[0]

    return top[0]


def by_six_maximums(a):
    removed = []

    for _ in range(6):
        value = max(a)
        index = a.index(value)
        removed.append((index, value))
        a[index] = LOWEST

    for index, value in removed:
        a[index] = value

    return removed[-1][1]


def average_ms(method, data):
    times = []
    for _ in range(RUNS):
        start = time.perf_counter()
        result = method(data)
        times.append(round((time.perf_counter() - start) * 1000))
    return result, f"{round(sum(times) / RUNS)}({' '.join(map(str, times))})"


if __name__ == "__main__":
    print(f"{'n':>12} | {'Спосіб 1':^22} | {'Спосіб 2':^22} | {'Спосіб 3':^22} | 6-й")

    for n in SIZES:
        data = generate(n)
        row = [average_ms(m, data) for m in (by_sorting, by_top6, by_six_maximums)]
        answers = {result for result, _ in row}
        answer = answers.pop() if len(answers) == 1 else "РІЗНІ ВІДПОВІДІ"
        print(f"{n:>12,} | {row[0][1]:^22} | {row[1][1]:^22} | {row[2][1]:^22} | {answer}", flush=True)
        del data