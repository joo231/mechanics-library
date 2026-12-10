from pathlib import Path

from django.conf import settings
from django.http import Http404, HttpResponse
from django.utils._os import safe_join


NETWORK_ROOT = Path(settings.BASE_DIR) / "network" / "dist"

CONTENT_TYPES = {
    ".css": "text/css; charset=utf-8",
    ".xml": "application/xml; charset=utf-8",
    ".txt": "text/plain; charset=utf-8",
    ".html": "text/html; charset=utf-8",
    ".json": "application/json; charset=utf-8",
}


def network_site(request, site: str, path: str = "index.html"):
    allowed = {"digest", "journal", "fieldnotes", "glossary", "cases", "workshop", "mythos"}
    if site not in allowed:
        raise Http404()
    if not path or path.endswith("/"):
        path = "index.html"
    try:
        full = safe_join(str(NETWORK_ROOT / site), path)
    except ValueError as exc:
        raise Http404() from exc
    target = Path(full)
    if not target.is_file():
        raise Http404()
    data = target.read_bytes()
    return HttpResponse(data, content_type=CONTENT_TYPES.get(target.suffix.lower(), "application/octet-stream"))
