from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Compile locale/*.po to *.mo without GNU gettext (uses Babel)"

    def handle(self, *args, **options):
        try:
            from babel.messages.mofile import write_mo
            from babel.messages.pofile import read_po
        except ImportError as exc:
            raise SystemExit("Install Babel: pip install babel") from exc

        root = Path(settings.LOCALE_PATHS[0])
        count = 0
        for po in root.rglob("django.po"):
            with po.open("rb") as fh:
                catalog = read_po(fh)
            mo = po.with_suffix(".mo")
            with mo.open("wb") as fh:
                write_mo(fh, catalog)
            self.stdout.write(f"compiled {mo.relative_to(root.parent)}")
            count += 1
        self.stdout.write(self.style.SUCCESS(f"Done: {count} catalogs"))
