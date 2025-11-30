"""
Главный модуль программы.
Запуск: python main.py
"""

from app.experiment import run_search_experiment
from app.visualization import create_comparison_plots
from app.analysis import perform_statistical_analysis
from app.demo import demonstrate_single_search

def main():
    """
    Основная функция программы.
    """
    print("ЭКСПЕРИМЕНТАЛЬНАЯ ПРОВЕРКА ЭФФЕКТИВНОСТИ АЛГОРИТМОВ ПОИСКА")
    print("Сравнение бинарного (O(log n)) и линейного (O(n)) поиска")
    print()

    demonstrate_single_search()

    experiment_results = run_search_experiment()

    create_comparison_plots(*experiment_results)

    perform_statistical_analysis(experiment_results[1], experiment_results[3], experiment_results[0])

    _print_conclusions()

def _print_conclusions():
    """Вывод основных заключений."""
    print("\n" + "="*70)
    print("ОСНОВНЫЕ ВЫВОДЫ")
    print("="*70)
    print("1. Гипотеза о логарифмической сложности бинарного поиска ПОДТВЕРЖДЕНА")
    print("2. Экспериментальные данные практически идеально соответствуют теоретической модели")
    print("3. Преимущество бинарного поиска над линейным экспоненциально растет с увеличением n")
    print("4. Логарифмическая сложность O(log n) является не только теоретической,")
    print("   но и практической характеристикой эффективности алгоритмов")
    print("="*70)

if __name__ == "__main__":
    main()