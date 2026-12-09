import time
import urllib.request

urls = [
    "http://127.0.0.1:8000/",
    "http://127.0.0.1:8000/m/core-loop/",
    "http://127.0.0.1:8000/en/m/core-loop/",
    "http://127.0.0.1:8000/de/",
    "http://127.0.0.1:8000/api/mechanics/",
]

for u in urls:
    t = time.perf_counter()
    with urllib.request.urlopen(u) as r:
        body = r.read()
        dt = (time.perf_counter() - t) * 1000
        text = body.decode("utf-8", "replace")
        flags = []
        flags.append("cdn" if "fonts.googleapis" in text else "no-cdn")
        flags.append("steps" if 'class="step"' in text or 'class="steps"' in text else "-")
        if "repeatable action" in text:
            flags.append("EN")
        elif "Библиотека" in text or "Повторяемая" in text:
            flags.append("RU")
        elif "Mechanik-Bibliothek" in text:
            flags.append("DE")
        else:
            flags.append("OTHER")
        print(u, r.status, len(body), f"{dt:.0f}ms", *flags)
