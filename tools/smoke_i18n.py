import urllib.request

for lang, expect in [("ru", "Привязанность"), ("en", "Soft Affinity"), ("de", "Soft Affinity")]:
    req = urllib.request.Request(
        "http://127.0.0.1:8000/m/soft-affinity-meter/",
        headers={"Accept-Language": lang},
    )
    text = urllib.request.urlopen(req).read().decode("utf-8", "replace")
    print(lang, "title_ok" if expect in text else "title_FAIL", "switcher" if "lang-switch" in text else "no-switch")

req = urllib.request.Request(
    "http://127.0.0.1:8000/m/tag-system/",
    headers={"Accept-Language": "ru"},
)
text = urllib.request.urlopen(req).read().decode("utf-8", "replace")
print("tag_ru", "Система игровых ярлыков" in text)
print("ui_ru", "Каталог" in text or "Избранное" in text or "Войти" in text)
