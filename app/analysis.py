"""
Модуль для статистического анализа результатов.
"""

import numpy as np

def perform_statistical_analysis(binary_search_steps, theoretical_log_values, array_sizes):
    """
    Проведение статистического анализа результатов.
    
    Параметры:
    binary_search_steps: экспериментальные данные
    theoretical_log_values: теоретические значения
    array_sizes: размеры массивов
    """
    print("\n" + "="*70)
    print("СТАТИСТИЧЕСКИЙ АНАЛИЗ РЕЗУЛЬТАТОВ")
    print("="*70)

    _analyze_correlation(binary_search_steps, theoretical_log_values)

    _analyze_errors(binary_search_steps, theoretical_log_values, array_sizes)

    _analyze_efficiency(binary_search_steps, theoretical_log_values, array_sizes)

def _analyze_correlation(binary_search_steps, theoretical_log_values):
    """Анализ корреляции между экспериментальными и теоретическими данными."""
    correlation = np.corrcoef(binary_search_steps, theoretical_log_values)[0, 1]
    
    print(f"Коэффициент корреляции (бинарный поиск vs log₂(n)): {correlation:.6f}")

    if correlation > 0.99:
        interpretation = "ПРАКТИЧЕСКИ ИДЕАЛЬНАЯ корреляция"
    elif correlation > 0.95:
        interpretation = "ОЧЕНЬ ВЫСОКАЯ коррелякция"
    elif correlation > 0.9:
        interpretation = "ОЧЕНЬ ВЫСОКАЯ корреляция"
    elif correlation > 0.9:
        interpretation = "ВЫСОКАЯ корреляция"
    else:
        interpretation = "УМЕРЕННАЯ корреляция"
    
    print(f"Интерпретация: {interpretation}")

def _analyze_errors(binary_search_steps, theoretical_log_values, array_sizes):
    """Анализ ошибок экспериментальных данных."""
    print("\nДЕТАЛЬНЫЙ АНАЛИЗ ОТНОСИТЕЛЬНОЙ ОШИБКИ:")
    print("-" * 50)
    print(f"{'Размер n':<10} | {'Эксп.':<6} | {'Теор.':<6} | {'Ошибка':<8} | {'Отн. ошибка':<12}")
    print("-" * 50)
    
    total_error = 0
    for i, size in enumerate(array_sizes):
        experimental = binary_search_steps[i]
        theoretical = theoretical_log_values[i]
        absolute_error = abs(experimental - theoretical)
        relative_error = (absolute_error / theoretical) * 100
        total_error += relative_error
        
        print(f'{size:9,} | {experimental:6.2f} | {theoretical:6.2f} | {absolute_error:7.3f} | {relative_error:11.2f}%')
    
    averge_error = total_error / len(array_sizes)
    print("-" * 50)
    print(f"Средняя относительная ошибка: {averge_error: .2f}%")

def _analyze_efficiency(binary_search_steps, linear_search_steps, array_sizes):
    """Анализ эффективности алгоритмов."""
    print("\nАНАЛИЗ ЭФФЕКТИВНОСТИ:")
    print("-" * 40)
    
    max_size = array_sizes[-1]
    max_binary_steps = binary_search_steps[-1]
    max_linear_steps = linear_search_steps[-1]
    efficiency_gain = max_linear_steps / max_binary_steps
    
    print(f"На массиве {max_size:,} элементов:")
    print(f"  - Бинарный поиск: {max_binary_steps:.1f} шагов")
    print(f"  - Линейный поиск: {max_linear_steps:,.0f} шагов")
    print(f"  - Выигрыш в эффективности: {efficiency_gain:,.1f} раз")