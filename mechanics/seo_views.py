from django.http import HttpResponse
from django.views.decorators.http import require_GET


@require_GET
def robots_txt(request):
    lines = [
        "User-agent: *",
        "Allow: /",
        "Allow: /network/",
        "Disallow: /admin/",
        "Disallow: /accounts/",
        "Disallow: /api-auth/",
        f"Sitemap: {request.build_absolute_uri('/sitemap.xml')}",
        f"Sitemap: {request.build_absolute_uri('/network/digest/sitemap.xml')}",
        f"Sitemap: {request.build_absolute_uri('/network/journal/sitemap.xml')}",
        f"Sitemap: {request.build_absolute_uri('/network/fieldnotes/sitemap.xml')}",
        "",
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain; charset=utf-8")


@require_GET
def humans_txt(request):
    body = """/* TEAM */
Site: Mechanics Library
Craft: game design reference, bilingual catalog

/* SITE */
Standards: HTML5, CSS, Django
Languages: ru, en, es, de, zh-Hans
Doctype: HTML5
"""
    return HttpResponse(body, content_type="text/plain; charset=utf-8")


@require_GET
def security_txt(request):
    body = """Contact: mailto:security@example.com
Preferred-Languages: en, ru
Canonical: /.well-known/security.txt
"""
    return HttpResponse(body, content_type="text/plain; charset=utf-8")
