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
.shelf-rail{display:grid;grid-template-columns:auto 1fr auto;gap:.4rem;align-items:center;margin:0 0 1.6rem}
.shelf-track{display:flex;gap:.85rem;overflow-x:auto;scroll-snap-type:x mandatory;padding:.2rem .1rem .7rem;scrollbar-width:thin}
.shelf-card{flex:0 0 min(280px,78vw);scroll-snap-align:start;background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:1rem;display:flex;flex-direction:column;gap:.55rem}
.shelf-card a{text-decoration:none;color:inherit;flex:1}
.signal-lab,.compare-tray{margin:1.2rem 0 1.6rem}
.signal-lab{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:1rem 1.1rem}
.signal-actions{display:flex;gap:.5rem;flex-wrap:wrap}.signal-log{font-family:var(--mono);color:var(--accent-2);font-size:.92rem}
.compare-tray{position:fixed;left:50%;bottom:1rem;transform:translateX(-50%);z-index:40;width:min(640px,calc(100% - 1.5rem));background:rgba(16,20,24,.92);color:#f4f6f8;border-radius:14px;padding:.75rem 1rem}
.compare-chip{color:#9ec5ff;text-decoration:none;font-weight:650}
.btn{font:inherit;border:1px solid var(--line);background:#fff;border-radius:8px;padding:.4rem .75rem;cursor:pointer}
.btn.tiny{font-size:.82rem}.btn.ghost{background:transparent}
"""

INTERACT_JS = r"""
(function(){
  const KEY='ml-compare';
  const read=()=>{try{return JSON.parse(localStorage.getItem(KEY)||'[]')}catch{return[]}};
  const write=(list)=>{localStorage.setItem(KEY,JSON.stringify(list.slice(0,2)));render()};
  function render(){
    const tray=document.getElementById('compare-tray'); if(!tray) return;
    const list=read(); if(!list.length){tray.hidden=true;return}
    tray.hidden=false;
    tray.innerHTML='<div><strong>Сравнение</strong> '+list.map(i=>'<a class="compare-chip" href="'+i.url+'">'+i.title+'</a>').join(' · ')+
      (list.length===2?' <button type="button" class="btn tiny" id="compare-open">Рядом</button>':'')+
      ' <button type="button" class="btn tiny ghost" id="compare-clear">Очистить</button></div>';
    const c=document.getElementById('compare-clear'); if(c) c.onclick=()=>write([]);
    const o=document.getElementById('compare-open'); if(o) o.onclick=()=>{const [a,b]=read(); if(a) window.open(a.url,'_blank'); if(b) setTimeout(()=>window.open(b.url,'_blank'),200)};
  }
  function bindCompare(){
    document.querySelectorAll('[data-compare]').forEach(btn=>{
      btn.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();
        const item={title:btn.getAttribute('data-title')||'Карточка',url:btn.getAttribute('data-url')||'#'};
        const list=read().filter(x=>x.url!==item.url); list.push(item); write(list); btn.classList.add('is-on');
      });
    });
  }
  function initSignal(){
    const root=document.getElementById('signal-lab'); if(!root) return;
    const warn=root.querySelector('[data-warn]'), hit=root.querySelector('[data-hit]');
    const lag=root.querySelector('#signal-lag'), lagOut=root.querySelector('#signal-lag-out'), log=root.querySelector('[data-log]');
    let armed=false, at=0;
    const sync=()=>{lagOut.textContent=lag.value+' мс'}; lag.addEventListener('input',sync); sync();
    warn.onclick=()=>{armed=true;at=performance.now();log.textContent='Намёк дан. Ждём удар…'};
    hit.onclick=()=>{
      if(!armed){log.textContent='Сначала дайте намёк — иначе удар внезапный.';return}
      const d=Math.round(performance.now()-at); armed=false;
      log.textContent=d<Number(lag.value)?('Удар через '+d+' мс. Слишком рано.'):('Удар через '+d+' мс. Окно честное.');
    };
  }
  function initShelf(){
    const track=document.querySelector('[data-shelf-slider]'); if(!track) return;
    const prev=document.querySelector('[data-shelf-prev]'), next=document.querySelector('[data-shelf-next]');
    const step=()=>Math.min(track.clientWidth*0.8,320);
    if(prev) prev.onclick=()=>track.scrollBy({left:-step(),behavior:'smooth'});
    if(next) next.onclick=()=>track.scrollBy({left:step(),behavior:'smooth'});
  }
  document.addEventListener('DOMContentLoaded',()=>{
    if(!document.getElementById('compare-tray')){
      const t=document.createElement('div'); t.id='compare-tray'; t.className='compare-tray'; t.hidden=true; document.body.appendChild(t);
    }
    bindCompare(); render(); initSignal(); initShelf();
  });
})();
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
<script defer src="{LIB}/interact.js"></script>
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
    write(OUT / "interact.js", INTERACT_JS)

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
        f'<article class="shelf-card"><a href="{LIB}/m/{escape(m.slug)}.html"><div class="kicker">{escape(m.category.name)} · {escape(m.get_complexity_display())}</div><h3>{escape(m.title)}</h3><p>{escape(m.one_liner or "")}</p></a>'
        f'<button type="button" class="btn tiny" data-compare data-title="{escape(m.title)}" data-url="{LIB}/m/{escape(m.slug)}.html">Сравнить</button></article>'
        for m in featured
    )
    home = f"""
<section class="hero">
  <h1>Библиотека механик</h1>
  <p>Открытый каталог игровых, дизайнерских и сюжетных механик. {len(mechs)} карточек с определениями, примерами и связями.</p>
  <form class="search" action="{LIB}/search.html" method="get">
    <input type="search" name="q" id="q" placeholder="Найти механику…">
  </form>
</section>
<h2 class="section-title">Полки</h2>
<div class="grid">{cat_cards}</div>
<section class="signal-lab" id="signal-lab">
  <h2>Лаборатория сигнала</h2>
  <p>Сначала намёк, потом удар. Подберите задержку — так руками проверяют telegraphing.</p>
  <label>Окно <input type="range" id="signal-lag" min="200" max="1200" step="50" value="450"> <span id="signal-lag-out"></span></label>
  <div class="signal-actions">
    <button type="button" class="btn" data-warn>Дать намёк</button>
    <button type="button" class="btn" data-hit>Удар</button>
  </div>
  <p class="signal-log" data-log>Ждём намёк…</p>
</section>
<h2 class="section-title">Из каталога</h2>
<div class="shelf-rail">
  <button type="button" class="btn tiny" data-shelf-prev>←</button>
  <div class="shelf-track" data-shelf-slider>{feat_cards}</div>
  <button type="button" class="btn tiny" data-shelf-next>→</button>
</div>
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
    box.innerHTML = hits.map(m => `<article class="card"><a href="${{base}}/m/${{m.slug}}.html"><div class="kicker">${{m.category}}</div><h3>${{m.title}}</h3><p>${{m.one_liner}}</p></a><button type="button" class="btn tiny" data-compare data-title="${{m.title}}" data-url="${{base}}/m/${{m.slug}}.html">Сравнить</button></article>`).join('') || '<p>Ничего не найдено.</p>';
    document.querySelectorAll('[data-compare]').forEach(btn=>{{
      btn.onclick=e=>{{e.preventDefault();e.stopPropagation();const item={{title:btn.dataset.title,url:btn.dataset.url}};const KEY='ml-compare';let list=[];try{{list=JSON.parse(localStorage.getItem(KEY)||'[]')}}catch{{}}list=list.filter(x=>x.url!==item.url);list.push(item);localStorage.setItem(KEY,JSON.stringify(list.slice(0,2)));location.reload();}};
    }});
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
  <p><button type="button" class="btn tiny" data-compare data-title="{escape(m.title)}" data-url="{LIB}/m/{escape(m.slug)}.html">Сравнить с другой</button></p>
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
