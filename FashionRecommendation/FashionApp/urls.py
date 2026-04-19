# from django.contrib import admin
# from django.urls import path, include
# from . import views

# urlpatterns = [
#     path("", views.recommend, name = "recommend"),
#     path('like/', views.like_product, name="like_product"),
#     path('analyze/', views.analyze_user, name="analyze_user"),
#     path('remove/', views.remove_liked, name="remove_liked"),
#     path('suggestion/', views.suggestion, name="suggestion"),
# ]
from django.conf.urls.static import static
from django.conf import settings
from django.urls import path
from FashionRecommendation.views import home
from .views import (
    recommend,
    like_product,
    analyze_user,
    remove_liked,
    suggestion,
    brand_dashboard
)

urlpatterns = [
    path("", recommend, name="recommend"),
    path("like/", like_product, name="like_product"),
    path("analyze/", analyze_user, name="analyze_user"),
    path("remove/", remove_liked, name="remove_liked"),
    path("suggestion/", suggestion, name="suggestion"),
    path("brand-dashboard/", brand_dashboard, name="brand_dashboard"),
    path("home/",home,name="home")
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
