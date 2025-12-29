# Инструкция по работе с Git и GitHub

## Подготовка к работе

1. Установите Git с официального сайта: https://git-scm.com/
2. Настройте ваше имя и email для Git:
   ```
   git config --global user.name "Ваше Имя"
   git config --global user.email "ваш-email@example.com"
   ```

## Создание нового репозитория на GitHub

1. Перейдите на https://github.com/7vckingrck
2. Нажмите кнопку "New" или "+" в правом верхнем углу
3. Введите имя репозитория (например, "xlsx-to-csv-converter")
4. Выберите "Public" или "Private" (публичный или приватный)
5. Поставьте галочку "Add a README file"
6. Нажмите "Create repository"

## Загрузка проекта на GitHub

Если вы создаете новый репозиторий с нуля:

1. Откройте командную строку или Git Bash
2. Перейдите в папку с проектом:
   ```
   cd C:\Users\Admin\Desktop\cvs\xlsx_to_csv_gui
   ```
3. Инициализируйте локальный репозиторий:
   ```
   git init
   ```
4. Добавьте удаленный репозиторий (замените URL на ваш):
   ```
   git remote add origin https://github.com/7vckingrck/название-вашего-репозитория.git
   ```
5. Добавьте все файлы:
   ```
   git add .
   ```
6. Сделайте первый коммит:
   ```
   git commit -m "Initial commit: XLSX to CSV converter with GUI"
   ```
7. Загрузите файлы на GitHub:
   ```
   git branch -M main
   git push -u origin main
   ```

## Работа с существующим репозиторием

Если репозиторий уже существует:

1. Перейдите в папку с проектом:
   ```
   cd C:\Users\Admin\Desktop\cvs\xlsx_to_csv_gui
   ```
2. Инициализируйте локальный репозиторий:
   ```
   git init
   ```
3. Добавьте удаленный репозиторий:
   ```
   git remote add origin https://github.com/7vckingrck/название-вашего-репозитория.git
   ```
4. Добавьте все файлы:
   ```
   git add .
   ```
5. Сделайте коммит:
   ```
   git commit -m "Add XLSX to CSV converter with GUI application"
   ```
6. Загрузите на GitHub:
   ```
   git branch -M main
   git push -u origin main
   ```

## Основные команды Git

- `git status` - проверить статус файлов
- `git add .` - добавить все изменения
- `git add имя_файла` - добавить конкретный файл
- `git commit -m "сообщение"` - зафиксировать изменения
- `git push` - загрузить изменения на GitHub
- `git pull` - получить изменения с GitHub
- `git log` - посмотреть историю коммитов

## Если возникли проблемы

Если получаете ошибку при первом push, возможно, в репозитории уже есть файлы. Тогда используйте:
```
git pull origin main --allow-unrelated-histories
git merge
git push -u origin main
```