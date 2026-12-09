"""Export a public static hub of the Mechanics Library for GitHub Pages."""

from __future__ import annotations

import json
import os
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

import django

django.setup()

from django.utils import translation  # noqa: E402

from mechanics.models import Category, Mechanic  # noqa: E402

OUT = ROOT / "docs" / "library"
BASE = "https://joo231.github.io/mechanics-library"
LIB = f"{BASE}/library"
NET = {
    "home": f"{BASE}/",
    "digest": f"{BASE}/digest/",
    "journal": f"{BASE}/journal/",
    "fieldnotes": f"{BASE}/fieldnotes/",
    "glossary": f"{BASE}/glossary/",
    "cases": f"{BASE}/cases/",
    "workshop": f"{BASE}/workshop/",
    "library": f"{LIB}/",
}

CSS = r"""
:root{--ink:#101418;--paper:#eef1f4;--card:#fff;--line:#d0d7de;--accent:#1d4ed8;--accent-2:#0f766e;--muted:#5c6670;--radius:14px;--font:"Segoe UI","Helvetica Neue",system-ui,sans-serif;--mono:"Cascadia Mono",Consolas,monospace}
*{box-sizing:border-box}body{margin:0;color:var(--ink);font:16px/1.5 var(--font);background:linear-gradient(180deg,#f7f9fb,#eef1f4 48%,#e8edf2);min-height:100vh}
.top,.wrap,.foot{width:min(1100px,calc(100% - 2rem));margin-inline:auto}
.top{display:flex;flex-wrap:wrap;gap:.8rem 1.2rem;align-items:center;justify-content:space-between;padding:1rem 0;border-bottom:1px solid var(--line)}
.brand{display:inline-flex;gap:.55rem;align-items:center;text-decoration:none;color:var(--ink);font-weight:750}
.brand-mark{width:1.8rem;height:1.8rem;display:grid;place-items:center;border-radius:.5rem;background:var(--accent);color:#fff;font-family:var(--mono);font-size:.85rem}
.nav{display:flex;flex-wrap:wrap;gap:.75rem;align-items:center}
.nav a{color:var(--muted);text-decoration:none;font-weight:650;font-size:.92rem}
.nav a:hover,.nav a.is-on{color:var(--accent)}
.hero{padding:1.5rem 0 1rem}.hero h1{margin:0 0 .55rem;font-size:clamp(1.9rem,4vw,2.7rem);letter-spacing:-.03em}
.hero p{margin:0;color:var(--muted);max-width:42rem;font-size:1.05rem}
.search{margin:1rem 0 1.4rem;display:flex;gap:.5rem;flex-wrap:wrap}
.search input{flex:1 1 220px;border:1px solid var(--line);border-radius:10px;padding:.75rem .9rem;font:inherit;background:var(--card)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:.85rem;margin:0 0 2rem}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:1rem 1.05rem;text-decoration:none;color:inherit;box-shadow:0 10px 28px rgba(16,20,24,.05)}
.card:hover{border-color:color-mix(in srgb,var(--accent) 40%,var(--line))}
.kicker{font-family:var(--mono);font-size:.7rem;color:var(--accent-2);text-transform:uppercase;letter-spacing:.05em}
.card h2,.card h3{margin:.4rem 0 .4rem;font-size:1.08rem;line-height:1.25;letter-spacing:-.01em}
.card p{margin:0;color:var(--muted);font-size:.93rem}
.section-title{margin:1.5rem 0 .75rem;font-size:1.3rem;letter-spacing:-.02em}
.panel{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:1.1rem 1.2rem;margin:0 0 1rem}
.panel h2{margin:0 0 .55rem;font-size:1.2rem}
.one-liner{font-size:1.12rem;color:var(--muted);margin:.35rem 0 1rem}
.prose{white-space:pre-wrap}
.chips{display:flex;flex-wrap:wrap;gap:.4rem;margin:.6rem 0}
.chip{display:inline-flex;padding:.25rem .55rem;border-radius:999px;border:1px solid var(--line);background:#fff;font-size:.8rem;color:var(--muted);text-decoration:none}
.foot{padding:1.4rem 0 2.2rem;color:var(--muted);font-size:.9rem;border-top:1px solid var(--line);margin-top:1rem}
.foot a{color:var(--ink)}
.crumbs{font-size:.88rem;color:var(--muted);margin:1rem 0}
.crumbs a{color:var(--accent);text-decoration:none}
"""


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def shell(title: str, description: str, canonical: str, body: str, active: str = "library") -> str:
    nav = []
    for key, label in [
        ("library", "Библиотека"),
        ("digest", "Дайджест"),
        ("journal", "Журнал"),
        ("fieldnotes", "Полевые"),
        ("glossary", "Словарь"),
        ("cases", "Кейсы"),
        ("workshop", "Мастерская"),
    ]:
        cls = ' class="is-on"' if key == active else ""
        nav.append(f'<a href="{NET[key]}"{cls}>{label}</a>')
    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:url" content="{canonical}">
