from django.urls import path
from . import views
urlpatterns = [
    path('articles/', views.article_list),
    path('article-create/', views.article_create),
]

