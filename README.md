# Mechanics Library

**Open catalog of ~2000 gameplay, systems, narrative and UX mechanics** — each card written as a design note (definition, how it works, player feeling, when to use, deep dive, examples).

| | |
|---|---|
| **Live demo** | [joo231.github.io/mechanics-library/library/](https://joo231.github.io/mechanics-library/library/) |
| **GitHub** | [github.com/joo231/mechanics-library](https://github.com/joo231/mechanics-library) |
| **Stack** | Python, Django, DRF, static export, GitHub Pages |

---

## For recruiters / portfolio

This project shows:

1. **Game design literacy** — concrete mechanic cards (not buzzwords): agro, extraction, mutators, day/night systems, etc.
2. **Content systems at scale** — ~2000 unique slugs, categories, search index, cross-links.
3. **Full-stack delivery** — Django + REST API for interactive use; static HTML export for public browsing on GitHub Pages.
4. **Product packaging** — network of satellite sites (digest, journal, glossary, cases, workshop) from one repo.

**Start here:** open the [library hub](https://joo231.github.io/mechanics-library/library/) → pick a shelf → open any card.

---

## What’s inside

- **2000 mechanic cards** with structured fields (one-liner, definition, steps, feel, use-cases, deep dive, examples)
- **7 shelves:** gameplay loop, systems, narrative, level design, economy, social/meta, UX feedback
- **i18n-ready Django UI** (RU / EN / ES / DE / 中文)
- **REST API** for categories, mechanics, tags, random card
- **Static site** under `docs/` (GitHub Pages source)

---

## Quick start (local Django)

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

- Site: http://127.0.0.1:8000/
- API: http://127.0.0.1:8000/api/mechanics/

Export static library:

```bash
python tools/export_static_library.py
```

---

## API (summary)

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/categories/` | Shelves |
| GET | `/api/mechanics/` | List (`?search=`, `?category__slug=`) |
| GET | `/api/mechanics/{slug}/` | Full card |
| GET | `/api/mechanics/random/` | Random mechanic |
| GET | `/api/tags/` | Tags |

Language follows `Accept-Language` / session cookie.

---

## Public sites (GitHub Pages)

| Surface | URL |
|---------|-----|
| Network home | https://joo231.github.io/mechanics-library/ |
| **Mechanics library** | https://joo231.github.io/mechanics-library/library/ |
| Digest | https://joo231.github.io/mechanics-library/digest/ |
| Journal | https://joo231.github.io/mechanics-library/journal/ |
| Field notes | https://joo231.github.io/mechanics-library/fieldnotes/ |
| Glossary | https://joo231.github.io/mechanics-library/glossary/ |
| Cases | https://joo231.github.io/mechanics-library/cases/ |
| Workshop | https://joo231.github.io/mechanics-library/workshop/ |

Optional dynamic deploy: Render Blueprint in `render.yaml`.

---

## Resume one-liner (RU)

> Открытая библиотека ~2000 игровых механик: дизайн-карточки, Django/DRF API и статический каталог на GitHub Pages.

## Resume one-liner (EN)

> Open library of ~2000 game mechanics: designer-written cards, Django/DRF API, and a static catalog on GitHub Pages.
