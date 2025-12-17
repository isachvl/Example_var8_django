# Карта электросетей компании вариант 8

Учебный проект на Django.

## Описание
Веб-приложение для отображения региональной сети ЛЭП на интерактивной карте.
Поддерживается:
- отображение линий электропередачи
- раскраска по напряжению и состоянию
- легенда карты
- добавление линий пользователями через форму

## Технологии
- Python 3.12
- Django 6.0
- Leaflet
- OpenStreetMap

## Установка и запуск

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver