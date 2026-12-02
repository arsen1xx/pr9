import gc
import random
import time


# 1. Генерація масиву випадкових цілих чисел у діапазоні від -10 000 до 10 000
def generate_random_array(n: int, min_val: int = -10000, max_val: int = 10000):
  return [random.randint(min_val, max_val) for _ in range(n)]


# Спосіб 1: Повне сортування масиву і вибір 6-го елемента
def method_1_sort(arr: list) -> int:
  """Сортує копію масиву за спаданням і повертає 6-й елемент (індекс 5).  Складність: O(N log N)."""
  arr_copy = arr.copy()
  arr_copy.sort(reverse=True)
  return arr_copy[5]


# Спосіб 2: Збереження 6 найбільших елементів на кожному кроці
def method_2_top6(arr: list) -> int:
  """Зберігає масив з 6 найбільших елементів у відсортованому вигляді. Складність: O(N)."""
  top6 = sorted(arr[:6], reverse=True)

  for x in arr[6:]:
    # Якщо поточний елемент більший за найменший у нашому top-6
    if x > top6[5]:
      pos = 5
      while pos > 0 and x > top6[pos - 1]:
        pos -= 1
      # Зсуваємо елементи та вставляємо нове значення
      top6[pos + 1 : 6] = top6[pos:5]
      top6[pos] = x

  return top6[5]


# Спосіб 3: 6-разовий пошук максимального елемента
def method_3_six_max(arr: list) -> int:
  """6 разів знаходить максимум, замінюючи його на найменший можливий. Складність: O(6N) = O(N). """
  arr_copy = arr.copy()
  min_val = -10001  # Значення, менше за будь-яке у масиві

  for _ in range(5):
    m = max(arr_copy)
    arr_copy[arr_copy.index(m)] = min_val

  return max(arr_copy)


# Функція вимірювання часу виконання у мілісекундах
def measure_time_ms(func, arr: list) -> float:
  start = time.perf_counter()
  func(arr)
  end = time.perf_counter()
  return (end - start) * 1000.0


# Запуск бенчмарку (45 перевірок)
def run_benchmark():
  sizes = [10_000, 100_000, 1_000_000, 10_000_000, 100_000_000]

  header = (
      f"{'Розмір вхідних даних':<20} | {'Спосіб 1 (Сортування)':<23} |"
      f" {'Спосіб 2 (Масив)':<20} | {'Спосіб 3 (Максимальні елементи)':<30}"
  )
  print(header)
  print("-" * len(header))

  for size in sizes:
    times_m1, times_m2, times_m3 = [], [], []

    # 3 запуски для кожного розміру даних
    for _ in range(3):
      data = generate_random_array(size)

      t1 = measure_time_ms(method_1_sort, data)
      t2 = measure_time_ms(method_2_top6, data)
      t3 = measure_time_ms(method_3_six_max, data)

      times_m1.append(int(round(t1)))
      times_m2.append(int(round(t2)))
      times_m3.append(int(round(t3)))

      del data
      gc.collect()

    avg1 = int(round(sum(times_m1) / 3))
    avg2 = int(round(sum(times_m2) / 3))
    avg3 = int(round(sum(times_m3) / 3))

    str1 = f"{avg1}({' '.join(map(str, times_m1))})"
    str2 = f"{avg2}({' '.join(map(str, times_m2))})"
    str3 = f"{avg3}({' '.join(map(str, times_m3))})"

    size_str = f"{size:,}".replace(",", " ")
    print(f"{size_str:<20} | {str1:<23} | {str2:<20} | {str3:<30}")


if __name__ == "__main__":
  run_benchmark()
