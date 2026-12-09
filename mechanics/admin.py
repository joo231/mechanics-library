from django.contrib import admin
from modeltranslation.admin import TranslationAdmin

from .models import Category, Comment, Favorite, Like, Mechanic, Rating, Tag


@admin.register(Category)
class CategoryAdmin(TranslationAdmin):
    list_display = ("name", "kind", "icon", "texture", "sort_order", "slug")
    list_editable = ("sort_order", "icon", "texture")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name", "summary")


@admin.register(Tag)
class TagAdmin(TranslationAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)


@admin.register(Mechanic)
class MechanicAdmin(TranslationAdmin):
    list_display = (
        "title",
        "category",
        "status",
        "complexity",
        "likes_count",
        "rating_avg",
        "updated_at",
    )
    list_filter = ("status", "category", "complexity", "tags")
    search_fields = ("title", "one_liner", "definition", "examples", "deep_dive")
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ("tags", "related")
    readonly_fields = (
        "created_at",
        "updated_at",
        "likes_count",
        "favorites_count",
        "rating_avg",
        "rating_count",
    )


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("id", "mechanic", "user", "is_hidden", "created_at")
    list_filter = ("is_hidden", "created_at")
    search_fields = ("body", "user__username", "mechanic__slug")
    actions = ("hide_comments", "unhide_comments")

    @admin.action(description="Hide selected")
    def hide_comments(self, request, queryset):
        queryset.update(is_hidden=True)

    @admin.action(description="Unhide selected")
    def unhide_comments(self, request, queryset):
        queryset.update(is_hidden=False)


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ("user", "mechanic", "created_at")
    search_fields = ("user__username", "mechanic__slug")


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ("user", "mechanic", "created_at")


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ("user", "mechanic", "score", "updated_at")
    list_filter = ("score",)
