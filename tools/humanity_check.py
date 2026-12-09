"""Local heuristics for AI-sounding copy (style tells, not a detector).

Inspired by public pattern lists from browser-side checkers such as
danshipped.com/human and blendin.ai (em-dash density, stock transitions,
hype openers, monotone rhythm). Prints a 0–100 human-ness score.
"""

from __future__ import annotations

import argparse
import re
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

STOCK_EN = [
    r"\bdelve\b",
    r"\bleverage\b",
    r"\brobust\b",
    r"\bseamless\b",
    r"\bcutting[- ]edge\b",
    r"\bgame[- ]changer\b",
    r"\bunlock the power\b",
    r"\bin today's (?:digital|fast-paced)\b",
    r"\bas an ai\b",
    r"\bit'?s (?:important|worth) (?:to|noting)\b",
    r"\bmoreover\b",
    r"\bfurthermore\b",
    r"\bin conclusion\b",
    r"\bat the end of the day\b",
    r"\bnot just .+?, it'?s\b",
]
STOCK_RU = [
    r"\bпогрузитесь\b",
    r"\bв современном мире\b",
    r"\bкак искусственный интеллект\b",
    r"\bна сегодняшний день\b",
    r"\bкомплексный подход\b",
    r"\bинновационн\w+\b",
    r"\bбесшовн\w+\b",
    r"\bраскройте потенциал\b",
    r"\bтаким образом\b",
    r"\bподводя итог\b",
]


def score_text(text: str) -> dict:
    words = re.findall(r"\w+", text, flags=re.UNICODE)
    n_words = max(len(words), 1)
    sentences = [s.strip() for s in re.split(r"[.!?…]+", text) if s.strip()]
    n_sent = max(len(sentences), 1)
    lengths = [len(re.findall(r"\w+", s, flags=re.UNICODE)) for s in sentences]

    score = 100.0
    flags: list[str] = []

    em = text.count("—") + text.count("–")
    em_per_200 = em / max(n_words / 200, 0.01)
    if em_per_200 > 1:
        hit = min(12, 4 + em_per_200 * 2)
        score -= hit
        flags.append(f"em-dash density ({em})")

    stock_hits = 0
    for pat in STOCK_EN + STOCK_RU:
        stock_hits += len(re.findall(pat, text, flags=re.I))
    if stock_hits:
        score -= min(25, stock_hits * 5)
        flags.append(f"stock phrases ({stock_hits})")

    if n_words >= 80 and not re.search(r"\d", text):
        score -= 6
        flags.append("no concrete numbers in long text")

    if len(lengths) >= 4:
        mean = statistics.mean(lengths)
        if mean > 0:
            cv = statistics.pstdev(lengths) / mean
            if cv < 0.25:
                score -= 12
                flags.append("monotone sentence rhythm")
            elif cv < 0.35:
                score -= 6
                flags.append("somewhat even sentence rhythm")

    bullets = len(re.findall(r"(?m)^\s*[-•]\s", text))
    if bullets >= 8 and n_sent <= bullets + 1:
        score -= 8
        flags.append("bullet-wall structure")

    score = max(0, min(100, round(score)))
    verdict = (
        "sounds human"
        if score >= 90
        else "mostly human"
        if score >= 75
        else "mixed"
        if score >= 50
        else "reads stiff"
    )
    return {
        "score": score,
        "verdict": verdict,
        "words": n_words,
        "sentences": n_sent,
        "flags": flags,
    }


def sample_from_db(limit: int = 12) -> list[tuple[str, str]]:
    import os
    import django

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    django.setup()
    from mechanics.models import Mechanic

    out = []
    for m in Mechanic.objects.order_by("?")[:limit]:
        chunks = [
            m.title or "",
            m.one_liner or "",
            m.definition or "",
            m.player_feeling or "",
            m.when_to_use or "",
        ]
        out.append((m.slug, "\n\n".join(c for c in chunks if c)))
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=12)
    parser.add_argument("--min-score", type=int, default=75)
    args = parser.parse_args()

    samples = sample_from_db(args.limit)
    rows = []
    for slug, text in samples:
        result = score_text(text)
        rows.append((slug, result))
        print(f"{slug}: {result['score']} ({result['verdict']})")
        for f in result["flags"]:
            print(f"  - {f}")

    if not rows:
        print("No mechanics found.")
        return 1

    avg = round(sum(r["score"] for _, r in rows) / len(rows))
    weak = [(s, r) for s, r in rows if r["score"] < args.min_score]
    print(f"\nAverage human-ness: {avg}/100 over {len(rows)} cards")
    if weak:
        print(f"Below {args.min_score}: {len(weak)}")
        for s, r in weak:
            print(f"  {s}: {r['score']}")
        return 2
    print(f"All sampled cards >= {args.min_score}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
