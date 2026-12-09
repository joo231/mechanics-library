"""Score prose on network satellite pages."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.humanity_check import score_text  # noqa: E402


def extract(path: Path) -> str:
    t = path.read_text(encoding="utf-8")
    t = re.sub(r"<script[\s\S]*?</script>", " ", t)
    t = re.sub(r"<style[\s\S]*?</style>", " ", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    for cut in ("Часть сети", "Sitemap", "robots.txt"):
        if cut in t:
            t = t.split(cut)[0]
    return t.strip()


def main() -> int:
    root = ROOT / "docs"
    weak = []
    for site in ("digest", "journal", "fieldnotes", "glossary", "cases", "workshop"):
        folder = root / site
        if not folder.exists():
            continue
        print("===", site)
        for p in sorted(folder.glob("*.html")):
            if p.name == "index.html":
                continue
            body = extract(p)
            r = score_text(body)
            print(f"{p.name}: {r['score']} ({r['verdict']}) words={r['words']} flags={r['flags']}")
            min_words = 55 if site in {"glossary", "workshop"} else 75
            if r["score"] < 75 or r["words"] < min_words:
                weak.append((p, r))
    if weak:
        print(f"\nWeak pages: {len(weak)}")
        return 2
    print("\nAll article pages look fine")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
