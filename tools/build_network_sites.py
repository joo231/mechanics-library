"""Build thematic satellite sites for the Mechanics Library network."""

from __future__ import annotations

import json
import os
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAP = json.loads((ROOT / "network" / "site_map.json").read_text(encoding="utf-8"))
OUT = ROOT / "network" / "dist"
TODAY = date.today().isoformat()
MODE = os.environ.get("NETWORK_URL_MODE", "local")

SITE_BY_ID = {s["id"]: s for s in MAP["sites"]}
SITE_BY_ID["library"] = MAP["hub"]


def url_for(site_id: str) -> str:
    node = SITE_BY_ID[site_id]
    key = {"local": "local_url", "pages": "pages_url", "prod": "prod_url"}.get(MODE, "local_url")
    return node.get(key) or node["local_url"]


def lib_card(slug: str) -> str:
    base = url_for("library")
    if MODE == "pages" or "/library" in base.rstrip("/"):
        return f"{base.rstrip('/')}/m/{slug}.html"
    return f"{base.rstrip('/')}/m/{slug}/"


def lib_search(q: str) -> str:
    base = url_for("library")
    if MODE == "pages" or "/library" in base.rstrip("/"):
        return f"{base.rstrip('/')}/search.html?q={q}"
    return f"{base.rstrip('/')}/search/?q={q}"


def network_nav(current: str) -> str:
    items = [("library", MAP["hub"]["name_ru"])] + [(s["id"], s["name_ru"]) for s in MAP["sites"]]
    links = []
    for sid, label in items:
        cls = ' class="is-current"' if sid == current else ""
        links.append(f'<a href="{url_for(sid)}"{cls}>{label}</a>')
    return '<nav class="net-nav" aria-label="Сеть сайтов">' + " · ".join(links) + "</nav>"


