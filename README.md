# Генератор методичних документів

## Структура
- `template/MP_template_TPP.docx` — шаблон Word із Jinja-тегами.
- `json/lesson.json` — дані для підстановки (можна формат JSON5 з коментарями).
- `outputs/` — готові файли.
- `codex_generate.py` — основний скрипт.

## Встановлення залежностей
```bash
python -m pip install docxtpl json5
```

## Запуск
```bash
python codex_generate.py
```

Файл збережеться у `outputs/` з назвою `Lesson_<тема>.docx`.
