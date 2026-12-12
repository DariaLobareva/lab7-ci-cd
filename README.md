# Лабораторная работа №7 — простой CI/CD пайплайн

![tests](https://github.com/DariaLobareva/lab7-ci-cd/actions/workflows/tests.yml/badge.svg)

Selenium тесты формы обратной связи (Page Object из лабы 6) запускаются автоматически в GitHub Actions при каждом пуше.

## Запуск локально
```
pip install -r requirements.txt
python -m pytest tests/ -v
```

## Пайплайн
Файл `.github/workflows/tests.yml`: ubuntu-latest, Python 3.11, установка зависимостей, запуск pytest в 2 потока, allure-результаты сохраняются как артефакт.
