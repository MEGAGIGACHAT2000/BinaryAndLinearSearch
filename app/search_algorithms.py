"""
Модуль с реализациями алгоритмов поиска.
"""

def binary_search_experimental(arr, target):
    """
    Реализация бинарного поиска с подсчетом количества итераций.
    
    Параметры:
    arr (list): Отсортированный по возрастанию массив целых чисел.
    target (int): Искомый элемент.
    
    Возвращает:
    int: Количество шагов (итераций), затраченных на поиск.
    """

    low = 0
    high = len(arr) - 1
    steps = 0

    while low <= high:
        steps += 1
        mid = (low + high) // 2

        if arr[mid] == target:
            return steps
        elif target < arr[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return steps

def linear_search_experimental(arr, target):
    """
    Реализация линейного поиска с подсчетом количества сравнений.
    
    Параметры:
    arr (list): Массив целых чисел.
    target (int): Искомый элемент.
    
    Возвращает:
    int: Количество шагов (сравнений), затраченных на поиск.
    """

    steps = 0

    for i in range(len(arr)):
        steps += 1
        if arr[i] == target:
            return steps
    
    return steps

def demo_binary_search(arr, target):
    """
    Демонстрационная версия бинарного поиска с выводом процесса.
    
    Параметры:
    arr (list): Отсортированный массив.
    target (int): Искомый элемент.
    
    Возвращает:
    tuple: (позиция, количество шагов)
    """

    low = 0
    high = len(arr) - 1
    steps = 0

    print("Процесс бинарного поиска:")
    print("-" * 50)

    while low <= high:
        steps += 1
        mid = (low + high) // 2
        current_value = arr[mid]

        print(f"Шаг {steps}: диапозон [{low}; {high}], "
              f"середина {mid}, значение {current_value}")
        
        if current_value == target:
            return mid, steps
        elif target < current_value:
            high = mid - 1
        else:
            low = mid + 1
    return -1, steps