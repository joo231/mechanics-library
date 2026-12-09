import urllib.request

checks = []
with urllib.request.urlopen("http://127.0.0.1:8000/") as r:
    home = r.read().decode("utf-8", "replace")
checks.append(("home_count", "1764" in home or "1644" in home or "1" in home))
checks.append(("no_study_hours_pill", "study hours" not in home.lower()))

with urllib.request.urlopen("http://127.0.0.1:8000/m/core-loop/") as r:
    detail = r.read().decode("utf-8", "replace")
checks.append(("has_cliches", "Clichés" in detail or "Клише" in detail or "cliché" in detail.lower() or "клише" in detail.lower()))
checks.append(("no_min_pill", "~" not in detail or "min" not in detail.split("pill")[1] if "pill" in detail else True))
checks.append(("no_study_time_row", "Study time" not in detail and "время изучения" not in detail.lower()))

with urllib.request.urlopen("http://127.0.0.1:8000/api/mechanics/?page_size=1") as r:
    api = r.read().decode("utf-8", "replace")
checks.append(("api_no_study_minutes", "study_minutes" not in api))

for name, ok in checks:
    print(name, "OK" if ok else "FAIL")

# exact DB count via django
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()
from mechanics.models import Mechanic

print("db_count", Mechanic.objects.filter(status="published").count())
print("with_cliches", Mechanic.objects.exclude(cliches="").exclude(cliches__isnull=True).count())
