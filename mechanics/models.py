from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _


class Category(models.Model):
    """Top-level shelves of the library: gameplay, design, narrative, etc."""

    class Kind(models.TextChoices):
        GAMEPLAY = "gameplay", _("Gameplay")
        DESIGN = "design", _("Design")
        NARRATIVE = "narrative", _("Narrative")
        SYSTEMS = "systems", _("Systems")
        UX = "ux", _("UX / interface")
        SOCIAL = "social", _("Social / meta")
        ECONOMY = "economy", _("Economy")
        AUDIO = "audio", _("Audio / rhythm")
        OTHER = "other", _("Other")

    name = models.CharField(_("Name"), max_length=120)
    slug = models.SlugField(unique=True, max_length=140)
    kind = models.CharField(max_length=32, choices=Kind.choices, default=Kind.GAMEPLAY)
    summary = models.TextField(_("Summary"), blank=True)
    icon = models.CharField(
        _("Icon"),
        max_length=8,
        blank=True,
        default="",
        help_text=_("Short symbol shown on shelf cards."),
    )
    texture = models.CharField(
        _("Texture key"),
        max_length=32,
        blank=True,
        default="",
        help_text=_("CSS texture token for this shelf."),
    )
    sort_order = models.PositiveIntegerField(default=100)

    class Meta:
        ordering = ["sort_order", "name"]
        verbose_name = _("Category")
        verbose_name_plural = _("Categories")

    def __str__(self) -> str:
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name, allow_unicode=True) or slugify(self.kind)
        if not self.texture:
            self.texture = self.slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("mechanics:category", kwargs={"slug": self.slug})


class Tag(models.Model):
    name = models.CharField(max_length=64, unique=True)
    slug = models.SlugField(unique=True, max_length=80)

    class Meta:
        ordering = ["name"]
        verbose_name = _("Tag")
        verbose_name_plural = _("Tags")

    def __str__(self) -> str:
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name, allow_unicode=True)
        super().save(*args, **kwargs)


class Mechanic(models.Model):
    """One citable card in the mechanics library."""

    class Status(models.TextChoices):
        DRAFT = "draft", _("Draft")
        PUBLISHED = "published", _("Published")

    class Complexity(models.IntegerChoices):
        BASIC = 1, _("Basic")
        MEDIUM = 2, _("Medium")
        ADVANCED = 3, _("Advanced")

    title = models.CharField(_("Title"), max_length=200)
    slug = models.SlugField(unique=True, max_length=220)
    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, related_name="mechanics"
    )
    status = models.CharField(
        max_length=16, choices=Status.choices, default=Status.DRAFT, db_index=True
    )
    one_liner = models.CharField(
        _("One-liner"),
        max_length=280,
        help_text=_("Short citable formulation."),
    )
    definition = models.TextField(_("Definition"))
    how_it_works = models.TextField(_("How it works"), blank=True)
    player_feeling = models.TextField(_("Player feeling"), blank=True)
    when_to_use = models.TextField(_("When to use"), blank=True)
    design_notes = models.TextField(_("Design notes"), blank=True)
    examples = models.TextField(
        _("Examples"),
        blank=True,
        help_text=_("One example per line."),
    )
    anti_patterns = models.TextField(_("Anti-patterns"), blank=True)
    cliches = models.TextField(
        _("Clichés"),
        blank=True,
        help_text=_("Overused tropes for this pattern. One per line."),
    )
    deep_dive = models.TextField(_("Deep dive"), blank=True)
    exercises = models.TextField(_("Study exercises"), blank=True)
    case_study = models.TextField(_("Case study"), blank=True)
    further_reading = models.TextField(_("Further reading"), blank=True)
    study_minutes = models.PositiveIntegerField(
        _("Estimated study minutes"),
        default=45,
        help_text=_("Rough time to study this card thoroughly."),
    )
    related_terms = models.CharField(
        _("Related terms"),
        max_length=400,
        blank=True,
        help_text=_("Comma-separated."),
    )
    complexity = models.PositiveSmallIntegerField(
        choices=Complexity.choices, default=Complexity.MEDIUM
    )
    tags = models.ManyToManyField(Tag, blank=True, related_name="mechanics")
    related = models.ManyToManyField(
        "self",
        blank=True,
        symmetrical=True,
        verbose_name=_("Related mechanics"),
    )
    likes_count = models.PositiveIntegerField(default=0, editable=False)
    favorites_count = models.PositiveIntegerField(default=0, editable=False)
    rating_avg = models.DecimalField(
        max_digits=3, decimal_places=2, default=0, editable=False
    )
    rating_count = models.PositiveIntegerField(default=0, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["title"]
        verbose_name = _("Mechanic")
        verbose_name_plural = _("Mechanics")

    def __str__(self) -> str:
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title, allow_unicode=True) or "mechanic"
            slug = base
            n = 2
            while Mechanic.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base}-{n}"
                n += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("mechanics:detail", kwargs={"slug": self.slug})

    def steps(self) -> list[str]:
        lines = []
        for raw in (self.how_it_works or "").splitlines():
            line = raw.strip()
            if not line:
                continue
            for prefix in ("1)", "2)", "3)", "4)", "5)", "6)", "7)", "8)", "-", "•"):
                if line.startswith(prefix):
                    line = line[len(prefix) :].strip()
                    break
            if line:
                lines.append(line)
        return lines

    def example_list(self) -> list[str]:
        items = []
        for raw in (self.examples or "").splitlines():
            line = raw.strip().lstrip("-•* ").strip()
            if line:
                items.append(line)
        return items

    def anti_pattern_list(self) -> list[str]:
        items = []
        for raw in (self.anti_patterns or "").replace(";", "\n").splitlines():
            line = raw.strip().lstrip("-•* ").strip()
            if line:
                items.append(line)
        return items

    def cliche_list(self) -> list[str]:
        items = []
        for raw in (self.cliches or "").replace(";", "\n").splitlines():
            line = raw.strip().lstrip("-•* ").strip()
            if line:
                items.append(line)
        return items

    def exercise_list(self) -> list[str]:
        items = []
        for raw in (self.exercises or "").splitlines():
            line = raw.strip().lstrip("-•*0123456789.) ").strip()
            if line:
                items.append(line)
        return items


class Favorite(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="favorites"
    )
    mechanic = models.ForeignKey(
        Mechanic, on_delete=models.CASCADE, related_name="favorited_by"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "mechanic")
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.user_id}:{self.mechanic_id}"


class Like(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="likes"
    )
    mechanic = models.ForeignKey(
        Mechanic, on_delete=models.CASCADE, related_name="liked_by"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "mechanic")

    def __str__(self) -> str:
        return f"like:{self.user_id}:{self.mechanic_id}"


class Rating(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="ratings"
    )
    mechanic = models.ForeignKey(
        Mechanic, on_delete=models.CASCADE, related_name="ratings"
    )
    score = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("user", "mechanic")

    def __str__(self) -> str:
        return f"{self.score}:{self.mechanic_id}"


class Comment(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="comments"
    )
    mechanic = models.ForeignKey(
        Mechanic, on_delete=models.CASCADE, related_name="comments"
    )
    body = models.TextField(_("Comment"), max_length=2000)
    is_hidden = models.BooleanField(default=False, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"comment:{self.pk}"
