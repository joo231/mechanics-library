# Mechanics Library

Открытая библиотека игровых, дизайнерских и сюжетных механик на Django + DRF.

Каждая карточка — определение, примеры, deep dive, упражнения, кейс и клише.

UI: RU / EN / ES / DE / 中文 (язык по cookie / Accept-Language, переключатель в шапке).  
Аккаунт: избранное, лайки, оценки, комментарии.

## Быстрый старт

```bash
python -m venv .venv
# Windows:
.\.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_mechanics
python manage.py compile_locales
python manage.py runserver
```

Откройте:

- сайт: http://127.0.0.1:8000/
- API: http://127.0.0.1:8000/api/mechanics/
- sitemap: http://127.0.0.1:8000/sitemap.xml
- robots: http://127.0.0.1:8000/robots.txt

## SEO

- `/sitemap.xml` — категории и карточки
- `/robots.txt`
- `/humans.txt`
- `/.well-known/security.txt`
- Open Graph / Twitter meta на страницах

## API

| Метод | Путь | Описание |
|------|------|----------|
| GET | `/api/categories/` | Полки библиотеки |
| GET | `/api/mechanics/` | Список механик (`?search=`, `?category__slug=`, `?tags__slug=`) |
| GET | `/api/mechanics/{slug}/` | Карточка целиком |
| GET | `/api/mechanics/random/` | Случайная механика |
| GET | `/api/tags/` | Теги |

Язык API следует `Accept-Language` / cookie сессии.

## Сеть сайтов

Один хост (локально / Render web):

- `/` — библиотека
- `/network/digest/` — новости
- `/network/journal/` — статьи
- `/network/fieldnotes/` — студийные упражнения

Сателлиты также собраны как статика в `network/dist/` для отдельных Render Static Site.

## Хостинг

Репозиторий: https://github.com/joo231/mechanics-library  

**Уже в сети (GitHub Pages):**

- сеть: https://joo231.github.io/mechanics-library/
- **библиотека (хаб):** https://joo231.github.io/mechanics-library/library/
- дайджест: https://joo231.github.io/mechanics-library/digest/
- журнал: https://joo231.github.io/mechanics-library/journal/
- полевые заметки: https://joo231.github.io/mechanics-library/fieldnotes/
- словарь: https://joo231.github.io/mechanics-library/glossary/
- кейсы: https://joo231.github.io/mechanics-library/cases/
- мастерская: https://joo231.github.io/mechanics-library/workshop/

Динамический Django (лайки/аккаунты/API) локально или через Blueprint `render.yaml` → [New Blueprint на Render](https://dashboard.render.com/blueprints/new).

Переменные:

- `DJANGO_SECRET_KEY`
- `DJANGO_DEBUG=0`
- `DJANGO_ALLOWED_HOSTS=your-host`

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_mechanics
python manage.py compile_locales
python manage.py collectstatic --noinput
gunicorn config.wsgi:application
```
