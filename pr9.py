import random
import time

# розміри вхідних даних із завдання
SIZES = (10_000, 100_000, 1_000_000, 10_000_000, 100_000_000)
# кількість запусків для середнього часу
RUNS = 3
# "найменше можливе" значення, яким замінюємо знайдений максимум
LOWEST = -10**9


# власна генерація n чисел від -10 000 до 10 000
# (беремо з готового списку, щоб не створювати нові об'єкти і економити пам'ять)
def generate(n):
    pool = list(range(-10_000, 10_001))
    return random.choices(pool, k=n)


# QuickSort на місці: півота - середній елемент, елементи міняємо місцями
# так, щоб менші були ліворуч від півоти, а більші праворуч
def quick_sort(a, left=0, right=None):
    if right is None:
        right = len(a) - 1
    if left >= right:
        return

    pivot = a[(left + right) // 2]
    i = left
    j = right

    while i <= j:
        while a[i] < pivot:
            i += 1
        while a[j] > pivot:
            j -= 1
        if i <= j:
            a[i], a[j] = a[j], a[i]
            i += 1
            j -= 1

    quick_sort(a, left, j)
    quick_sort(a, i, right)


# спосіб 1: відсортувати копію масиву і взяти 6-й елемент з кінця
def by_sorting(a):
    b = a[:]
    quick_sort(b)
    return b[-6]


# спосіб 2: один прохід, пам'ятаємо 6 найбільших у відсортованому масиві top
# (top[0] - найменший із шести)
def by_top6(a):
    top = [LOWEST] * 6
    low = top[0]

    for x in a:
        # елемент більший за найменший із шести: вставляємо його на місце,
        # найменший випадає
        if x > low:
            i = 1
            while i < 6 and top[i] < x:
                top[i - 1] = top[i]
                i += 1
            top[i - 1] = x
            low = top[0]

    return top[0]


# спосіб 3: 6 разів знаходимо максимум і замінюємо його на найменше можливе
def by_six_maximums(a):
    removed = []

    for _ in range(6):
        value = max(a)
        index = a.index(value)
        removed.append((index, value))
        a[index] = LOWEST

    # повертаємо замінені значення, щоб масив лишився незмінним для наступних запусків
    for index, value in removed:
        a[index] = value

    return removed[-1][1]


# 3 запуски, час у секундах; повертає результат і рядок для таблиці: середнє(запуск1 запуск2 запуск3)
def average_seconds(method, data):
    times = []
    for _ in range(RUNS):
        start = time.perf_counter()
        result = method(data)
        times.append(time.perf_counter() - start)
    runs = " ".join(f"{t:.3f}" for t in times)
    return result, f"{sum(times) / RUNS:.3f}({runs})"


if __name__ == "__main__":
    print("Час роботи в секундах")
    print(f"{'n':>12} | {'Спосіб 1':^34} | {'Спосіб 2':^34} | {'Спосіб 3':^34} | 6-й")

    for n in SIZES:
        # дані генеруємо один раз і запускаємо на них усі три способи
        data = generate(n)
        row = [average_seconds(m, data) for m in (by_sorting, by_top6, by_six_maximums)]

        # усі способи мають дати однакову відповідь
        answers = {result for result, _ in row}
        answer = answers.pop() if len(answers) == 1 else "РІЗНІ ВІДПОВІДІ"
        print(f"{n:>12,} | {row[0][1]:^34} | {row[1][1]:^34} | {row[2][1]:^34} | {answer}", flush=True)
        del data
