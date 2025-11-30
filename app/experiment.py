"""
Модуль для проведения экспериментов.
"""
import math
from .search_algorithms import binary_search_experimental, linear_search_experimental

def run_search_experiment():
    """
    Проведение эксперимента по сравнению алгоритмов поиска.
    
    Возвращает:
    tuple: (array_sizes, binary_search_steps, linear_search_steps, 
            theoretical_log_values, size_labels)
    """

    array_sizes = [1000, 2000, 5000, 10000, 25000, 500000, 100000, 250000]

    binary_search_steps = []
    linear_search_steps = []
    theoretical_log_values = []
    size_labels = []

    print("Начало эксперимента...")
    print("=" * 65)
    print(f"{'Размер массива':<12} | {'Бин. поиск':<10} | {'Лин. поиск':<10} | {'log₂(n)'} | {'Разница (раз)':<12}")
    print("-" * 65)

    for size in array_sizes:
        test_array = list(range(size))
        target_index = 3 * size // 4
        target_value = test_array[target_index]

        binary_total = 0
        linear_total = 0
        repetitions = 10

        for _ in range(repetitions):
            binary_total += binary_search_experimental(test_array, target_value)
            linear_total += linear_search_experimental(test_array, target_value)

        binare_avg = binary_total / repetitions
        linear_avg = linear_total / repetitions
        theoretical_val = math.log2(size)
        efficiency_ratio = linear_avg / binare_avg if binare_avg > 0 else 0

        binary_search_steps.append(binare_avg)
        linear_search_steps.append(linear_avg)
        theoretical_log_values.append(theoretical_val)
        size_labels.append(f'{size:,}'.replace(',', ' '))

        print(f"{size:12,}' | {binare_avg:10.1f} | {linear_avg:10.0f} | {theoretical_val:8.2f} | {efficiency_ratio:12.1f}")

    print("Экспермент завершен")

    return array_sizes, binary_search_steps, linear_search_steps, theoretical_log_values, size_labels