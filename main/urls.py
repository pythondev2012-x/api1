from django.urls import path
from . import views
urlpatterns = [
    path('article/', views.Article.as_view()),
    path('article/<int:pk>/', views.Articledetail.as_view()),
    # path('articles/', views.article_list),
    # path('article-create/', views.article_create),
]