def shell(site_id: str, title: str, description: str, body: str, accent: str, canonical: str | None = None) -> str:
    node = SITE_BY_ID[site_id]
    canon = canonical or url_for(site_id)
    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="robots" content="index,follow">
  <link rel="canonical" href="{canon}">
  <meta property="og:type" content="article">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{canon}">
  <meta property="og:locale" content="ru_RU">
  <meta name="twitter:card" content="summary">
  <link rel="stylesheet" href="site.css">
  <script defer src="site.js"></script>
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "WebPage",
    "name": "{title}",
    "url": "{canon}",
    "description": "{description}",
    "inLanguage": "ru",
    "isPartOf": {{
      "@type": "WebSite",
      "name": "{node['name_ru']}",
      "url": "{url_for(site_id)}"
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


NETWORK_JS = r"""
(function () {
  function initSliders() {
    document.querySelectorAll("[data-slider]").forEach((root) => {
      const track = root.querySelector("[data-track]");
      const prev = root.querySelector("[data-prev]");
      const next = root.querySelector("[data-next]");
      if (!track) return;
      const step = () => Math.min(track.clientWidth * 0.85, 340);
      if (prev) prev.onclick = () => track.scrollBy({ left: -step(), behavior: "smooth" });
      if (next) next.onclick = () => track.scrollBy({ left: step(), behavior: "smooth" });
    });
  }
  function initTensionLab() {
    const root = document.getElementById("tension-lab");
    if (!root) return;
    const risk = root.querySelector("#risk");
    const reward = root.querySelector("#reward");
    const out = root.querySelector("[data-out]");
    const paint = () => {
      const r = Number(risk.value);
      const w = Number(reward.value);
      const ratio = (w / Math.max(r, 1)).toFixed(2);
      let verdict = "Скучная витрина: награда слишком дешёвая.";
      if (r >= 6 && w >= 6 && Math.abs(r - w) <= 2) verdict = "Читаемый риск: цена и приз спорят на равных.";
      else if (r > w + 2) verdict = "Страх без приза: игрок уйдёт в безопасный маршрут.";
      else if (w > r + 2) verdict = "Витрина: приз есть, решения нет.";
      out.textContent = "Отношение награда/риск = " + ratio + ". " + verdict;
    };
    risk.addEventListener("input", paint);
    reward.addEventListener("input", paint);
    paint();
  }
  function initSignalBeat() {
    const root = document.getElementById("signal-beat");
    if (!root) return;
    const lag = root.querySelector("#beat-lag");
    const label = root.querySelector("#beat-lag-out");
    const warn = root.querySelector("[data-warn]");
    const hit = root.querySelector("[data-hit]");
    const log = root.querySelector("[data-log]");
    let armed = false;
    let at = 0;
    const sync = () => { label.textContent = lag.value + " мс"; };
    lag.addEventListener("input", sync); sync();
    warn.onclick = () => { armed = true; at = performance.now(); log.textContent = "Намёк дан."; };
    hit.onclick = () => {
      if (!armed) { log.textContent = "Сначала намёк."; return; }
      const d = Math.round(performance.now() - at);
      armed = false;
      log.textContent = d < Number(lag.value)
        ? ("Удар через " + d + " мс — рано, игрок не успел.")
        : ("Удар через " + d + " мс — окно честное.");
    };
  }
  document.addEventListener("DOMContentLoaded", () => {
    initSliders();
    initTensionLab();
    initSignalBeat();
  });
})();
"""


SHARED_WIDGET_CSS = """
.rail{display:grid;grid-template-columns:auto 1fr auto;gap:.4rem;align-items:center;margin:1rem 0 1.6rem}
.rail-track{display:flex;gap:.8rem;overflow-x:auto;scroll-snap-type:x mandatory;padding:.2rem .1rem .7rem;scrollbar-width:thin}
.rail-card{flex:0 0 min(260px,78vw);scroll-snap-align:start;background:var(--card,#fff);border:1px solid var(--line,#c9d3de);border-radius:10px;padding:.9rem 1rem;text-decoration:none;color:inherit}
.rail-card h3{margin:.2rem 0 .4rem;font-size:1.05rem}.rail-card p{margin:0;color:var(--muted,#5b6b7c);font-size:.92rem}
.lab{margin:1.2rem 0 1.8rem;padding:1rem 1.1rem;border:1px solid var(--line,#c9d3de);border-radius:12px;background:rgba(255,255,255,.55)}
.lab label{display:block;margin:.45rem 0;color:var(--muted,#5b6b7c)}.lab input[type=range]{width:min(280px,80%);vertical-align:middle}
.lab .actions{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:.6rem}
.lab button{font:inherit;border:1px solid var(--line,#c9d3de);background:#fff;border-radius:8px;padding:.45rem .8rem;cursor:pointer}
.lab .out{margin:.7rem 0 0;font-family:ui-monospace,Consolas,monospace;font-size:.9rem}
"""


def write_seo(folder: Path, base: str) -> None:
    (folder / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {base}sitemap.xml\n",
        encoding="utf-8",
    )
    (folder / "humans.txt").write_text(
        "/* TEAM */\nCraft: game-design writing\nSite: Mechanics Library Network\n",
        encoding="utf-8",
    )
    (folder / "site.js").write_text(NETWORK_JS, encoding="utf-8")


def with_widgets(css: str) -> str:
    return css + "\n" + SHARED_WIDGET_CSS


def slider_rail(title: str, cards: list[tuple[str, str, str]]) -> str:
    items = "".join(
        f'<a class="rail-card" href="{href}"><h3>{h}</h3><p>{p}</p></a>' for href, h, p in cards
    )
    return f"""
  <section class="lab" data-slider>
    <h2>{title}</h2>
    <div class="rail">
      <button type="button" data-prev aria-label="Назад">←</button>
      <div class="rail-track" data-track>{items}</div>
      <button type="button" data-next aria-label="Вперёд">→</button>
    </div>
  </section>
"""


def tension_lab() -> str:
    return """
  <section class="lab" id="tension-lab">
    <h2>Лаборатория риска</h2>
    <p>Потяните ползунки: когда цена и приз спорят, решение живое.</p>
    <label>Риск <input type="range" id="risk" min="1" max="10" value="6"> </label>
    <label>Награда <input type="range" id="reward" min="1" max="10" value="7"> </label>
    <p class="out" data-out></p>
  </section>
"""


def signal_beat() -> str:
    return """
  <section class="lab" id="signal-beat">
    <h2>Ритм намёка</h2>
    <p>Сначала намёк, потом удар. Так проверяют telegraphing на чужом сайте сети.</p>
    <label>Окно <input type="range" id="beat-lag" min="200" max="1200" step="50" value="450"> <span id="beat-lag-out"></span></label>
    <div class="actions">
      <button type="button" data-warn>Намёк</button>
      <button type="button" data-hit>Удар</button>
    </div>
    <p class="out" data-log>Ждём намёк…</p>
  </section>
"""


def write_sitemap(folder: Path, urls: list[str], freq: str = "weekly") -> None:
    (folder / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(f"<url><loc>{u}</loc><changefreq>{freq}</changefreq></url>" for u in urls)
        + "\n</urlset>\n",
        encoding="utf-8",
    )


# --- CSS (kept distinct per site) ---

DIGEST_CSS = Path(__file__).with_name("build_network_sites.py").read_text(encoding="utf-8")  # placeholder replaced below

DIGEST_CSS = """
:root{--ink:#142033;--muted:#5b6b7c;--paper:#eef2f6;--card:#fff;--line:#c9d3de;--accent:#0f6a6a;--spot:#c45c26;--serif:"Iowan Old Style","Palatino Linotype",Palatino,serif;--sans:"Segoe UI","Helvetica Neue",sans-serif}
*{box-sizing:border-box}body{margin:0;color:var(--ink);font:16px/1.55 var(--sans);background:radial-gradient(1200px 500px at 10% -10%,#d9e7ef,transparent 55%),linear-gradient(180deg,#dfe7ee,var(--paper) 38%,#f7f9fb);min-height:100vh}
.top,.wrap,.foot{width:min(980px,calc(100% - 2rem));margin-inline:auto}
.top{display:flex;flex-wrap:wrap;gap:.8rem 1.2rem;align-items:baseline;padding:1.2rem 0 .6rem}
.brand{font-family:var(--serif);font-size:1.55rem;font-weight:700;color:var(--ink);text-decoration:none;letter-spacing:-.02em}
.net-nav{font-size:.86rem;color:var(--muted);line-height:1.6}
.net-nav a{color:var(--ink);text-decoration:none;border-bottom:1px solid transparent}
.net-nav a:hover,.net-nav a.is-current{border-bottom-color:var(--accent);color:var(--accent)}
.hero{padding:1.4rem 0 1.8rem}.hero h1{font-family:var(--serif);font-size:clamp(2rem,4vw,3rem);line-height:1.1;margin:0 0 .7rem;letter-spacing:-.03em;max-width:16ch}
.hero p{max-width:42rem;color:var(--muted);margin:0;font-size:1.08rem}
.kicker{font-size:.78rem;letter-spacing:.08em;text-transform:uppercase;color:var(--spot);font-weight:700;margin:0 0 .55rem}
.grid{display:grid;gap:1rem;margin:1.2rem 0 2rem}@media(min-width:760px){.grid{grid-template-columns:1.35fr .9fr}}
.story{background:var(--card);border:1px solid var(--line);border-radius:4px;padding:1.15rem 1.2rem 1.25rem;box-shadow:0 10px 30px rgba(20,32,51,.05)}
.story h2{font-family:var(--serif);font-size:1.45rem;margin:.2rem 0 .55rem;letter-spacing:-.02em}.story h2 a{color:inherit;text-decoration:none}
.story .meta{font-size:.82rem;color:var(--muted);margin-bottom:.55rem}.story p{margin:0;color:#243246}
.side .story{background:transparent;box-shadow:none;border-left:3px solid var(--accent);border-radius:0;padding-left:1rem}
.panel{margin:1.5rem 0 2rem;padding:1.1rem 1.2rem;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.panel h2{font-family:var(--serif);margin:0 0 .6rem;font-size:1.3rem}.panel ul{margin:0;padding-left:1.1rem}.panel a{color:var(--accent)}
.foot{padding:1.5rem 0 2.2rem;color:var(--muted);font-size:.9rem}.foot a{color:var(--ink)}
.article-body{max-width:40rem}.article-body h1{font-family:var(--serif);font-size:clamp(1.8rem,3.5vw,2.5rem);letter-spacing:-.02em}
.article-body p{font-size:1.05rem}.article-body .lede{font-size:1.18rem;color:var(--muted)}
"""

JOURNAL_CSS = """
:root{--ink:#1c1814;--muted:#6a5f54;--paper:#f3ebe1;--card:#fffaf4;--line:#ddcfc0;--accent:#1f6f5b;--display:Georgia,"Times New Roman",serif;--body:"Segoe UI","Helvetica Neue",sans-serif}
*{box-sizing:border-box}body{margin:0;color:var(--ink);font:17px/1.65 var(--body);background:linear-gradient(135deg,rgba(31,111,91,.08),transparent 40%),radial-gradient(900px 420px at 90% 0%,#e7d3b8,transparent 50%),var(--paper);min-height:100vh}
.top,.wrap,.foot{width:min(860px,calc(100% - 2rem));margin-inline:auto}
.top{display:flex;flex-wrap:wrap;gap:.8rem 1.2rem;align-items:baseline;padding:1.35rem 0 .5rem}
.brand{font-family:var(--display);font-size:1.45rem;font-weight:700;text-decoration:none;color:var(--ink)}
.net-nav{font-size:.86rem;color:var(--muted);line-height:1.6}.net-nav a{color:var(--ink);text-decoration:none;border-bottom:1px solid transparent}
.net-nav a:hover,.net-nav a.is-current{border-bottom-color:var(--accent);color:var(--accent)}
.hero{padding:1.6rem 0 1.2rem;border-bottom:1px solid var(--line);margin-bottom:1.4rem}
.hero h1{font-family:var(--display);font-size:clamp(2.1rem,4.5vw,3.2rem);line-height:1.05;margin:0 0 .75rem;max-width:14ch;letter-spacing:-.03em}
.hero p{margin:0;max-width:36rem;color:var(--muted)}
.essay{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:1.35rem 1.4rem 1.5rem;margin:0 0 1.1rem}
.essay h2{font-family:var(--display);font-size:1.55rem;margin:0 0 .45rem;letter-spacing:-.02em}.essay h2 a{color:inherit;text-decoration:none}
.essay .meta{color:var(--muted);font-size:.86rem;margin-bottom:.7rem}.essay p{margin:0;color:#2a241e}
.related{margin:2rem 0;padding:1rem 0;border-top:1px solid var(--line)}.related h2{font-family:var(--display);font-size:1.25rem}.related a{color:var(--accent)}
.foot{padding:1.4rem 0 2.2rem;color:var(--muted);font-size:.9rem}.foot a{color:var(--ink)}
.article-body{padding:0 0 2rem}.article-body h1{font-family:var(--display);font-size:clamp(1.9rem,3.6vw,2.7rem);letter-spacing:-.02em;line-height:1.12}
.article-body .lede{font-size:1.2rem;color:var(--muted)}.article-body p{max-width:38rem}
"""

FIELD_CSS = """
:root{--ink:#111816;--muted:#5d6a64;--paper:#edf2ef;--card:#f7faf8;--line:#c5d2cb;--accent:#b45309;--spot:#0f766e;--mono:"Cascadia Mono",Consolas,monospace;--sans:"Segoe UI","Helvetica Neue",sans-serif}
*{box-sizing:border-box}body{margin:0;color:var(--ink);font:16px/1.55 var(--sans);background:repeating-linear-gradient(0deg,transparent,transparent 23px,rgba(17,24,22,.04) 24px),linear-gradient(180deg,#d9e4de,var(--paper) 30%,#f5f8f6);min-height:100vh}
.top,.wrap,.foot{width:min(920px,calc(100% - 2rem));margin-inline:auto}
.top{display:flex;flex-wrap:wrap;gap:.8rem 1.2rem;align-items:baseline;padding:1.15rem 0 .55rem}
.brand{font-family:var(--mono);font-size:1.05rem;font-weight:700;letter-spacing:.02em;text-decoration:none;color:var(--ink)}
.net-nav{font-size:.86rem;color:var(--muted);line-height:1.6}.net-nav a{color:var(--ink);text-decoration:none;border-bottom:1px solid transparent}
.net-nav a:hover,.net-nav a.is-current{border-bottom-color:var(--accent);color:var(--accent)}
.hero{padding:1.2rem 0 1.4rem}.hero h1{font-size:clamp(1.85rem,3.8vw,2.6rem);margin:0 0 .6rem;letter-spacing:-.03em;max-width:18ch}.hero p{margin:0;color:var(--muted);max-width:40rem}
.drill{border:1px solid var(--line);background:var(--card);border-radius:10px;padding:1.05rem 1.15rem 1.15rem;margin:0 0 .9rem}
.drill h2{margin:0 0 .35rem;font-size:1.2rem}.drill h2 a{color:inherit;text-decoration:none}
.drill .meta{font-family:var(--mono);font-size:.75rem;color:var(--spot);margin-bottom:.55rem}.drill p{margin:0}.drill ol{margin:.55rem 0 0;padding-left:1.2rem}
.bridge{margin:1.6rem 0;padding:1rem 1.1rem;border-left:4px solid var(--accent);background:rgba(180,83,9,.06)}.bridge a{color:var(--accent);font-weight:700}
.foot{padding:1.4rem 0 2.2rem;color:var(--muted);font-size:.9rem}.foot a{color:var(--ink)}
.article-body h1{font-size:clamp(1.7rem,3.4vw,2.3rem);letter-spacing:-.02em}
"""

GLOSSARY_CSS = """
:root{--ink:#1a1f2b;--muted:#667085;--paper:#f5f6f8;--card:#fff;--line:#d8dde6;--accent:#334155;--mark:#2563eb;--sans:"Segoe UI","Helvetica Neue",sans-serif}
*{box-sizing:border-box}body{margin:0;color:var(--ink);font:16px/1.55 var(--sans);background:linear-gradient(180deg,#e8ecf2,var(--paper));min-height:100vh}
.top,.wrap,.foot{width:min(900px,calc(100% - 2rem));margin-inline:auto}
.top{display:flex;flex-wrap:wrap;gap:.8rem 1.2rem;align-items:baseline;padding:1.2rem 0}
.brand{font-weight:800;letter-spacing:-.02em;text-decoration:none;color:var(--ink);font-size:1.35rem}
.net-nav{font-size:.86rem;color:var(--muted);line-height:1.6}.net-nav a{color:var(--ink);text-decoration:none;border-bottom:1px solid transparent}
.net-nav a:hover,.net-nav a.is-current{border-bottom-color:var(--mark);color:var(--mark)}
.hero h1{font-size:clamp(1.9rem,3.8vw,2.6rem);margin:0 0 .5rem;letter-spacing:-.03em}.hero p{color:var(--muted);max-width:40rem}
.entry{border-top:1px solid var(--line);padding:1.1rem 0}.entry h2{margin:0 0 .35rem;font-size:1.25rem}.entry h2 a{color:inherit;text-decoration:none}
.entry p{margin:0;color:#334155}.entry .see{margin-top:.55rem;font-size:.92rem}.entry .see a{color:var(--mark)}
.foot{padding:1.5rem 0 2rem;color:var(--muted);font-size:.9rem}.foot a{color:var(--ink)}
.article-body{max-width:40rem}.article-body h1{font-size:clamp(1.8rem,3.4vw,2.4rem)}
"""

CASES_CSS = """
:root{--ink:#22180f;--muted:#6e5c4d;--paper:#f6efe6;--card:#fff8f0;--line:#e2d3c2;--accent:#9a3412;--sans:"Segoe UI","Helvetica Neue",sans-serif;--display:Georgia,serif}
*{box-sizing:border-box}body{margin:0;color:var(--ink);font:16px/1.6 var(--sans);background:radial-gradient(800px 360px at 0% 0%,#edd7bd,transparent 50%),var(--paper);min-height:100vh}
.top,.wrap,.foot{width:min(880px,calc(100% - 2rem));margin-inline:auto}
.top{display:flex;flex-wrap:wrap;gap:.8rem 1.2rem;align-items:baseline;padding:1.2rem 0}
.brand{font-family:var(--display);font-size:1.5rem;font-weight:700;text-decoration:none;color:var(--ink)}
.net-nav{font-size:.86rem;color:var(--muted);line-height:1.6}.net-nav a{color:var(--ink);text-decoration:none;border-bottom:1px solid transparent}
.net-nav a:hover,.net-nav a.is-current{border-bottom-color:var(--accent);color:var(--accent)}
.hero h1{font-family:var(--display);font-size:clamp(2rem,4vw,2.8rem);margin:0 0 .55rem;letter-spacing:-.03em}.hero p{color:var(--muted);max-width:38rem}
.case{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:1.15rem 1.25rem;margin:0 0 1rem}
.case h2{font-family:var(--display);margin:0 0 .4rem;font-size:1.4rem}.case h2 a{color:inherit;text-decoration:none}
.case .meta{color:var(--muted);font-size:.85rem;margin-bottom:.5rem}.case p{margin:0}
.foot{padding:1.5rem 0 2rem;color:var(--muted);font-size:.9rem}.foot a{color:var(--ink)}
.article-body{max-width:40rem}.article-body h1{font-family:var(--display);font-size:clamp(1.85rem,3.5vw,2.5rem)}
"""

WORKSHOP_CSS = """
:root{--ink:#0f172a;--muted:#64748b;--paper:#f8fafc;--card:#fff;--line:#e2e8f0;--accent:#0f766e;--mono:"Cascadia Mono",Consolas,monospace;--sans:"Segoe UI","Helvetica Neue",sans-serif}
*{box-sizing:border-box}body{margin:0;color:var(--ink);font:16px/1.55 var(--sans);background:linear-gradient(180deg,#e2e8f0,var(--paper));min-height:100vh}
.top,.wrap,.foot{width:min(900px,calc(100% - 2rem));margin-inline:auto}
.top{display:flex;flex-wrap:wrap;gap:.8rem 1.2rem;align-items:baseline;padding:1.2rem 0}
.brand{font-family:var(--mono);font-size:1.05rem;font-weight:700;text-decoration:none;color:var(--ink)}
.net-nav{font-size:.86rem;color:var(--muted);line-height:1.6}.net-nav a{color:var(--ink);text-decoration:none;border-bottom:1px solid transparent}
.net-nav a:hover,.net-nav a.is-current{border-bottom-color:var(--accent);color:var(--accent)}
.hero h1{font-size:clamp(1.85rem,3.6vw,2.5rem);margin:0 0 .5rem;letter-spacing:-.03em}.hero p{color:var(--muted);max-width:40rem}
.sheet{border:1px solid var(--line);background:var(--card);border-radius:10px;padding:1.1rem 1.2rem;margin:0 0 .9rem}
.sheet h2{margin:0 0 .4rem;font-size:1.2rem}.sheet h2 a{color:inherit;text-decoration:none}
.sheet .meta{font-family:var(--mono);font-size:.72rem;color:var(--accent);margin-bottom:.45rem}
.sheet ol,.sheet ul{margin:.4rem 0 0;padding-left:1.2rem}
.foot{padding:1.5rem 0 2rem;color:var(--muted);font-size:.9rem}.foot a{color:var(--ink)}
.article-body{max-width:40rem}
"""


def cross_links(exclude: str) -> str:
    bits = []
    for s in MAP["sites"]:
        if s["id"] == exclude:
            continue
        bits.append(f'<li><a href="{url_for(s["id"])}">{s["name_ru"]}</a> — {s["tagline_ru"]}</li>')
    bits.append(f'<li><a href="{url_for("library")}">Библиотека механик</a> — карточки для цитирования</li>')
    return "<ul>" + "".join(bits) + "</ul>"


def build_digest() -> None:
    folder = OUT / "digest"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "site.css").write_text(with_widgets(DIGEST_CSS), encoding="utf-8")
    lib = url_for("library")
    articles = [
        {
            "slug": "modes-players-can-read",
            "title": "Режимы, которые игрок читает без туториала",
            "desc": "Как цепочка покой → бой → поиск снимает «чёрный ящик» у вражеского поведения.",
            "body": f"""
<p class="lede">Игрок не обязан знать слово «конечный автомат». Ему достаточно увидеть: охранник спокойно патрулирует, потом ищет, потом дерётся.</p>
<p>В карточке <a href="{lib_card('rezhimy-vraga')}">Режимы врага</a> это разложено на сцену: маршрут, потеря цели, возврат. Если тестер не может назвать режим вслух — намёков мало, а не «ИИ глупый».</p>
<p>Практика на 10 минут: каждые 4–5 секунд спрашивайте «что враг делает сейчас?». Ответ — короткий глагол. Если ответ превращается в абзац, режим размыт.</p>
<p>Частая ошибка — смешать поиск и бой в один «агрессивный» режим. Тогда игрок не понимает, можно ли ещё спрятаться или уже поздно. Разведите намёки: поза, скорость шага, голос.</p>
<p>Связка с <a href="{url_for('fieldnotes')}five-minute-mode-audit.html">аудитом режимов</a> в полевых заметках: сначала глаголы, потом намёки, потом поломка сцены.</p>
""",
        },
        {
            "slug": "soft-affinity-without-romance-meters",
            "title": "Привязанность без романтических шкал",
            "desc": "Когда шкала отношений торчит поверх мира, фантазия умирает первой.",
            "body": f"""
<p class="lede">Шкала «любит / не любит» удобна в прототипе. В релизе она часто врёт: цифра есть, а история отношений — нет.</p>
<p>Смотрите <a href="{lib_card('golos-okruzheniya')}">Голос окружения</a> и <a href="{lib_card('fraktsionnyy-ves')}">Фракционный вес</a>. Игроку нужны жест, реплика, доступ в комнату — не процент на экране.</p>
<p>Тест на 60 секунд: уберите UI. Осталась ли история читаемой через сцену? Если нет, чините пространство и поведение NPC, а не ползунок.</p>
<p>Хороший сигнал привязанности почти всегда локальный: кто первым окликает, кто уступает дорогу, кто помнит прошлый выбор. Глобальный процент эти вещи только дублирует.</p>
""",
        },
        {
            "slug": "loop-that-survives-a-battle-pass",
            "title": "Петля, которая выживает под боевым пропуском",
            "desc": "Если короткий повтор пустой, сезонный контент только маскирует дыру.",
            "body": f"""
<p class="lede">Сезонная обёртка не чинит скуку в коротком повторе. Она продаёт эту скуку дороже.</p>
<p>Начните с <a href="{lib_card('igrovoy-tsikl')}">Игровой цикл</a>: глагол, ответ системы, маленький рост. Сыграйте полторы минуты без мета-меню. Если скука раньше третьей минуты — чините глагол.</p>
<p>Боевой пропуск имеет право жить поверх петли. Он не имеет права быть самой петлёй. Иначе после сезона остаётся пустая комната.</p>
<p>Практический ход из <a href="{url_for('fieldnotes')}sticker-loop.html">петли на стикерах</a>: три стикера, без UI, потом уже награды сезона.</p>
""",
        },
        {
            "slug": "telegraph-before-damage",
            "title": "Намёк до урона, а не после смерти",
            "desc": "Если удар «внезапный», чаще виноват не баланс, а молчаливый сигнал.",
            "body": f"""
<p class="lede">Игрок злится не на сложность. Он злится на тишину перед ударом.</p>
<p>Карточка <a href="{lib_card('telegraf-udara')}">Телеграф удара</a> простая по смыслу: мир должен сказать «сейчас будет больно» раньше, чем снимет здоровье. Свет, поза, звук, пауза — что угодно, лишь бы читалось.</p>
<p>Проверка: запишите короткий бой без HUD. Попросите коллегу хлопнуть до удара. Если хлопки опаздывают — намёк поздний.</p>
<p>Дальше сравните с <a href="{url_for('cases')}celeste-dash-readability.html">кейсом про читаемость рывка</a>: там сигнал сидит в анимации, а не в тултипе.</p>
""",
        },
        {
            "slug": "fog-of-war-is-a-promise",
            "title": "Туман войны — это обещание, не декорация",
            "desc": "Скрытая карта работает, только если неизвестность честная и интересная.",
            "body": f"""
<p class="lede">Туман ради «атмосферы» быстро надоедает. Туман ради решения — держит.</p>
<p>Неизвестность должна отвечать на вопрос: что я рискую узнать? Если за тёмным краем нет выбора, это просто затемнение экрана.</p>
<p>Сверьте с карточкой <a href="{lib_card('tuman-voyny')}">Туман войны</a> и упражнениями на сигнал в <a href="{url_for('workshop')}">мастерской</a>.</p>
<p>Правило на прототип: один новый кусок карты = одно новое решение. Не «красивый край», а развилка.</p>
""",
        },
    ]
    lead, side = articles[0], articles[1:]
    rail = slider_rail(
        "Лента заметок",
        [(f"{a['slug']}.html", a["title"], a["desc"]) for a in articles],
    )
    body = f"""
  <section class="hero">
    <p class="kicker">Новости и заметки</p>
    <h1>{SITE_BY_ID['digest']['name_ru']}</h1>
    <p>{SITE_BY_ID['digest']['tagline_ru']}</p>
  </section>
  {rail}
  {signal_beat()}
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
  <section class="panel"><h2>В сети</h2>{cross_links('digest')}</section>
"""
    (folder / "index.html").write_text(
        shell("digest", f"{SITE_BY_ID['digest']['name_ru']} — новости о механиках", SITE_BY_ID["digest"]["tagline_ru"], body, "teal", url_for("digest")),
        encoding="utf-8",
    )
    urls = [url_for("digest")]
    for a in articles:
        canon = f"{url_for('digest')}{a['slug']}.html"
        art = f"""
  <article class="article-body">
    <p class="kicker"><a href="index.html">← Дайджест</a></p>
    <h1>{a['title']}</h1>
    <p class="meta">{TODAY}</p>
    {a['body']}
    <p>Дальше: <a href="{url_for('journal')}">журнал</a>, <a href="{url_for('cases')}">кейсы</a> или <a href="{lib}">библиотека</a>.</p>
  </article>
"""
        (folder / f"{a['slug']}.html").write_text(
            shell("digest", f"{a['title']} — Дайджест механик", a["desc"], art, "teal", canon),
            encoding="utf-8",
        )
        urls.append(canon)
    write_sitemap(folder, urls)
    write_seo(folder, url_for("digest"))


def build_journal() -> None:
    folder = OUT / "journal"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "site.css").write_text(with_widgets(JOURNAL_CSS), encoding="utf-8")
    essays = [
        {
            "slug": "teaching-risk-in-one-room",
            "title": "Как научить риску в одной комнате",
            "desc": "Цена ошибки, которую игрок чувствует телом, а не читает в тултипе.",
            "body": f"""
<p class="lede">Риск без читаемой награды — шум. Награда без риска — витрина.</p>
<p>Возьмите одну комнату. Одна угроза, один ресурс, один явный выход. Если после двух попыток игрок не может сказать, за что он платит, комната врёт.</p>
<p>Журналу важнее сцена, чем словарь: где человек останавливается, где ускоряется, где врёт себе «ещё разок». Карточки вроде риска и петель в <a href="{lib_search('risk')}">библиотеке</a> — опора, не замена сцене.</p>
<p>На стикере три слова: страх, цена, обещание. Если хоть одно не читается геометрией комнаты — чините пространство, не UI.</p>
<p>Честный риск почти всегда короткий. Длинный туториал про «опасность» редко учит лучше, чем одна понятная потеря за 20 секунд и понятный возврат.</p>
<p>После комнаты откройте <a href="{url_for('workshop')}playtest-sheet.html">лист плейтеста</a>: зафиксируйте, на какой секунде игрок понял цену. Если «никогда» — комната ещё декорация.</p>
""",
        },
        {
            "slug": "when-cliches-are-useful",
            "title": "Когда клише полезны",
            "desc": "Клише — не враг. Враг — клише, которое притворяется озарением.",
            "body": f"""
<p class="lede">Игрок уже знает «охранник патрулирует». Это стартовая точка, а не финал дизайна.</p>
<p>Полезное клише экономит обучение. Вредное крадёт удивление и оставляет пустую сцену. В карточках библиотеки блок «Клише» как раз для этого: назвать штамп вслух, потом инвертировать.</p>
<p>Практика на день: выпишите штамп за 30 секунд. Запретите себе его на один прототип. Что останется от фантазии? Часто остаётся жест, свет или правило цены — то, что и было механикной.</p>
<p>Сверьте с упражнением <a href="{url_for('fieldnotes')}cliche-invert.html">инверсии клише</a>. И с кейсом, где штамп работает как обучение, а не как лень: охранник в шутере учит режимы быстрее любой лекции.</p>
""",
        },
        {
            "slug": "feedback-is-a-conversation",
            "title": "Фидбек — это разговор, не салют",
            "desc": "Сок и тряска экрана не заменяют понятный ответ системы.",
            "body": f"""
<p class="lede">«Сочность» без смысла — фейерверк на пустой площади.</p>
<p>Хороший фидбек отвечает на три вопроса: что случилось, почему, что делать дальше. Если вспышка красивая, но игрок не знает, попал ли он, вспышка врёт.</p>
<p>Разберите сцену удара: звук попадания, реакция цели, изменение ресурса. Уберите одно. Если смысл держится — лишнее. Если смысл падает — это был настоящий сигнал, а не украшение.</p>
<p>Связка: <a href="{lib_search('feedback')}">карточки про обратную связь</a> и чеклист сигналов в <a href="{url_for('workshop')}signal-checklist.html">мастерской</a>.</p>
""",
        },
        {
            "slug": "space-that-teaches",
            "title": "Пространство, которое учит само",
            "desc": "Комната может объяснить правило раньше текста и раньше маркера на миникарте.",
            "body": f"""
<p class="lede">Если игрок читает правило по полу и свету, туториал можно укоротить.</p>
<p>Узкий коридор учит осторожности. Широкая арена с укрытиями учит выбору стойки. Пустая красивая зала часто ничему не учит.</p>
<p>Сделайте серую комнату без декора. Добавьте одно правило через геометрию. Если правило не читается — не спасайте его табличкой. Сначала двигайте стены.</p>
<p>Дальше сравните с <a href="{url_for('cases')}super-metroid-gate.html">кейсом про врата в Metroid</a>: там пространство и способность связаны напрямую.</p>
""",
        },
    ]
    body = f"""
  <section class="hero">
    <h1>{SITE_BY_ID['journal']['name_ru']}</h1>
    <p>{SITE_BY_ID['journal']['tagline_ru']}</p>
  </section>
  {slider_rail("Карусель эссе", [(f"{e['slug']}.html", e["title"], e["desc"]) for e in essays])}
  {tension_lab()}
  {''.join(f'<article class="essay"><div class="meta">{TODAY} · эссе</div><h2><a href="{e["slug"]}.html">{e["title"]}</a></h2><p>{e["desc"]}</p></article>' for e in essays)}
  <section class="related"><h2>Рядом в сети</h2>{cross_links('journal')}</section>
"""
    (folder / "index.html").write_text(
        shell("journal", f"{SITE_BY_ID['journal']['name_ru']} — статьи о дизайне игр", SITE_BY_ID["journal"]["tagline_ru"], body, "forest", url_for("journal")),
        encoding="utf-8",
    )
    urls = [url_for("journal")]
    for e in essays:
        canon = f"{url_for('journal')}{e['slug']}.html"
        art = f"""
  <article class="article-body">
    <p><a href="index.html">← Журнал</a></p>
    <h1>{e['title']}</h1>
    <p class="lede">{e['desc']}</p>
    {e['body']}
  </article>
"""
        (folder / f"{e['slug']}.html").write_text(
            shell("journal", f"{e['title']} — Журнал дизайна", e["desc"], art, "forest", canon),
            encoding="utf-8",
        )
        urls.append(canon)
    write_sitemap(folder, urls, "monthly")
    write_seo(folder, url_for("journal"))


