from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import CategoryViewSet, MechanicViewSet, TagViewSet

router = DefaultRouter()
router.register("categories", CategoryViewSet, basename="category")
router.register("mechanics", MechanicViewSet, basename="mechanic")
router.register("tags", TagViewSet, basename="tag")

urlpatterns = [
    path("", include(router.urls)),
]
