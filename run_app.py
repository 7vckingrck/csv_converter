import subprocess
import sys


def install_requirements():
    """Установка необходимых библиотек"""
    requirements = ['pandas', 'openpyxl']
    
    for package in requirements:
        try:
            __import__(package)
            print(f"{package} уже установлен")
        except ImportError:
            print(f"Устанавливаю {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"{package} успешно установлен")


if __name__ == "__main__":
    install_requirements()
    print("Зависимости установлены. Запуск приложения...")
    
    # Запуск основного приложения
    import xlsx_to_csv_app