def build_fieldnotes() -> None:
    folder = OUT / "fieldnotes"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "site.css").write_text(with_widgets(FIELD_CSS), encoding="utf-8")
    drills = [
        {
            "slug": "five-minute-mode-audit",
            "title": "Аудит режимов за 5 минут",
            "desc": "Назвать режим, показать намёк, сломать сцену.",
            "intro": "Это упражнение ловит «магический» ИИ раньше, чем балансировка маскирует дыру.",
            "steps": [
                "Выберите одного врага или NPC.",
                "Назовите 3 режима одним глаголом каждый.",
                "Для каждого режима — один видимый намёк (поза, звук, свет).",
                "Сломайте сцену (стан, отвлечение). Куда ИИ возвращается?",
                f"Сверьте с карточкой <a href=\"{lib_card('rezhimy-vraga')}\">режимов поведения</a>.",
            ],
            "outro": "Если после поломки ИИ уходит в «непонятное настроение», у вас нет режима — есть каша.",
        },
        {
            "slug": "sticker-loop",
            "title": "Петля на трёх стикерах",
            "desc": "Действие / ответ / рост — без UI и без мета-прогрессии.",
            "intro": "Делайте до обеда. Если за 90 секунд скучно, стикеры уже сказали правду.",
            "steps": [
                "Стикер 1: глагол игрока.",
                "Стикер 2: что отвечает мир за 1 секунду.",
                "Стикер 3: что становится чуть лучше.",
                "Сыграйте 90 секунд. Если скука раньше — чините глагол.",
                f"Только потом открывайте <a href=\"{lib_card('igrovoy-tsikl')}\">Core Loop</a> и думайте о сезоне.",
            ],
            "outro": "Боевой пропуск вешают после петли, не вместо неё.",
        },
        {
            "slug": "cliche-invert",
            "title": "Инверсия клише",
            "desc": "Выписать штамп, запретить его, найти оставшуюся фантазию.",
            "intro": "Штамп сам по себе не грех. Грех — выдавать его за свежую идею.",
            "steps": [
                "Выпишите клише механики одной строкой.",
                "Запретите себе этот ход на прототип дня.",
                "Спросите: что игрок всё ещё должен понять?",
                "Сделайте один намёк без текста.",
                f"Сравните с блоком «Клише» на карточке через <a href=\"{lib_search('cliche')}\">поиск</a>.",
            ],
            "outro": "Если без штампа ничего не осталось, механики ещё нет — есть цитата из чужой игры.",
        },
        {
            "slug": "one-room-risk",
            "title": "Одна комната риска",
            "desc": "Страх, цена и обещание — только геометрией.",
            "intro": "Берёте из журнала идею риска и переводите её в greybox за 25 минут.",
            "steps": [
                "Нарисуйте комнату с одной угрозой и одним ресурсом.",
                "Уберите весь UI кроме здоровья.",
                "Сыграйте две попытки молча.",
                "Спросите игрока: за что вы платили?",
                f"Зафиксируйте ответ в <a href=\"{url_for('workshop')}playtest-sheet.html\">листе плейтеста</a>.",
            ],
            "outro": "Если ответ «не знаю» — комната красивая и пустая.",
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
    <h1>{SITE_BY_ID['fieldnotes']['name_ru']}</h1>
    <p>{SITE_BY_ID['fieldnotes']['tagline_ru']}</p>
  </section>
  {slider_rail("Упражнения", [(f"{d['slug']}.html", d["title"], d["desc"]) for d in drills])}
  {tension_lab()}
  {''.join(cards)}
  <aside class="bridge">Рядом: {cross_links('fieldnotes')}</aside>
"""
    (folder / "index.html").write_text(
        shell("fieldnotes", f"{SITE_BY_ID['fieldnotes']['name_ru']} — упражнения для студии", SITE_BY_ID["fieldnotes"]["tagline_ru"], body, "amber", url_for("fieldnotes")),
        encoding="utf-8",
    )
    urls = [url_for("fieldnotes")]
    for d in drills:
        canon = f"{url_for('fieldnotes')}{d['slug']}.html"
        steps = "".join(f"<li>{s}</li>" for s in d["steps"])
        art = f"""
  <article class="article-body">
    <p><a href="index.html">← Полевые заметки</a></p>
    <h1>{d['title']}</h1>
    <p>{d['desc']}</p>
    <p>{d['intro']}</p>
    <ol>{steps}</ol>
    <p>{d['outro']}</p>
  </article>
"""
        (folder / f"{d['slug']}.html").write_text(
            shell("fieldnotes", f"{d['title']} — Полевые заметки", d["desc"], art, "amber", canon),
            encoding="utf-8",
        )
        urls.append(canon)
    write_sitemap(folder, urls)
    write_seo(folder, url_for("fieldnotes"))


def build_glossary() -> None:
    folder = OUT / "glossary"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "site.css").write_text(with_widgets(GLOSSARY_CSS), encoding="utf-8")
    entries = [
        {
            "slug": "core-loop",
            "title": "Core loop",
            "desc": "Короткий повтор действие → ответ → рост, ради которого остаются в игре.",
            "body": f"""
<p>Core loop это не весь геймплей. Это сердцебиение: что игрок делает чаще всего и зачем возвращается к тому же глаголу.</p>
<p>Если петля пустая, мета-прогрессия только прячет дыру. Если петля живая, поверх неё можно вешать сезоны и сюжет.</p>
<p>Практический минимум: один глагол, ответ мира за 1 секунду, маленький рост за 30–90 секунд игры.</p>
<p>См. карточку <a href="{lib_card('igrovoy-tsikl')}">Игровой цикл</a> и упражнение <a href="{url_for('fieldnotes')}sticker-loop.html">на трёх стикерах</a>.</p>
""",
        },
        {
            "slug": "telegraphing",
            "title": "Telegraphing",
            "desc": "Читаемый намёк до события: удар, ловушка, поворот сюжета.",
            "body": f"""
<p>Telegraphing: мир предупреждает раньше результата. Не обязательно честно по цифрам, но честно по читаемости.</p>
<p>Без намёка сложность ощущается как несправедливость. С намёком она ощущается как спортивный вызов.</p>
<p>Минимум сигнала: свет, поза или звук за полсекунды до удара. Если игрок узнаёт об угрозе только по потере HP, сигнал опоздал.</p>
<p>См. <a href="{lib_card('telegraf-udara')}">Телеграф удара</a> и заметку <a href="{url_for('digest')}telegraph-before-damage.html">«намёк до урона»</a>.</p>
""",
        },
        {
            "slug": "state-machine",
            "title": "Режимы поведения",
            "desc": "Короткий список понятных состояний с ясными переходами.",
            "body": f"""
<p>Для игрока это не «автомат». Это режимы: покой, поиск, бой. В коде часто state machine, но смысл тот же.</p>
<p>Главный тест: можно ли назвать режим одним глаголом и увидеть его без UI за 3–5 секунд наблюдения.</p>
<p>Если после сбоя (стан, отвлечение) ИИ уходит в «непонятное настроение», режимов нет, есть каша.</p>
<p>См. <a href="{lib_card('rezhimy-vraga')}">Режимы врага</a>.</p>
""",
        },
        {
            "slug": "juiciness",
            "title": "Juiciness",
            "desc": "Плотная обратная связь: звук, тряска, частицы, если они несут смысл.",
            "body": f"""
<p>«Сок» без ответа системы это просто шум. Хорошая сочность усиливает уже понятный результат: попал, промах, блок, крит.</p>
<p>Сначала сделайте результат читаемым на серой модели за 20 секунд теста. Потом добавляйте слой праздника.</p>
<p>Если убрать частицы и смысл держится, частицы были украшением. Если смысл падает, это был сигнал.</p>
<p>См. поиск <a href="{lib_search('juice')}">juice / feedback</a> и эссе <a href="{url_for('journal')}feedback-is-a-conversation.html">про фидбек как разговор</a>.</p>
""",
        },
        {
            "slug": "fog-of-war",
            "title": "Fog of war",
            "desc": "Честная неизвестность на карте, которая создаёт решение, а не только атмосферу.",
            "body": f"""
<p>Туман войны работает, когда неизвестность дорогая и интересная. Иначе это просто затемнение экрана.</p>
<p>Каждый новый кусок карты должен менять выбор игрока: куда идти, кого брать, что рисковать в ближайшие 30 секунд.</p>
<p>Правило на прототип: один новый квадрат карты = одно новое решение. Не «красивый край».</p>
<p>См. <a href="{url_for('digest')}fog-of-war-is-a-promise.html">заметку про обещание тумана</a>.</p>
""",
        },
    ]
    body = f"""
  <section class="hero">
    <h1>{SITE_BY_ID['glossary']['name_ru']}</h1>
    <p>{SITE_BY_ID['glossary']['tagline_ru']}</p>
  </section>
  {slider_rail("Термины", [(f"{e['slug']}.html", e["title"], e["desc"]) for e in entries])}
  {''.join(f'<article class="entry"><h2><a href="{e["slug"]}.html">{e["title"]}</a></h2><p>{e["desc"]}</p><p class="see"><a href="{e["slug"]}.html">Читать статью →</a></p></article>' for e in entries)}
  <section class="entry"><h2>Ещё в сети</h2>{cross_links('glossary')}</section>
"""
    (folder / "index.html").write_text(
        shell("glossary", f"{SITE_BY_ID['glossary']['name_ru']} — простые определения", SITE_BY_ID["glossary"]["tagline_ru"], body, "slate", url_for("glossary")),
        encoding="utf-8",
    )
    urls = [url_for("glossary")]
    for e in entries:
        canon = f"{url_for('glossary')}{e['slug']}.html"
        art = f"""
  <article class="article-body">
    <p><a href="index.html">← Словарь</a></p>
    <h1>{e['title']}</h1>
    <p class="lede">{e['desc']}</p>
    {e['body']}
  </article>
"""
        (folder / f"{e['slug']}.html").write_text(
            shell("glossary", f"{e['title']} — Словарь механик", e["desc"], art, "slate", canon),
            encoding="utf-8",
        )
        urls.append(canon)
    write_sitemap(folder, urls, "monthly")
    write_seo(folder, url_for("glossary"))


def build_cases() -> None:
    folder = OUT / "cases"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "site.css").write_text(with_widgets(CASES_CSS), encoding="utf-8")
    cases = [
        {
            "slug": "celeste-dash-readability",
            "title": "Celeste: рывок, который читается телом",
            "desc": "Почему рывок в Celeste учит через анимацию и отказ, а не через абзац правил.",
            "body": f"""
<p class="lede">В Celeste рывок — короткий контракт: одно резкое перемещение, понятный откат, явная цена ошибки.</p>
<p>Сцена учит без лекции. Игрок видит заряд, слышит срыв, чувствует, когда рывка нет. Это telegraphing плюс жёсткий budget действия.</p>
<p>Разбор на 15 минут: выключите звук и уберите частицы мысленно. Остаётся ли правило? Да — из позы и тайминга. Значит сигнал сидит в геймплее, не в косметике.</p>
<p>Связки: <a href="{lib_card('telegraf-udara')}">Телеграф удара</a>, <a href="{lib_card('zapas-sil')}">Запас сил</a>, упражнение на намёк до урона в дайджесте.</p>
""",
        },
        {
            "slug": "hades-room-reward",
            "title": "Hades: комната как обещание награды",
            "desc": "Как выбор двери превращает бой в решение, а не в коридор монстров.",
            "body": f"""
<p class="lede">В Hades дверь врёт редко: символ награды — часть контракта до входа.</p>
<p>Игрок платит риском комнаты за понятный тип приза. Это и есть читаемый risk/reward без таблицы Excel на экране.</p>
<p>Если убрать символы с дверей, останется просто бой. Значит механика сидит в обещании до столкновения, не только в самом столкновении.</p>
<p>См. <a href="{lib_search('reward')}">карточки про награду</a> и эссе <a href="{url_for('journal')}teaching-risk-in-one-room.html">про риск в одной комнате</a>.</p>
""",
        },
        {
            "slug": "super-metroid-gate",
            "title": "Super Metroid: врата, которые учат способности",
            "desc": "Пространство показывает правило раньше инвентаря.",
            "body": f"""
<p class="lede">Закрытая дверь в Metroid — не заглушка. Это урок: увидишь способность — вернёшься.</p>
<p>Игрок сначала встречает препятствие, потом получает ключ в теле (прыжок, луч, костюм). Пространство помнит обещание.</p>
<p>Скопировать «дверь» мало. Нужно, чтобы возврат был интересным решением, а не обязательным бегом по пустому коридору.</p>
<p>Связка: <a href="{url_for('journal')}space-that-teaches.html">пространство, которое учит</a> и карточки про gated space в библиотеке.</p>
""",
        },
        {
            "slug": "xcom-cover-language",
            "title": "XCOM: укрытия как язык",
            "desc": "Пол-щита и полное укрытие читаются быстрее, чем абзац шансов.",
            "body": f"""
<p class="lede">В XCOM укрытие — грамматика боя. Игрок читает сцену по силуэтам и щиткам.</p>
<p>Цифры шанса важны, но решение начинается раньше: куда встать, кого открыть, кого оставить на overwatch.</p>
<p>Если убрать иконки укрытия и оставить только проценты, бой становится бухгалтерией. Значит механика живёт в читаемом пространстве.</p>
<p>См. <a href="{lib_search('cover')}">cover / fog</a> и чеклист сигналов в мастерской.</p>
""",
        },
    ]
    body = f"""
  <section class="hero">
    <h1>{SITE_BY_ID['cases']['name_ru']}</h1>
    <p>{SITE_BY_ID['cases']['tagline_ru']}</p>
  </section>
  {slider_rail("Лента кейсов", [(f"{c['slug']}.html", c["title"], c["desc"]) for c in cases])}
  {signal_beat()}
  {''.join(f'<article class="case"><div class="meta">{TODAY} · кейс</div><h2><a href="{c["slug"]}.html">{c["title"]}</a></h2><p>{c["desc"]}</p></article>' for c in cases)}
  <section class="case"><h2>Ещё в сети</h2>{cross_links('cases')}</section>
"""
    (folder / "index.html").write_text(
        shell("cases", f"{SITE_BY_ID['cases']['name_ru']} — разборы сцен", SITE_BY_ID["cases"]["tagline_ru"], body, "rust", url_for("cases")),
        encoding="utf-8",
    )
    urls = [url_for("cases")]
    for c in cases:
        canon = f"{url_for('cases')}{c['slug']}.html"
        art = f"""
  <article class="article-body">
    <p><a href="index.html">← Кейсы</a></p>
    <h1>{c['title']}</h1>
    <p class="lede">{c['desc']}</p>
    {c['body']}
  </article>
"""
        (folder / f"{c['slug']}.html").write_text(
            shell("cases", f"{c['title']} — Игровые кейсы", c["desc"], art, "rust", canon),
            encoding="utf-8",
        )
        urls.append(canon)
    write_sitemap(folder, urls, "monthly")
    write_seo(folder, url_for("cases"))


def build_workshop() -> None:
    folder = OUT / "workshop"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "site.css").write_text(with_widgets(WORKSHOP_CSS), encoding="utf-8")
    sheets = [
        {
            "slug": "playtest-sheet",
            "title": "Лист плейтеста на 20 минут",
            "desc": "Короткий шаблон: что понял игрок, где застрял, где соврал себе.",
            "body": f"""
<p>Перед сессией напишите одну гипотезу одной строкой. Не «проверить игру», а «поймёт ли человек цену рывка за две смерти».</p>
<ol>
  <li>Минута 0–2: что игрок делает сам, без подсказок?</li>
  <li>Минута 2–8: где первая пауза? Что он говорит вслух?</li>
  <li>Минута 8–15: где врёт «ещё разок» — из интереса или из злости?</li>
  <li>Конец: перескажите правило его словами. Совпало с вашим?</li>
  <li>Одно изменение на завтра. Не пять.</li>
</ol>
<p>Связка с <a href="{url_for('fieldnotes')}one-room-risk.html">комнатой риска</a> и карточкой <a href="{lib_card('igrovoy-tsikl')}">Игровой цикл</a>.</p>
""",
        },
        {
            "slug": "signal-checklist",
            "title": "Чеклист сигналов",
            "desc": "Пять вопросов, которые отделяют намёк от украшения.",
            "body": f"""
<ul>
  <li>Сигнал виден/слышен до результата?</li>
  <li>Его можно назвать одним словом?</li>
  <li>Он отличается от соседних сигналов?</li>
  <li>Если убрать UI, сигнал жив?</li>
  <li>После сигнала у игрока есть время на решение?</li>
</ul>
<p>Если три «нет» — это салют, не telegraphing. См. <a href="{lib_card('telegraf-udara')}">Телеграф удара</a> и дайджест <a href="{url_for('digest')}telegraph-before-damage.html">про намёк до урона</a>.</p>
""",
        },
        {
            "slug": "critique-template",
            "title": "Шаблон критики механики",
            "desc": "Как разобрать чужую сцену без воды и без личных вкусов.",
            "body": f"""
<ol>
  <li>Что игрок должен понять за 30 секунд?</li>
  <li>Какой глагол здесь главный?</li>
  <li>Где цена ошибки и где обещание награды?</li>
  <li>Какой штамп использован осознанно, какой — по инерции?</li>
  <li>Одно предложение: что оставить / что вырезать / что проверить плейтестом.</li>
</ol>
<p>Дальше можно увести разговор в <a href="{url_for('journal')}">журнал</a> или зафиксировать термин в <a href="{url_for('glossary')}">словаре</a>.</p>
""",
        },
        {
            "slug": "greybox-day-plan",
            "title": "План greybox-дня",
            "desc": "Расписание на 6 часов без финального арта.",
            "body": f"""
<ol>
  <li>Первые 30 минут: гипотеза и три стикера петли.</li>
  <li>До 2 часов: одна комната, серые блоки, без меню.</li>
  <li>30 минут: внутренний прогон по чеклисту сигналов.</li>
  <li>До 4 часов: правка пространства, не цифр.</li>
  <li>Час: один внешний плейтест по листу.</li>
  <li>Последний час: одно изменение и короткая запись, что сломалось.</li>
</ol>
<p>Опора: <a href="{url_for('fieldnotes')}sticker-loop.html">петля на стикерах</a>, <a href="{url_for('workshop')}playtest-sheet.html">лист плейтеста</a>.</p>
""",
        },
    ]
    body = f"""
  <section class="hero">
    <h1>{SITE_BY_ID['workshop']['name_ru']}</h1>
    <p>{SITE_BY_ID['workshop']['tagline_ru']}</p>
  </section>
  {slider_rail("Листы мастерской", [(f"{s['slug']}.html", s["title"], s["desc"]) for s in sheets])}
  {tension_lab()}
  {signal_beat()}
  {''.join(f'<article class="sheet"><div class="meta">SHEET · {TODAY}</div><h2><a href="{s["slug"]}.html">{s["title"]}</a></h2><p>{s["desc"]}</p></article>' for s in sheets)}
  <article class="sheet"><h2>Сеть</h2>{cross_links('workshop')}</article>
"""
    (folder / "index.html").write_text(
        shell("workshop", f"{SITE_BY_ID['workshop']['name_ru']} — чеклисты и шаблоны", SITE_BY_ID["workshop"]["tagline_ru"], body, "teal", url_for("workshop")),
        encoding="utf-8",
    )
    urls = [url_for("workshop")]
    for s in sheets:
        canon = f"{url_for('workshop')}{s['slug']}.html"
        art = f"""
  <article class="article-body">
    <p><a href="index.html">← Мастерская</a></p>
    <h1>{s['title']}</h1>
    <p>{s['desc']}</p>
    {s['body']}
  </article>
"""
        (folder / f"{s['slug']}.html").write_text(
            shell("workshop", f"{s['title']} — Мастерская", s["desc"], art, "teal", canon),
            encoding="utf-8",
        )
        urls.append(canon)
    write_sitemap(folder, urls)
    write_seo(folder, url_for("workshop"))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    build_digest()
    build_journal()
    build_fieldnotes()
    build_glossary()
    build_cases()
    build_workshop()
    print(f"built {len(MAP['sites'])} satellite sites -> {OUT} (mode={MODE})")


if __name__ == "__main__":
    main()
