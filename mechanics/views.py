from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.db.models import Count, Q
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse, reverse_lazy
from django.utils.translation import gettext as _
from django.views.decorators.http import require_POST
from django.views.generic import DetailView, FormView, ListView, TemplateView
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .forms import CommentForm, LoginForm, RatingForm, RegisterForm
from .models import Category, Comment, Favorite, Like, Mechanic, Rating, Tag
from .security import assert_no_files, client_fingerprint, rate_limit
from .serializers import (
    CategorySerializer,
    MechanicDetailSerializer,
    MechanicListSerializer,
    TagSerializer,
)
from .services import refresh_mechanic_stats


def published_qs():
    return (
        Mechanic.objects.filter(status=Mechanic.Status.PUBLISHED)
        .select_related("category")
        .prefetch_related("tags", "related")
    )


class HomeView(TemplateView):
    template_name = "mechanics/home.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        categories = Category.objects.annotate(
            mechanics_count=Count(
                "mechanics",
                filter=Q(mechanics__status=Mechanic.Status.PUBLISHED),
            )
        )
        ctx["categories"] = categories
        ctx["featured"] = published_qs().order_by("-likes_count", "title")[:8]
        ctx["total"] = published_qs().count()
        return ctx


class CategoryDetailView(DetailView):
    model = Category
    template_name = "mechanics/category.html"
    context_object_name = "category"
    slug_field = "slug"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["mechanics"] = published_qs().filter(category=self.object)
        ctx["texture"] = self.object.texture or self.object.slug
        return ctx


class MechanicDetailView(DetailView):
    template_name = "mechanics/detail.html"
    context_object_name = "mechanic"
    slug_field = "slug"

    def get_queryset(self):
        return published_qs()

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        mech = self.object
        user = self.request.user
        ctx["comment_form"] = CommentForm()
        ctx["rating_choices"] = range(1, 6)
        ctx["comments"] = (
            Comment.objects.filter(mechanic=mech, is_hidden=False)
            .select_related("user")
            .order_by("-created_at")[:100]
        )
        ctx["texture"] = mech.category.texture or mech.category.slug
        ctx["is_favorited"] = False
        ctx["is_liked"] = False
        ctx["user_rating"] = None
        if user.is_authenticated:
            ctx["is_favorited"] = Favorite.objects.filter(
                user=user, mechanic=mech
            ).exists()
            ctx["is_liked"] = Like.objects.filter(user=user, mechanic=mech).exists()
            rating = Rating.objects.filter(user=user, mechanic=mech).first()
            ctx["user_rating"] = rating.score if rating else None
        return ctx


class MechanicSearchView(ListView):
    template_name = "mechanics/search.html"
    context_object_name = "mechanics"
    paginate_by = 24

    def get_queryset(self):
        qs = published_qs()
        q = self.request.GET.get("q", "").strip()
        kind = self.request.GET.get("kind", "").strip()
        tag = self.request.GET.get("tag", "").strip()
        if q:
            qs = qs.filter(
                Q(title__icontains=q)
                | Q(one_liner__icontains=q)
                | Q(definition__icontains=q)
                | Q(related_terms__icontains=q)
                | Q(deep_dive__icontains=q)
                | Q(tags__name__icontains=q)
            ).distinct()
        if kind:
            qs = qs.filter(category__kind=kind)
        if tag:
            qs = qs.filter(tags__slug=tag)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["q"] = self.request.GET.get("q", "")
        ctx["kind"] = self.request.GET.get("kind", "")
        ctx["kinds"] = Category.Kind.choices
        ctx["tags"] = Tag.objects.annotate(
            n=Count("mechanics", filter=Q(mechanics__status=Mechanic.Status.PUBLISHED))
        ).filter(n__gt=0)[:40]
        return ctx


class FavoritesView(ListView):
    template_name = "mechanics/favorites.html"
    context_object_name = "mechanics"
    paginate_by = 24

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect(f"{reverse('mechanics:login')}?next={request.path}")
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return published_qs().filter(favorited_by__user=self.request.user)


class RegisterView(FormView):
    template_name = "mechanics/auth_register.html"
    form_class = RegisterForm
    success_url = reverse_lazy("mechanics:home")

    def form_valid(self, form):
        try:
            assert_no_files(self.request)
        except ValueError:
            return HttpResponseForbidden("uploads disabled")
        fp = client_fingerprint(self.request)
        if not rate_limit(f"register:{fp}", limit=5, window_seconds=3600):
            messages.error(self.request, _("Too many registration attempts. Try later."))
            return self.form_invalid(form)
        user = form.save()
        login(self.request, user)
        messages.success(self.request, _("Welcome! Account created."))
        return super().form_valid(form)


