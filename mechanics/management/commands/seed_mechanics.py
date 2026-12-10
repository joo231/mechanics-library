from django.core.management.base import BaseCommand
from django.db import transaction

from mechanics.data.handwritten_copy import HANDWRITTEN
from mechanics.data.seed_content import CATEGORIES
from mechanics.data.unique_catalog import CATEGORIES_TEXTURE, UNIQUE_MECHANICS
from mechanics.models import Category, Mechanic, Tag


def _apply_handwritten(raw: dict) -> dict:
    """Overlay manually written RU copy; mirror to EN fields for bilingual seed."""
    patch = HANDWRITTEN.get(raw.get("slug") or "")
    if not patch:
        return raw
    field_map = (
        "one_liner",
        "definition",
        "how_it_works",
        "player_feeling",
        "when_to_use",
        "deep_dive",
        "examples",
        "design_notes",
        "anti_patterns",
        "cliches",
        "exercises",
        "case_study",
        "further_reading",
    )
    for key in field_map:
        if key not in patch:
            continue
        val = patch[key]
        raw[f"{key}_ru"] = val
        raw[key] = val
        raw.setdefault(f"{key}_en", val)
    return raw


TRANSLATED_CATEGORY = ("name", "summary")
TRANSLATED_MECHANIC = (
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


def _pick_translated(raw: dict, fields: tuple[str, ...]) -> dict:
    out = {}
    for field in fields:
        ru = raw.get(f"{field}_ru", raw.get(field))
        en = raw.get(f"{field}_en", raw.get(field))
        if ru is not None:
            out[f"{field}_ru"] = ru
            out[field] = ru
        if en is not None:
            out[f"{field}_en"] = en
    return out


HANDWRITTEN_TITLE_RU = {
    "core-loop": "Игровой цикл",
    "risk-reward": "Риск и награда",
    "push-your-luck": "Испытай удачу",
    "escalation": "Эскалация",
    "fog-of-war": "Туман войны",
    "asymmetric-info": "Асимметрия информации",
    "cooldown": "Перезарядка",
    "stamina": "Выносливость",
    "branching-narrative": "Ветвящийся сюжет",
    "environmental-storytelling": "Сторителлинг через окружение",
    "unreliable-narrator": "Ненадёжный рассказчик",
    "consequence-ledger": "Книга последствий",
    "gated-space": "Закрытое пространство",
    "breadcrumb": "Хлебные крошки",
    "arena-pressure": "Давление арены",
    "sources-and-sinks": "Источники и стоки",
    "soft-pity": "Мягкий пити",
    "crafting-loop": "Петля крафта",
    "status-as-currency": "Статус как валюта",
    "season-pass": "Сезонный пропуск",
    "juiciness": "Сочность обратной связи",
    "telegraphing": "Телеграф удара",
    "diegetic-ui": "Интерфейс внутри мира",
    "onboarding-by-play": "Обучение через игру",
}


def _enrich_handwritten(raw: dict) -> dict:
    title = raw.get("title_en") or raw.get("title") or raw["slug"]
    slug = raw.get("slug", "")
    if slug in HANDWRITTEN_TITLE_RU:
        raw["title_ru"] = HANDWRITTEN_TITLE_RU[slug]
    related = ", ".join(raw.get("related", []))

    if not raw.get("deep_dive_ru"):
        raw["deep_dive_ru"] = (
            f"Разберите «{title}» как рабочий инструмент.\n\n"
            f"1) Своими словами: что игрок должен понять.\n"
            f"2) Три реальных примера — где приём очевиден.\n"
            f"3) Одна бумажная сцена: что видно, что нажимается, что меняется.\n\n"
            f"Если человек со стороны не пересказывает правило — упростите сигнал. "
            f"Соседи по теме: {related or 'смотрите связанные карточки'}."
        )
        raw["deep_dive_en"] = (
            f"Treat “{title}” as a tool.\n\n"
            f"1) In your own words: what should the player understand?\n"
            f"2) Three real examples where the move is obvious.\n"
            f"3) One paper scene: what is visible, pressed, changed.\n\n"
            f"If a newcomer cannot restate the rule, simplify the signal. "
            f"Neighbors: {related or 'see related cards'}."
        )
    if not raw.get("exercises_ru"):
        raw["exercises_ru"] = (
            "1) Объясните правило одним предложением без жаргона.\n"
            "2) Найдите плохой пример и исправьте тремя пунктами.\n"
            "3) Соедините с соседним паттерном на бумаге.\n"
            "4) Перечислите сигналы успеха и провала.\n"
            "5) Напишите клишированную версию и её инверсию."
        )
        raw["exercises_en"] = (
            "1) Explain the rule in one jargon-free sentence.\n"
            "2) Find a bad example and fix it in three bullets.\n"
            "3) Combine with a neighbor pattern on paper.\n"
            "4) List success and failure signals.\n"
            "5) Write the cliché version and its inverse."
        )
    if not raw.get("case_study_ru"):
        raw["case_study_ru"] = (
            f"Сделайте одну комнату/сцену только для «{title}». "
            f"Спросите тестера: «что произошло и почему?» Если ответа нет — чините сигнал."
        )
        raw["case_study_en"] = (
            f"Build one room/scene only for “{title}”. "
            f"Ask a tester: “what happened and why?” No answer means the tell is weak."
        )
    if not raw.get("further_reading_ru"):
        raw["further_reading_ru"] = (
            "- Перепройдите любимую игру и отметьте этот приём\n"
            "- Объясните идею другу меньше чем за минуту"
        )
        raw["further_reading_en"] = (
            "- Replay a favorite game and mark this move\n"
            "- Teach the idea to a friend in under a minute"
        )
    if not raw.get("cliches_ru"):
        raw["cliches_ru"] = (
            f"- Тащить «{title}» в каждый уровень для галочки\n"
            f"- Копировать чужой хит без адаптации\n"
            f"- Объяснять простынёй текста вместо показа\n"
            f"- Смешивать с тремя новыми правилами в одной сцене"
        )
        raw["cliches_en"] = (
            f"- Dropping “{title}” into every level by checklist\n"
            f"- Cloning a hit with no adaptation\n"
            f"- Explaining with a text wall instead of play\n"
            f"- Mixing with three new rules in one scene"
        )
    return raw


class Command(BaseCommand):
    help = "Seed categories, tags and large bilingual study catalog"

    @transaction.atomic
    def handle(self, *args, **options):
        cats = {}
        for raw in CATEGORIES:
            defaults = {
                "kind": raw["kind"],
                "icon": raw.get("icon", ""),
                "texture": CATEGORIES_TEXTURE.get(raw["slug"], raw["slug"]),
                "sort_order": raw["sort_order"],
            }
            defaults.update(_pick_translated(raw, TRANSLATED_CATEGORY))
            obj, _ = Category.objects.update_or_create(
                slug=raw["slug"],
                defaults=defaults,
            )
            cats[raw["slug"]] = obj

        # Catalog + handwritten overlays (manual copy, never template-generated).
        all_mechanics = [_apply_handwritten(dict(m)) for m in UNIQUE_MECHANICS]
        hw_n = sum(1 for m in all_mechanics if m.get("slug") in HANDWRITTEN)
        self.stdout.write(f"handwritten overlays: {hw_n}")

        created_mechanics = {}
        pending_related = []

        for i, raw in enumerate(all_mechanics, start=1):
            tags = []
            for name in raw.get("tags", []):
                tag, _ = Tag.objects.get_or_create(slug=name, defaults={"name": name})
                update_fields = []
                if hasattr(tag, "name_en") and not tag.name_en:
                    tag.name_en = name
                    update_fields.append("name_en")
                if hasattr(tag, "name_ru") and not tag.name_ru:
                    tag.name_ru = name
                    update_fields.append("name_ru")
                if update_fields:
                    tag.save(update_fields=update_fields)
                tags.append(tag)

            cat_slug = raw["category"]
            if cat_slug not in cats:
                self.stdout.write(self.style.WARNING(f"skip {raw['slug']}: missing {cat_slug}"))
                continue

            defaults = {
                "category": cats[cat_slug],
                "status": Mechanic.Status.PUBLISHED,
                "complexity": raw["complexity"],
            }
            defaults.update(_pick_translated(raw, TRANSLATED_MECHANIC))

            mech, _ = Mechanic.objects.update_or_create(
                slug=raw["slug"],
                defaults=defaults,
            )
            mech.tags.set(tags)
            created_mechanics[mech.slug] = mech
            pending_related.append((mech.slug, raw.get("related", [])))
            if i % 300 == 0:
                self.stdout.write(f"... {i}/{len(all_mechanics)}")

        for slug, related_slugs in pending_related:
            mech = created_mechanics[slug]
            rel = [created_mechanics[s] for s in related_slugs if s in created_mechanics]
            if rel:
                mech.related.set(rel)

        # Drop stale cards left from older generators (old boilerplate titles/slugs).
        stale = Mechanic.objects.exclude(slug__in=created_mechanics.keys())
        stale_n = stale.count()
        if stale_n:
            stale.delete()
            self.stdout.write(f"removed stale mechanics: {stale_n}")

        sample = Mechanic.objects.filter(slug="igrovoy-tsikl").first()
        if sample:
            self.stdout.write(f"sample igrovoy-tsikl: {sample.title} — {sample.one_liner[:80]}...")

        self.stdout.write(
            self.style.SUCCESS(
                f"Done: {Category.objects.count()} categories, "
                f"{Mechanic.objects.count()} mechanics"
            )
        )
