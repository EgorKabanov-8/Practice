# О проекте

Парсинг статей с сайта [Habr.com](https://www.habr.com/ru/articles), их структуризация и удобный просмотр внутри Телеграма и бла-бла-бла...

# Основные возможности

Бла-бла-бла...

# Принцип работы

Бла-бла-бла...

# Допольнительная информация

`(Указать гиперсылки на полную документацию (на три остальные файла: 01-business-requirements.md, 02-system-analysis.md, 03-architecture-plan.md))`
* 01-business-requirements.md
* 02-system-analysis.md
* 03-architecture-plan.md

# Установка и запуск

## Шаг 1: Клонирование проекта

```
git clone https://github.com/ibrvtk/practic_parsing_bot
```
## Шаг 2: Установка зависимостей

Создайте виртуальное окружение и установите необходимые пакеты:
```
# Создание виртуального окружения
python -m venv venv

# Активация (Windows)
venv\Scripts\activate

# Активация (Linux/Mac)
source venv/bin/activate

# Установка зависимостей
pip install -r requirements.txt
```

## Шаг 3: Настройка конфигурации _(.env-файл)_

```
TOKEN=<token>
SUPERADMIN=<*user_id>

DB_PATH=src/database/database.db
```