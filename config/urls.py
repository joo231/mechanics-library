from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path
from django.views.i18n import set_language

from mechanics.network_views import network_site
from mechanics.seo_views import humans_txt, robots_txt, security_txt
from mechanics.sitemaps import CategorySitemap, MechanicSitemap, StaticViewSitemap

sitemaps = {
    "static": StaticViewSitemap,
    "categories": CategorySitemap,
    "mechanics": MechanicSitemap,
}

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("mechanics.api_urls")),
    path("api-auth/", include("rest_framework.urls")),
    path("i18n/setlang/", set_language, name="set_language"),
    path("robots.txt", robots_txt, name="robots_txt"),
    path("humans.txt", humans_txt, name="humans_txt"),
    path(".well-known/security.txt", security_txt, name="security_txt"),
    path(
        "sitemap.xml",
        sitemap,
        {"sitemaps": sitemaps},
        name="django.contrib.sitemaps.views.sitemap",
    ),
    path("network/<slug:site>/", network_site, {"path": "index.html"}, name="network_index"),
    path("network/<slug:site>/<path:path>", network_site, name="network_page"),
    path("", include("mechanics.urls")),
]
