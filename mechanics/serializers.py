from rest_framework import serializers

from .models import Category, Mechanic, Tag


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ("id", "name", "slug")


class CategorySerializer(serializers.ModelSerializer):
    mechanics_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Category
        fields = (
            "id",
            "name",
            "slug",
            "kind",
            "summary",
            "icon",
            "texture",
            "sort_order",
            "mechanics_count",
        )


class MechanicListSerializer(serializers.ModelSerializer):
    category = serializers.CharField(source="category.slug")
    category_name = serializers.CharField(source="category.name")
    tags = TagSerializer(many=True, read_only=True)

    class Meta:
        model = Mechanic
        fields = (
            "id",
            "title",
            "slug",
            "category",
            "category_name",
            "one_liner",
            "complexity",
            "likes_count",
            "rating_avg",
            "favorites_count",
            "tags",
            "updated_at",
        )


class MechanicDetailSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    tags = TagSerializer(many=True, read_only=True)
    related = MechanicListSerializer(many=True, read_only=True)

    class Meta:
        model = Mechanic
        fields = (
            "id",
            "title",
            "slug",
            "category",
            "status",
            "one_liner",
            "definition",
            "how_it_works",
            "player_feeling",
            "when_to_use",
            "design_notes",
            "examples",
            "anti_patterns",
            "cliches",
            "deep_dive",
            "exercises",
            "case_study",
            "further_reading",
            "related_terms",
            "complexity",
            "likes_count",
            "favorites_count",
            "rating_avg",
            "rating_count",
            "tags",
            "related",
            "created_at",
            "updated_at",
        )
