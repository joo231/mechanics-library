from modeltranslation.translator import TranslationOptions, register

from .models import Category, Mechanic, Tag


@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ("name", "summary")


@register(Tag)
class TagTranslationOptions(TranslationOptions):
    fields = ("name",)


@register(Mechanic)
class MechanicTranslationOptions(TranslationOptions):
    fields = (
        "title",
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
    )
