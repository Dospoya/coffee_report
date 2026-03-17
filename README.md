CSV Report Tool


# Необходимые инструменты

- [uv](https://docs.astral.sh/uv/getting-started/installation/)

```
# Установка зависимостей
uv sync
```

## Запуск
```
# Запуск одного файла
uv run python main.py --files math.csv --report median-coffee

# Запуск нескольких файлов
uv run python main.py --files math.csv physics.csv
```
Аргументы --files обязателен. Для --report указано дефолтное значение median-coffee

```
# Запуск тестов
uv run pytest

# Запуск линтера
uv run ruff check
```

### Добавление новых отчетов
- Создать модуль, например, csv_report/sleep_hours.py
- Зарегистрировать новый отчет в REPORTS_MODE файла main.py
