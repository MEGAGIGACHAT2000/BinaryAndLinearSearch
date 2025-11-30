"""
Модуль для визуализации результатов.
"""

import matplotlib.pyplot as plt

def create_comparison_plots(array_sizes, binary_search_steps, linear_search_steps, theoretical_log_values, size_labels):
    """
    Создание графиков сравнения алгоритмов поиска.
    
    Параметры:
    array_sizes: список размеров массивов
    binary_search_steps: результаты бинарного поиска
    linear_search_steps: результаты линейного поиска  
    theoretical_log_values: теоретические значения
    size_labels: подписи для графиков
    """

    plt.figure(figsize = (14, 10))

    plt.subplot(1, 2, 1)
    _create_linear_scale_plot(array_sizes, binary_search_steps, linear_search_steps, 
                             theoretical_log_values, size_labels)
    
    plt.subplot(1, 2, 2)
    _create_log_scale_plot(array_sizes, binary_search_steps, linear_search_steps, 
                          theoretical_log_values, size_labels)
    
    plt.suptitle('Экспериментальная проверка сложности алгоритмов поиска', 
                 fontsize=16, fontweight='bold', y=0.98)
    
    plt.tight_layout()
    plt.savefig('search_algorithms_comparison.png', dpi=300, bbox_inches='tight')
    plt.show()

def _create_linear_scale_plot(array_sizes, binary_search_steps, linear_search_steps, 
                             theoretical_log_values, size_labels):
    """Создание графика с линейной шкалой."""
    plt.plot(array_sizes, linear_search_steps, 's-', color='red', 
             label='Линейный поиск (эксп.)', linewidth=2, markersize=6, alpha=0.8)
    plt.plot(array_sizes, binary_search_steps, 'o-', color='blue', 
             label='Бинарный поиск (эксп.)', linewidth=2, markersize=6)
    plt.plot(array_sizes, theoretical_log_values, '--', color='green', 
             label='Теоретическая log₂(n)', linewidth=2, alpha=0.8)
    
    plt.xlabel('Размер массива (n)', fontsize=12)
    plt.ylabel('Количество операций', fontsize=12)
    plt.title('Сравнение эффективности алгоритмов поиска', fontsize=14, fontweight='bold')
    plt.grid(True, which='both', linestyle='--', alpha=0.4)
    plt.legend(fontsize=11)
    plt.xticks(array_sizes, size_labels, rotation=45)

def _create_log_scale_plot(array_sizes, binary_search_steps, linear_search_steps, 
                          theoretical_log_values, size_labels):
    """Создание графика с логарифмической шкалой."""
    plt.plot(array_sizes, linear_search_steps, 's-', color='red', 
             label='Линейный поиск (эксп.)', linewidth=2, markersize=6, alpha=0.8)
    plt.plot(array_sizes, binary_search_steps, 'o-', color='blue', 
             label='Бинарный поиск (эксп.)', linewidth=2, markersize=6)
    plt.plot(array_sizes, theoretical_log_values, '--', color='green', 
             label='Теоретическая log₂(n)', linewidth=2, alpha=0.8)
    
    plt.xscale('log')
    plt.xlabel('Размер массива (n) - логарифмическая шкала', fontsize=12)
    plt.ylabel('Количество операций', fontsize=12)
    plt.title('Сравнение с логарифмической шкалой', fontsize=14, fontweight='bold')
    plt.grid(True, which='both', linestyle='--', alpha=0.4)
    plt.legend(fontsize=11)
    plt.xticks(array_sizes, [f'{size:,}'.replace(',', ' ') for size in array_sizes], rotation=45)