"""
Модуль с демонстрационными функциями.
"""
from .search_algorithms import demo_binary_search, linear_search_experimental

def demonstrate_single_search():
    """
    Демонстрация работы алгоритмов на конкретном примере.
    """
    print("\n" + "="*60)
    print("ДЕМОНСТРАЦИЯ РАБОТЫ АЛГОРИТМОВ ПОИСКА")
    print("="*60)

    demo_array = list(range(0, 101, 10))
    target = 70

    print(f"Массив: {demo_array}")
    print(f"Ищем элемент: {target}")

    position, steps = demo_binary_search(demo_array, target)
    print(f"\nРезультат бинарного поиска:")
    print(f"Элемент найден на позиции {position} за {steps} шагов")

    linear_steps = linear_search_experimental(demo_array, target)
    print(f"Линейный поиск нашел элемент за {linear_steps} раз эффективнее")

    efficiency_ratio = linear_steps / steps
    print(f"\nСравнение эффективности:")
    print(f"Бинарный поиск в {efficiency_ratio:.1f} раз эффективнее")