<link rel="stylesheet" href="{LIB}/site.css">
</head>
<body>
<header class="top">
  <a class="brand" href="{LIB}/"><span class="brand-mark">M</span><span>Mechanics Library</span></a>
  <nav class="nav">{''.join(nav)}</nav>
</header>
<main class="wrap">
{body}
</main>
<footer class="foot">
  <p>Публичный каталог сети Mechanics Library. · <a href="{LIB}/sitemap.xml">Sitemap</a> · <a href="{LIB}/robots.txt">robots.txt</a></p>
</footer>
</body>
</html>
"""


def main() -> None:
    translation.activate("ru")
    OUT.mkdir(parents=True, exist_ok=True)
    write(OUT / "site.css", CSS)

    cats = list(Category.objects.all().order_by("sort_order", "name"))
    mechs = list(
        Mechanic.objects.select_related("category").prefetch_related("tags", "related").order_by("title")
    )

    # Home
    featured = mechs[:24]
    cat_cards = "".join(
        f'<a class="card" href="{LIB}/c/{escape(c.slug)}.html"><div class="kicker">{escape(c.get_kind_display())}</div><h3>{escape(c.name)}</h3><p>{escape(c.summary or "")}</p></a>'
        for c in cats
    )
    feat_cards = "".join(
        f'<a class="card" href="{LIB}/m/{escape(m.slug)}.html"><div class="kicker">{escape(m.category.name)}</div><h3>{escape(m.title)}</h3><p>{escape(m.one_liner or "")}</p></a>'
        for m in featured
    )
    home = f"""
<section class="hero">
  <h1>Библиотека механик</h1>
  <p>Открытый каталог игровых, дизайнерских и сюжетных механик. {len(mechs)} карточек с определениями, примерами и связями.</p>
  <form class="search" action="{LIB}/search.html" method="get">
    <input type="search" name="q" id="q" placeholder="Найти механику: stamina, branching, fog of war…">
  </form>
</section>
<h2 class="section-title">Полки</h2>
<div class="grid">{cat_cards}</div>
<h2 class="section-title">Из каталога</h2>
<div class="grid">{feat_cards}</div>
"""
    write(
        OUT / "index.html",
        shell(
            "Mechanics Library — каталог механик",
            "Открытый каталог игровых, дизайнерских и сюжетных механик.",
            f"{LIB}/",
            home,
        ),
    )

    # Search index + page
    index = [
        {
            "slug": m.slug,
            "title": m.title or "",
            "one_liner": m.one_liner or "",
            "category": m.category.name if m.category_id else "",
        }
        for m in mechs
    ]
    write(OUT / "search-index.json", json.dumps(index, ensure_ascii=False))
    search_body = f"""
<section class="hero">
  <h1>Поиск по каталогу</h1>
  <p>Локальный поиск по названию и короткому описанию.</p>
  <div class="search"><input type="search" id="q" placeholder="Введите запрос…"></div>
</section>
<div class="grid" id="results"></div>
<script>
const base = {json.dumps(LIB)};
fetch(base + '/search-index.json').then(r => r.json()).then(data => {{
  const box = document.getElementById('results');
  const input = document.getElementById('q');
  const params = new URLSearchParams(location.search);
  if (params.get('q')) input.value = params.get('q');
  function render() {{
    const q = (input.value || '').trim().toLowerCase();
    const hits = !q ? data.slice(0, 48) : data.filter(x => (x.title + ' ' + x.one_liner + ' ' + x.category).toLowerCase().includes(q)).slice(0, 72);
    box.innerHTML = hits.map(m => `<a class="card" href="${{base}}/m/${{m.slug}}.html"><div class="kicker">${{m.category}}</div><h3>${{m.title}}</h3><p>${{m.one_liner}}</p></a>`).join('') || '<p>Ничего не найдено.</p>';
  }}
  input.addEventListener('input', render);
  render();
}});
</script>
"""
    write(
        OUT / "search.html",
        shell("Поиск — Mechanics Library", "Поиск по каталогу механик.", f"{LIB}/search.html", search_body),
    )

    # Categories
    for c in cats:
        items = [m for m in mechs if m.category_id == c.id]
        cards = "".join(
            f'<a class="card" href="{LIB}/m/{escape(m.slug)}.html"><div class="kicker">{escape(m.get_complexity_display())}</div><h3>{escape(m.title)}</h3><p>{escape(m.one_liner or "")}</p></a>'
            for m in items
        )
        body = f"""
