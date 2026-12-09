"""Build the thematic satellite sites (news / journal / fieldnotes)."""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAP = json.loads((ROOT / "network" / "site_map.json").read_text(encoding="utf-8"))
OUT = ROOT / "network" / "dist"
TODAY = date.today().isoformat()

# Absolute URLs for cross-linking.
# MODE: local | pages | prod
import os

MODE = os.environ.get("NETWORK_URL_MODE", "local")


def url_for(site_id: str) -> str:
    if site_id == "library":
        node = MAP["hub"]
    else:
        node = next(s for s in MAP["sites"] if s["id"] == site_id)
    key = {"local": "local_url", "pages": "pages_url", "prod": "prod_url"}.get(MODE, "local_url")
    return node.get(key) or node["local_url"]


def network_nav(current: str) -> str:
    items = [("library", MAP["hub"]["name_ru"])] + [
        (s["id"], s["name_ru"]) for s in MAP["sites"]
    ]
    links = []
    for sid, label in items:
        cls = ' class="is-current"' if sid == current else ""
        links.append(f'<a href="{url_for(sid)}"{cls}>{label}</a>')
    return '<nav class="net-nav" aria-label="Сеть сайтов">' + " · ".join(links) + "</nav>"


def shell(site_id: str, title: str, description: str, body: str, accent: str) -> str:
    node = MAP["hub"] if site_id == "library" else next(s for s in MAP["sites"] if s["id"] == site_id)
    canon = url_for(site_id)
    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="robots" content="index,follow">
  <link rel="canonical" href="{canon}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{canon}">
  <meta property="og:locale" content="ru_RU">
  <meta name="twitter:card" content="summary">
  <link rel="stylesheet" href="site.css">
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "WebSite",
    "name": "{node['name_ru']}",
    "url": "{canon}",
    "description": "{description}",
    "inLanguage": ["ru", "en"],
    "isPartOf": {{
      "@type": "WebSite",
      "name": "Mechanics Library Network",
      "url": "{url_for('library')}"
    }}
  }}
  </script>
</head>
<body data-accent="{accent}">
  <header class="top">
    <a class="brand" href="index.html">{node['name_ru']}</a>
    {network_nav(site_id)}
  </header>
  <main class="wrap">
{body}
  </main>
  <footer class="foot">
    <p>Часть сети <a href="{url_for('library')}">Библиотеки механик</a>. Обновлено {TODAY}.</p>
    <p class="foot-links">
      <a href="sitemap.xml">Sitemap</a> ·
      <a href="robots.txt">robots.txt</a> ·
      <a href="humans.txt">humans.txt</a>
    </p>
  </footer>