class SecureLoginView(LoginView):
    template_name = "mechanics/auth_login.html"
    authentication_form = LoginForm
    redirect_authenticated_user = True

    def form_valid(self, form):
        try:
            assert_no_files(self.request)
        except ValueError:
            return HttpResponseForbidden("uploads disabled")
        fp = client_fingerprint(self.request)
        if not rate_limit(f"login:{fp}", limit=20, window_seconds=600):
            messages.error(self.request, _("Too many login attempts. Try later."))
            return self.form_invalid(form)
        return super().form_valid(form)


class SecureLogoutView(LogoutView):
    next_page = reverse_lazy("mechanics:home")


@login_required
@require_POST
def toggle_favorite(request, slug):
    try:
        assert_no_files(request)
    except ValueError:
        return HttpResponseForbidden("uploads disabled")
    if not rate_limit(f"fav:{request.user.id}", limit=60, window_seconds=60):
        messages.error(request, _("Slow down."))
        return redirect("mechanics:detail", slug=slug)
    mech = get_object_or_404(published_qs(), slug=slug)
    fav, created = Favorite.objects.get_or_create(user=request.user, mechanic=mech)
    if not created:
        fav.delete()
        messages.info(request, _("Removed from favorites."))
    else:
        messages.success(request, _("Added to favorites."))
    refresh_mechanic_stats(mech)
    return redirect(mech.get_absolute_url())


@login_required
@require_POST
def toggle_like(request, slug):
    try:
        assert_no_files(request)
    except ValueError:
        return HttpResponseForbidden("uploads disabled")
    if not rate_limit(f"like:{request.user.id}", limit=60, window_seconds=60):
        messages.error(request, _("Slow down."))
        return redirect("mechanics:detail", slug=slug)
    mech = get_object_or_404(published_qs(), slug=slug)
    like, created = Like.objects.get_or_create(user=request.user, mechanic=mech)
    if not created:
        like.delete()
        messages.info(request, _("Like removed."))
    else:
        messages.success(request, _("Liked."))
    refresh_mechanic_stats(mech)
    return redirect(mech.get_absolute_url())


@login_required
@require_POST
def rate_mechanic(request, slug):
    try:
        assert_no_files(request)
    except ValueError:
        return HttpResponseForbidden("uploads disabled")
    if not rate_limit(f"rate:{request.user.id}", limit=40, window_seconds=60):
        messages.error(request, _("Slow down."))
        return redirect("mechanics:detail", slug=slug)
    mech = get_object_or_404(published_qs(), slug=slug)
    form = RatingForm(request.POST)
    if form.is_valid():
        Rating.objects.update_or_create(
            user=request.user,
            mechanic=mech,
            defaults={"score": form.cleaned_data["score"]},
        )
        refresh_mechanic_stats(mech)
        messages.success(request, _("Rating saved."))
    else:
        messages.error(request, _("Invalid rating."))
    return redirect(mech.get_absolute_url())


@login_required
@require_POST
def add_comment(request, slug):
    try:
        assert_no_files(request)
    except ValueError:
        return HttpResponseForbidden("uploads disabled")
    if not rate_limit(f"comment:{request.user.id}", limit=8, window_seconds=600):
        messages.error(request, _("Please wait before commenting again."))
        return redirect("mechanics:detail", slug=slug)
    mech = get_object_or_404(published_qs(), slug=slug)
    form = CommentForm(request.POST)
    if form.is_valid():
        Comment.objects.create(
            user=request.user,
            mechanic=mech,
            body=form.cleaned_data["body"],
        )
        messages.success(request, _("Comment posted."))
    else:
        messages.error(request, _("Could not post comment."))
    return redirect(mech.get_absolute_url() + "#comments")


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    lookup_field = "slug"
    serializer_class = CategorySerializer

    def get_queryset(self):
        return Category.objects.annotate(
            mechanics_count=Count(
                "mechanics",
                filter=Q(mechanics__status=Mechanic.Status.PUBLISHED),
            )
        )


class MechanicViewSet(viewsets.ReadOnlyModelViewSet):
    lookup_field = "slug"
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = {
        "category__slug": ["exact"],
        "category__kind": ["exact"],
        "complexity": ["exact", "gte", "lte"],
        "tags__slug": ["exact"],
    }
    search_fields = (
        "title",
        "one_liner",
        "definition",
        "related_terms",
        "deep_dive",
        "tags__name",
    )
    ordering_fields = ("title", "updated_at", "complexity", "likes_count", "rating_avg")
    ordering = ("title",)

    def get_queryset(self):
        return published_qs()

    def get_serializer_class(self):
        if self.action == "retrieve":
            return MechanicDetailSerializer
        return MechanicListSerializer

    @action(detail=False, methods=["get"])
    def random(self, request):
        item = published_qs().order_by("?").first()
        if not item:
            return Response({"detail": "empty"}, status=404)
        return Response(MechanicDetailSerializer(item, context={"request": request}).data)


class TagViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    lookup_field = "slug"
