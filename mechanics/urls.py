from django.urls import path

from . import views

app_name = "mechanics"

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("search/", views.MechanicSearchView.as_view(), name="search"),
    path("favorites/", views.FavoritesView.as_view(), name="favorites"),
    path("accounts/register/", views.RegisterView.as_view(), name="register"),
    path("accounts/login/", views.SecureLoginView.as_view(), name="login"),
    path("accounts/logout/", views.SecureLogoutView.as_view(), name="logout"),
    path("c/<slug:slug>/", views.CategoryDetailView.as_view(), name="category"),
    path("m/<slug:slug>/", views.MechanicDetailView.as_view(), name="detail"),
    path("m/<slug:slug>/favorite/", views.toggle_favorite, name="favorite"),
    path("m/<slug:slug>/like/", views.toggle_like, name="like"),
    path("m/<slug:slug>/rate/", views.rate_mechanic, name="rate"),
    path("m/<slug:slug>/comment/", views.add_comment, name="comment"),
]
