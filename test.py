print("🔍 Проверка импортов...")

try:
    from app.search_algorithms import binary_search_experimental
    print("✅ search_algorithms - ОК")
    
    from app.experiment import run_search_experiment
    print("✅ experiment - ОК")
    
    from app.visualization import create_comparison_plots
    print("✅ visualization - ОК")
    
    from app.analysis import perform_statistical_analysis
    print("✅ analysis - ОК")
    
    from app.demo import demonstrate_single_search
    print("✅ demo - ОК")
    
    print("\n🎉 Все импорты работают! Можно запускать main.py")
    
except ImportError as e:
    print(f"❌ Ошибка: {e}")
    print("\nПроверьте:")
    print("1. Файл app/__init__.py существует")
    print("2. В импортах внутри app используется from .module_name")
    print("3. Все имена файлов соответствуют импортам")