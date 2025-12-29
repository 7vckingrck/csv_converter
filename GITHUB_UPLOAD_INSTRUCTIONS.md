# Загрузка проекта на GitHub

## Подготовка к загрузке

Перед загрузкой проекта на GitHub убедитесь, что вы создали исполняемый файл и архив, как описано в инструкции. Все необходимые файлы уже находятся в папке проекта.

## Создание репозитория на GitHub

1. Перейдите на https://github.com/7vckingrck
2. Нажмите кнопку "New" или "+" в правом верхнем углу
3. Введите имя репозитория (например, "xlsx-to-csv-converter")
4. Выберите "Public" или "Private" (публичный или приватный)
5. Поставьте галочку "Add a README file"
6. Нажмите "Create repository"

## Загрузка проекта на GitHub

1. Откройте командную строку или Git Bash
2. Перейдите в папку с проектом:
   ```
   cd C:\Users\Admin\Desktop\cvs\xlsx_to_csv_gui
   ```
3. Добавьте удаленный репозиторий (замените URL на ваш):
   ```
   git remote add origin https://github.com/7vckingrck/название-вашего-репозитория.git
   ```
4. Добавьте все файлы:
   ```
   git add .
   ```
5. Сделайте коммит:
   ```
   git commit -m "Add XLSX to CSV converter with GUI application and executable"
   ```
6. Загрузите на GitHub:
   ```
   git branch -M main
   git push -u origin main
   ```

## Загрузка готового исполняемого файла как релиз

Для удобства пользователей рекомендуется загрузить готовый исполняемый файл как GitHub Release:

1. Перейдите на страницу вашего репозитория
2. Кликните на "Releases" в правой колонке
3. Нажмите "Create a new release"
4. Введите тег (например, v1.0.0)
5. Введите название релиза (например, "XLSX to CSV Converter v1.0.0")
6. Добавьте описание
7. Перетащите файл `xlsx_to_csv_converter.zip` в область "Attach binaries by dropping them here or selecting them."
8. Нажмите "Publish release"

После этого пользователи смогут скачать готовый исполняемый файл без необходимости устанавливать Python и зависимости.