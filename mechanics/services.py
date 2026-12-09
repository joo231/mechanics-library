from django.db.models import Avg, Count

from .models import Favorite, Like, Mechanic, Rating


def refresh_mechanic_stats(mechanic: Mechanic) -> None:
    likes = Like.objects.filter(mechanic=mechanic).count()
    favs = Favorite.objects.filter(mechanic=mechanic).count()
    agg = Rating.objects.filter(mechanic=mechanic).aggregate(
        avg=Avg("score"), n=Count("id")
    )
    mechanic.likes_count = likes
    mechanic.favorites_count = favs
    mechanic.rating_count = agg["n"] or 0
    mechanic.rating_avg = round(float(agg["avg"] or 0), 2)
    mechanic.save(
        update_fields=[
            "likes_count",
            "favorites_count",
            "rating_count",
            "rating_avg",
        ]
    )
