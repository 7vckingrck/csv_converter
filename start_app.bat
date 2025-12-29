@echo off
echo Установка зависимостей...
python -m pip install -r requirements.txt

echo Запуск приложения...
python xlsx_to_csv_app.py

pause