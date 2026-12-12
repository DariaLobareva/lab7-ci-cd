# Лабораторная работа №7 — простой CI/CD пайплайн

Selenium тесты формы обратной связи (Page Object из лабы 6) запускаются автоматически в GitVerse CI при каждом пуше.

## Запуск локально
```
pip install -r requirements.txt
python -m pytest tests/ -v
```

## Пайплайн
Файл `.gitlab-ci.yml`: образ python:3.9, установка Chrome и зависимостей, запуск pytest в 2 потока, allure-результаты сохраняются как артефакты.
