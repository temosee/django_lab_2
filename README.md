# Интернет-магазин: корзины

Django-приложение про связи между моделями: покупатели, товары и корзины со статусами.

## Стек
Python 3, Django 5.1, SQLite.

## Запуск
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata fixtures/store.json
python manage.py runserver
```
Список корзин: http://127.0.0.1:8000/carts/

## Что внутри
- Модели `Customer`, `Product`, `Cart`.
- Связи: `Cart` → `Customer` (ForeignKey) и `Cart` ↔ `Product` (ManyToMany).
- Статусы корзины (новая, оплачена, отправлена, отменена).
- Методы модели: количество товаров и общая сумма.
- Список корзин с оптимизацией запросов (`select_related`, `prefetch_related`).
- Админка: выбор товаров через `filter_horizontal`, фильтры, навигация по дате.

Для доступа в админку создайте пользователя: `python manage.py createsuperuser`.