<p class="crumbs"><a href="{LIB}/">Библиотека</a> / {escape(c.name)}</p>
<section class="hero"><h1>{escape(c.name)}</h1><p>{escape(c.summary or "")}</p></section>
<div class="grid">{cards}</div>
"""
        write(
            OUT / "c" / f"{c.slug}.html",
            shell(
                f"{c.name} — Mechanics Library",
                c.summary or c.name,
                f"{LIB}/c/{c.slug}.html",
                body,
            ),
        )

    # Mechanics
    for m in mechs:
        tags = "".join(
            f'<span class="chip">{escape(t.name)}</span>' for t in m.tags.all()
        )
        related = "".join(
            f'<a class="card" href="{LIB}/m/{escape(r.slug)}.html"><div class="kicker">related</div><h3>{escape(r.title)}</h3><p>{escape(r.one_liner or "")}</p></a>'
            for r in m.related.all()[:8]
        )
        sections = []
        for heading, value in [
            ("Определение", m.definition),
            ("Как работает", m.how_it_works),
            ("Ощущение игрока", m.player_feeling),
            ("Когда брать", m.when_to_use),
            ("Разбор", m.deep_dive),
            ("Примеры", m.examples),
            ("Клише", m.cliches),
            ("Анти-паттерны", m.anti_patterns),
            ("Заметки дизайна", m.design_notes),
        ]:
            if value:
                sections.append(
                    f'<section class="panel"><h2>{heading}</h2><div class="prose">{escape(value)}</div></section>'
                )
        body = f"""
<p class="crumbs"><a href="{LIB}/">Библиотека</a> / <a href="{LIB}/c/{escape(m.category.slug)}.html">{escape(m.category.name)}</a> / {escape(m.title)}</p>
<article>
  <h1>{escape(m.title)}</h1>
  <p class="one-liner">{escape(m.one_liner or "")}</p>
  <div class="chips">{tags}</div>
  {''.join(sections)}
  {"<h2 class='section-title'>Связанные</h2><div class='grid'>" + related + "</div>" if related else ""}
</article>
"""
        write(
            OUT / "m" / f"{m.slug}.html",
            shell(
                f"{m.title} — Mechanics Library",
                m.one_liner or m.title,
                f"{LIB}/m/{m.slug}.html",
                body,
            ),
        )

    # SEO files
    urls = [f"{LIB}/", f"{LIB}/search.html"]
    urls += [f"{LIB}/c/{c.slug}.html" for c in cats]
    urls += [f"{LIB}/m/{m.slug}.html" for m in mechs]
    write(
        OUT / "sitemap.xml",
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(f"<url><loc>{u}</loc><changefreq>weekly</changefreq></url>" for u in urls)
        + "\n</urlset>\n",
    )
    write(
        OUT / "robots.txt",
        f"User-agent: *\nAllow: /\nSitemap: {LIB}/sitemap.xml\n",
    )
    write(
        OUT / "humans.txt",
        "/* TEAM */\nSite: Mechanics Library\nCraft: game-design reference\n",
    )

    # Patch root docs index + network map
    root_index = ROOT / "docs" / "index.html"
    if root_index.exists():
        text = root_index.read_text(encoding="utf-8")
        if 'href="library/"' not in text:
            text = text.replace(
                '<a class="card" href="digest/">',
                '<a class="card" href="library/"><strong>Библиотека механик</strong><span>Каталог карточек с определениями и примерами</span></a>\n    <a class="card" href="digest/">',
                1,
            )
            # fix duplicate strong if replace hit weird - rewrite fully below if needed
            root_index.write_text(text, encoding="utf-8")

    print(f"exported {len(mechs)} mechanics + {len(cats)} categories -> {OUT}")


if __name__ == "__main__":
    main()
