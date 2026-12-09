from django.contrib.sitemaps import Sitemap

from .models import Category, Mechanic


class StaticViewSitemap(Sitemap):
    priority = 1.0
    changefreq = "daily"

    def items(self):
        return ["mechanics:home", "mechanics:search"]

    def location(self, item):
        from django.urls import reverse

        return reverse(item)


class CategorySitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.7

    def items(self):
        return Category.objects.all()

    def lastmod(self, obj):
        return None


class MechanicSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        return Mechanic.objects.select_related("category").all()

    def lastmod(self, obj):
        return getattr(obj, "updated_at", None)