</body>
</html>
"""


DIGEST_CSS = """
:root {
  --ink: #142033;
  --muted: #5b6b7c;
  --paper: #eef2f6;
  --card: #ffffff;
  --line: #c9d3de;
  --accent: #0f6a6a;
  --spot: #c45c26;
  --serif: "Iowan Old Style", "Palatino Linotype", Palatino, "Book Antiqua", serif;
  --sans: "Segoe UI", "Helvetica Neue", sans-serif;
}
*{box-sizing:border-box}
body{
  margin:0; color:var(--ink); font:16px/1.55 var(--sans);
  background:
    radial-gradient(1200px 500px at 10% -10%, #d9e7ef 0%, transparent 55%),
    linear-gradient(180deg, #dfe7ee 0%, var(--paper) 38%, #f7f9fb 100%);
  min-height:100vh;
}
.top,.wrap,.foot{width:min(980px, calc(100% - 2rem)); margin-inline:auto}
.top{display:flex; flex-wrap:wrap; gap:.8rem 1.2rem; align-items:baseline; padding:1.2rem 0 .6rem}
.brand{font-family:var(--serif); font-size:1.55rem; font-weight:700; color:var(--ink); text-decoration:none; letter-spacing:-.02em}
.net-nav{font-size:.92rem; color:var(--muted)}
.net-nav a{color:var(--ink); text-decoration:none; border-bottom:1px solid transparent}
.net-nav a:hover,.net-nav a.is-current{border-bottom-color:var(--accent); color:var(--accent)}
.hero{padding:1.4rem 0 1.8rem}
.hero h1{font-family:var(--serif); font-size:clamp(2rem, 4vw, 3rem); line-height:1.1; margin:0 0 .7rem; letter-spacing:-.03em; max-width:16ch}
.hero p{max-width:42rem; color:var(--muted); margin:0; font-size:1.08rem}
.kicker{font-size:.78rem; letter-spacing:.08em; text-transform:uppercase; color:var(--spot); font-weight:700; margin:0 0 .55rem}
.grid{display:grid; gap:1rem; margin:1.2rem 0 2rem}
@media(min-width:760px){.grid{grid-template-columns:1.35fr .9fr}}
.story{
  background:var(--card); border:1px solid var(--line); border-radius:4px;
  padding:1.15rem 1.2rem 1.25rem; box-shadow:0 10px 30px rgba(20,32,51,.05);
}
.story h2{font-family:var(--serif); font-size:1.45rem; margin:.2rem 0 .55rem; letter-spacing:-.02em}
.story h2 a{color:inherit; text-decoration:none}
.story .meta{font-size:.82rem; color:var(--muted); margin-bottom:.55rem}
.story p{margin:0; color:#243246}
.side .story{background:transparent; box-shadow:none; border-left:3px solid var(--accent); border-radius:0; padding-left:1rem}
.panel{margin:1.5rem 0 2rem; padding:1.1rem 1.2rem; border-top:1px solid var(--line); border-bottom:1px solid var(--line)}
.panel h2{font-family:var(--serif); margin:0 0 .6rem; font-size:1.3rem}
.panel ul{margin:0; padding-left:1.1rem}
.panel a{color:var(--accent)}
.foot{padding:1.5rem 0 2.2rem; color:var(--muted); font-size:.9rem}
.foot a{color:var(--ink)}
.article-body{max-width:40rem}
.article-body h1{font-family:var(--serif); font-size:clamp(1.8rem,3.5vw,2.5rem); letter-spacing:-.02em}
.article-body p{font-size:1.05rem}
.article-body .lede{font-size:1.18rem; color:var(--muted)}
"""

JOURNAL_CSS = """
:root {
  --ink: #1c1814;
  --muted: #6a5f54;
  --paper: #f3ebe1;
  --card: #fffaf4;
  --line: #ddcfc0;
  --accent: #1f6f5b;
  --spot: #8a3b12;
  --display: "Georgia", "Times New Roman", serif;
  --body: "Segoe UI", "Helvetica Neue", sans-serif;
}
*{box-sizing:border-box}
body{
  margin:0; color:var(--ink); font:17px/1.65 var(--body);
  background:
    linear-gradient(135deg, rgba(31,111,91,.08), transparent 40%),
    radial-gradient(900px 420px at 90% 0%, #e7d3b8 0%, transparent 50%),
    var(--paper);
  min-height:100vh;
}
.top,.wrap,.foot{width:min(860px, calc(100% - 2rem)); margin-inline:auto}
.top{display:flex; flex-wrap:wrap; gap:.8rem 1.2rem; align-items:baseline; padding:1.35rem 0 .5rem}
.brand{font-family:var(--display); font-size:1.45rem; font-weight:700; text-decoration:none; color:var(--ink)}
.net-nav{font-size:.9rem; color:var(--muted)}
.net-nav a{color:var(--ink); text-decoration:none; border-bottom:1px solid transparent}
.net-nav a:hover,.net-nav a.is-current{border-bottom-color:var(--accent); color:var(--accent)}
.hero{padding:1.6rem 0 1.2rem; border-bottom:1px solid var(--line); margin-bottom:1.4rem}
.hero h1{font-family:var(--display); font-size:clamp(2.1rem, 4.5vw, 3.2rem); line-height:1.05; margin:0 0 .75rem; max-width:14ch; letter-spacing:-.03em}
.hero p{margin:0; max-width:36rem; color:var(--muted)}
.essay{
  background:var(--card); border:1px solid var(--line); border-radius:18px;
  padding:1.35rem 1.4rem 1.5rem; margin:0 0 1.1rem;
}
.essay h2{font-family:var(--display); font-size:1.55rem; margin:0 0 .45rem; letter-spacing:-.02em}
.essay h2 a{color:inherit; text-decoration:none}
.essay .meta{color:var(--muted); font-size:.86rem; margin-bottom:.7rem}
.essay p{margin:0; color:#2a241e}
.related{margin:2rem 0; padding:1rem 0; border-top:1px solid var(--line)}
.related h2{font-family:var(--display); font-size:1.25rem}
.related a{color:var(--accent)}
.foot{padding:1.4rem 0 2.2rem; color:var(--muted); font-size:.9rem}
.foot a{color:var(--ink)}
.article-body{padding:0 0 2rem}
.article-body h1{font-family:var(--display); font-size:clamp(1.9rem,3.6vw,2.7rem); letter-spacing:-.02em; line-height:1.12}
.article-body .lede{font-size:1.2rem; color:var(--muted)}
.article-body p{max-width:38rem}
"""

FIELD_CSS = """
:root {
  --ink: #111816;
  --muted: #5d6a64;
  --paper: #edf2ef;
  --card: #f7faf8;
  --line: #c5d2cb;
  --accent: #b45309;
  --spot: #0f766e;
  --mono: "Cascadia Mono", "Consolas", "Liberation Mono", monospace;
  --sans: "Segoe UI", "Helvetica Neue", sans-serif;
}
*{box-sizing:border-box}
body{
  margin:0; color:var(--ink); font:16px/1.55 var(--sans);
  background:
    repeating-linear-gradient(0deg, transparent, transparent 23px, rgba(17,24,22,.04) 24px),
    linear-gradient(180deg, #d9e4de 0%, var(--paper) 30%, #f5f8f6 100%);
  min-height:100vh;
}
.top,.wrap,.foot{width:min(920px, calc(100% - 2rem)); margin-inline:auto}
.top{display:flex; flex-wrap:wrap; gap:.8rem 1.2rem; align-items:baseline; padding:1.15rem 0 .55rem}
.brand{font-family:var(--mono); font-size:1.05rem; font-weight:700; letter-spacing:.02em; text-decoration:none; color:var(--ink)}
.net-nav{font-size:.9rem; color:var(--muted)}
.net-nav a{color:var(--ink); text-decoration:none; border-bottom:1px solid transparent}
.net-nav a:hover,.net-nav a.is-current{border-bottom-color:var(--accent); color:var(--accent)}
.hero{padding:1.2rem 0 1.4rem}
.hero h1{font-size:clamp(1.85rem, 3.8vw, 2.6rem); margin:0 0 .6rem; letter-spacing:-.03em; max-width:18ch}
.hero p{margin:0; color:var(--muted); max-width:40rem}
.drill{
  border:1px solid var(--line); background:var(--card); border-radius:10px;
  padding:1.05rem 1.15rem 1.15rem; margin:0 0 .9rem;
}
.drill h2{margin:0 0 .35rem; font-size:1.2rem}
.drill h2 a{color:inherit; text-decoration:none}
.drill .meta{font-family:var(--mono); font-size:.75rem; color:var(--spot); margin-bottom:.55rem}
.drill p{margin:0}
.drill ol{margin:.55rem 0 0; padding-left:1.2rem}
.bridge{margin:1.6rem 0; padding:1rem 1.1rem; border-left:4px solid var(--accent); background:rgba(180,83,9,.06)}
.bridge a{color:var(--accent); font-weight:700}
.foot{padding:1.4rem 0 2.2rem; color:var(--muted); font-size:.9rem}
.foot a{color:var(--ink)}
.article-body h1{font-size:clamp(1.7rem,3.4vw,2.3rem); letter-spacing:-.02em}
"""


def write_seo(folder: Path, base: str) -> None:
    (folder / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {base}sitemap.xml\n",
        encoding="utf-8",
    )
    (folder / "humans.txt").write_text(
        """/* TEAM */
Craft: game-design writing
Site: Mechanics Library Network

/* SITE */
Standards: HTML5, CSS
Languages: ru, en
*/
""",
        encoding="utf-8",
    )


def build_digest() -> None:
    folder = OUT / "digest"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "site.css").write_text(DIGEST_CSS, encoding="utf-8")
    articles = [
        {
            "slug": "modes-players-can-read",
            "title": "Режимы, которые игрок читает без туториала",
            "desc": "Как короткая цепочка покой → бой → поиск снимает магию «чёрного ящика» у вражеского ИИ.",
            "body": """
<p class="lede">Игрок не обязан знать слово «конечный автомат». Ему достаточно увидеть, что охранник спокойно патрулирует, потом ищет, потом дерётся.</p>
<p>В карточке <a href="{lib}m/state-machines/">Режимы поведения ИИ</a> это разложено на сцену: маршрут, потеря цели, возврат. Если тестер не может назвать режим вслух — намёков мало, а не «ИИ глупый».</p>
<p>Для дайджеста важна одна практика: каждые несколько секунд спрашивайте «что враг делает сейчас?». Ответ должен быть коротким глаголом, не абзацем.</p>
""".format(lib=url_for("library")),
        },
        {
            "slug": "soft-affinity-without-romance-meters",
            "title": "Мягкая привязанность без романтических шкал",
            "desc": "Когда шкала отношений превращается в таблицу Excel, фантазия умирает первой.",
            "body": """
<p class="lede">Шкала «любит / не любит» удобна в прототипе и вредна в релизе, если она торчит поверх мира.</p>
<p>Смотрите соседние карточки вроде <a href="{lib}m/soft-affinity-meter/">Привязанность: мягкая шкала</a> и смежные арены. Игроку нужен жест, реплика, доступ в комнату — не процент.</p>
<p>Хороший тест: уберите UI. Осталась ли история отношений читаемой через сцену?</p>
""".format(lib=url_for("library")),
        },
        {
            "slug": "loop-that-survives-a-battle-pass",
            "title": "Петля, которая выживает под боевым пропуском",
            "desc": "Если 40 секунд геймплея пустые, сезонный контент только маскирует дыру.",
            "body": """
<p class="lede">Сезонная обёртка не чинит скуку в коротком повторе. Она её продаёт дороже.</p>
<p>Начните с <a href="{lib}m/core-loop/">Core Loop</a>: глагол, ответ системы, маленький рост. Потом уже вешайте мета.</p>
""",
        },
    ]
    lead = articles[0]
    side = articles[1:]
    body = f"""
  <section class="hero">
    <p class="kicker">Новости и заметки</p>
    <h1>{MAP['sites'][0]['name_ru']}</h1>
    <p>{MAP['sites'][0]['tagline_ru']}</p>
  </section>
  <div class="grid">
    <article class="story">
      <div class="meta">{TODAY} · главная заметка</div>
      <h2><a href="{lead['slug']}.html">{lead['title']}</a></h2>
      <p>{lead['desc']}</p>
    </article>
    <div class="side">
      {''.join(f'<article class="story"><div class="meta">коротко</div><h2><a href="{a["slug"]}.html">{a["title"]}</a></h2><p>{a["desc"]}</p></article>' for a in side)}
    </div>
  </div>
  <section class="panel">
    <h2>В сети</h2>
    <ul>
      <li><a href="{url_for('journal')}">Журнал дизайна</a> — длинные разборы</li>
      <li><a href="{url_for('fieldnotes')}">Полевые заметки</a> — упражнения на сессию</li>
      <li><a href="{url_for('library')}">Библиотека механик</a> — карточки для цитирования</li>
    </ul>
  </section>
"""
    (folder / "index.html").write_text(
        shell("digest", f"{MAP['sites'][0]['name_ru']} — новости о механиках", MAP["sites"][0]["tagline_ru"], body, "teal"),
        encoding="utf-8",
    )
    for a in articles:
        art = f"""
  <article class="article-body">
    <p class="kicker"><a href="index.html">← Дайджест</a></p>
    <h1>{a['title']}</h1>
    <p class="meta">{TODAY}</p>
    {a['body']}
    <p>Читать дальше в <a href="{url_for('journal')}">журнале</a> или открыть карточки в <a href="{url_for('library')}">библиотеке</a>.</p>
  </article>
"""
        (folder / f"{a['slug']}.html").write_text(
            shell("digest", f"{a['title']} — Дайджест механик", a["desc"], art, "teal"),
            encoding="utf-8",
        )
    urls = [url_for("digest")] + [f"{url_for('digest')}{a['slug']}.html" for a in articles]
    (folder / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(f"<url><loc>{u}</loc><changefreq>weekly</changefreq></url>" for u in urls)
        + "\n</urlset>\n",
        encoding="utf-8",
    )
    write_seo(folder, url_for("digest"))


def build_journal() -> None:
    folder = OUT / "journal"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "site.css").write_text(JOURNAL_CSS, encoding="utf-8")
    essays = [
        {
            "slug": "teaching-risk-in-one-room",
            "title": "Как научить риску в одной комнате",
            "desc": "Эссе о цене ошибки, которую игрок чувствует телом, а не читает в тултипе.",
            "body": """
<p class="lede">Риск без читаемой награды — это просто шум. Награда без риска — витрина.</p>
<p>Возьмите комнату. Одна угроза, один ресурс, один явный выход. Если игрок после двух попыток не может сказать, за что он платит, комната врёт.</p>
<p>В библиотеке рядом лежат <a href="{lib}search/?q=risk">карточки про риск</a> и петли. Журналу важнее сцена: где игрок останавливается, где ускоряется, где врёт себе «ещё разок».</p>
<p>Напишите на стикере три слова: страх, цена, обещание. Если одно слово не про иллюстрируется геометрией комнаты — чините пространство, не UI.</p>
""".format(lib=url_for("library")),
        },
        {
            "slug": "when-cliches-are-useful",
            "title": "Когда клише полезны",
            "desc": "Клише — не враг. Враг — клише, которое притворяется озарением.",
            "body": """
<p class="lede">Игрок уже знает «охранник патрулирует». Это стартовая точка, а не финал дизайна.</p>
<p>Полезное клише экономит обучение. Вредное клише крадёт удивление и оставляет пустую сцену. В карточках библиотеки блок «Клише» как раз для этого: назвать штамп вслух, потом инвертировать.</p>
<p>Практика: выпишите штамп за 30 секунд. Потом запретите себе его на один прототип. Что останется от фантазии?</p>
""",
        },
    ]
    body = f"""
  <section class="hero">
    <h1>{MAP['sites'][1]['name_ru']}</h1>
    <p>{MAP['sites'][1]['tagline_ru']}</p>
  </section>
  {''.join(f'<article class="essay"><div class="meta">{TODAY} · эссе</div><h2><a href="{e["slug"]}.html">{e["title"]}</a></h2><p>{e["desc"]}</p></article>' for e in essays)}
  <section class="related">
    <h2>Рядом в сети</h2>
    <p><a href="{url_for('digest')}">Дайджест</a> ловит короткое. <a href="{url_for('fieldnotes')}">Полевые заметки</a> переводят эссе в упражнение. <a href="{url_for('library')}">Библиотека</a> держит определения.</p>
  </section>
"""
    (folder / "index.html").write_text(
        shell("journal", f"{MAP['sites'][1]['name_ru']} — статьи о дизайне игр", MAP["sites"][1]["tagline_ru"], body, "forest"),
        encoding="utf-8",
    )
    for e in essays:
        art = f"""
  <article class="article-body">
    <p><a href="index.html">← Журнал</a></p>
    <h1>{e['title']}</h1>
    <p class="lede">{e['desc']}</p>
    {e['body']}
  </article>
"""
        (folder / f"{e['slug']}.html").write_text(
            shell("journal", f"{e['title']} — Журнал дизайна", e["desc"], art, "forest"),
            encoding="utf-8",
        )
    urls = [url_for("journal")] + [f"{url_for('journal')}{e['slug']}.html" for e in essays]
    (folder / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(f"<url><loc>{u}</loc><changefreq>monthly</changefreq></url>" for u in urls)
        + "\n</urlset>\n",
        encoding="utf-8",
    )
    write_seo(folder, url_for("journal"))


def build_fieldnotes() -> None:
    folder = OUT / "fieldnotes"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "site.css").write_text(FIELD_CSS, encoding="utf-8")
    drills = [
        {
            "slug": "five-minute-mode-audit",
            "title": "Аудит режимов за 5 минут",
            "desc": "Студийный чеклист: назвать режим, показать намёк, сломать сцену.",
            "steps": [
                "Выберите одного врага или NPC.",
                "Назовите 3 режима одним глаголом каждый.",
                "Для каждого режима — один видимый намёк (поза, звук, свет).",
                "Сломайте сцену (стан, отвлечение). Куда ИИ возвращается?",
                "Сверьте с карточкой режимов в библиотеке.",
            ],
            "link": "m/state-machines/",
        },
        {
            "slug": "sticker-loop",
            "title": "Петля на трёх стикерах",
            "desc": "Действие / ответ / рост — без UI и без мета-прогрессии.",
            "steps": [
                "Стикер 1: глагол игрока.",
                "Стикер 2: что отвечает мир за 1 секунду.",
                "Стикер 3: что становится чуть лучше.",
                "Сыграйте 90 секунд. Если скука раньше — чините глагол.",
                "Только потом думайте о сезоне и боевом пропуске.",
            ],
            "link": "m/core-loop/",
        },
        {
            "slug": "cliche-invert",
            "title": "Инверсия клише",
            "desc": "Выписать штамп, запретить его, найти оставшуюся фантазию.",
            "steps": [
                "Выпишите клише механики одной строкой.",
                "Запретите себе этот ход на прототип дня.",
                "Спросите: что игрок всё ещё должен понять?",
                "Сделайте один намёк без текста.",
                "Сравните с блоком «Клише» на карточке библиотеки.",
            ],
            "link": "search/?q=cliche",
        },
    ]
    cards = []
    for d in drills:
        steps = "".join(f"<li>{s}</li>" for s in d["steps"])
        cards.append(
            f"""<article class="drill">
  <div class="meta">DRILL · {TODAY}</div>
  <h2><a href="{d['slug']}.html">{d['title']}</a></h2>
  <p>{d['desc']}</p>
  <ol>{steps}</ol>
</article>"""
        )
    body = f"""
  <section class="hero">
    <h1>{MAP['sites'][2]['name_ru']}</h1>
    <p>{MAP['sites'][2]['tagline_ru']}</p>
  </section>
  {''.join(cards)}
  <aside class="bridge">
    Определения и связи — в <a href="{url_for('library')}">библиотеке</a>.
    Свежие наблюдения — в <a href="{url_for('digest')}">дайджесте</a>.
    Развёрнутый разбор — в <a href="{url_for('journal')}">журнале</a>.
  </aside>
"""
    (folder / "index.html").write_text(
        shell("fieldnotes", f"{MAP['sites'][2]['name_ru']} — упражнения для студии", MAP["sites"][2]["tagline_ru"], body, "amber"),
        encoding="utf-8",
    )
    for d in drills:
        steps = "".join(f"<li>{s}</li>" for s in d["steps"])
        art = f"""
  <article class="article-body">
    <p><a href="index.html">← Полевые заметки</a></p>
    <h1>{d['title']}</h1>
    <p>{d['desc']}</p>
    <ol>{steps}</ol>
    <p class="bridge">Карточка: <a href="{url_for('library')}{d['link']}">{url_for('library')}{d['link']}</a></p>
  </article>
"""
        (folder / f"{d['slug']}.html").write_text(
            shell("fieldnotes", f"{d['title']} — Полевые заметки", d["desc"], art, "amber"),
            encoding="utf-8",
        )
    urls = [url_for("fieldnotes")] + [f"{url_for('fieldnotes')}{d['slug']}.html" for d in drills]
    (folder / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(f"<url><loc>{u}</loc><changefreq>weekly</changefreq></url>" for u in urls)
        + "\n</urlset>\n",
        encoding="utf-8",
    )
    write_seo(folder, url_for("fieldnotes"))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    build_digest()
    build_journal()
    build_fieldnotes()
    print(f"built network sites -> {OUT}")


if __name__ == "__main__":
    main()
